import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../components"

Item {
    id: page

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 12

        Label { text: "Поступление и расход"; font.pixelSize: 26; font.bold: true }

        RowLayout {
            spacing: 10
            Label { text: "Материал:" }
            ComboBox {
                id: materialCombo
                Layout.fillWidth: true
                textRole: "name"
                valueRole: "id"
                model: ListModel { id: materialModel }
            }
            Label { text: "Количество:" }
            TextField { id: amountField; Layout.preferredWidth: 120; text: "1" }
        }

        RowLayout {
            spacing: 10
            Button {
                text: "Поступление (+)"
                onClicked: perform("in")
            }
            Button {
                text: "Расход (−)"
                onClicked: perform("out")
            }
        }

        Rectangle {
            Layout.fillWidth: true
            height: 36
            color: "#34495e"
            radius: 4
            RowLayout {
                anchors.fill: parent
                anchors.margins: 8
                Label { text: "ID"; Layout.preferredWidth: 40; color: "white" }
                Label { text: "Материал"; Layout.fillWidth: true; color: "white" }
                Label { text: "Тип"; Layout.preferredWidth: 100; color: "white" }
                Label { text: "Кол-во"; Layout.preferredWidth: 100; color: "white" }
                Label { text: "Когда"; Layout.preferredWidth: 200; color: "white" }
            }
        }

        ListView {
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true
            model: ListModel { id: movementsModel }
            delegate: Rectangle {
                width: ListView.view.width
                height: 40
                color: index % 2 === 0 ? "#fafafa" : "white"
                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 8
                    Label { text: model.mid; Layout.preferredWidth: 40 }
                    Label { text: model.mname; Layout.fillWidth: true }
                    Label { text: model.kind === "in" ? "Приход" : "Расход"; Layout.preferredWidth: 100;
                            color: model.kind === "in" ? "#27ae60" : "#c0392b" }
                    Label { text: model.amount; Layout.preferredWidth: 100 }
                    Label { text: model.created_at; Layout.preferredWidth: 200 }
                }
            }
        }
    }

    function perform(kind) {
        var idx = materialCombo.currentIndex
        if (idx < 0) return
        var mid = materialModel.get(idx).id
        var amount = parseFloat(amountField.text) || 0
        if (kind === "in") warehouseController.receiveMaterial(mid, amount)
        else warehouseController.issueMaterial(mid, amount)
        amountField.text = "1"
    }

    function refresh() {
        // материалы
        materialModel.clear()
        var mats = warehouseController.materials
        for (var i = 0; i < mats.length; i++) materialModel.append({ id: mats[i].id, name: mats[i].name })

        // движения
        movementsModel.clear()
        var movs = warehouseController.movements
        for (var j = 0; j < movs.length; j++) {
            movementsModel.append({
                mid: movs[j].id, mname: movs[j].material_name,
                kind: movs[j].kind, amount: movs[j].amount,
                created_at: movs[j].created_at
            })
        }
    }

    Connections {
        target: warehouseController
        function onMaterialsChanged() { refresh() }
        function onMovementsChanged() { refresh() }
    }

    Component.onCompleted: refresh()
}
