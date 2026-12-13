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

        Label { text: "Материалы"; font.pixelSize: 26; font.bold: true }

        // Поиск и фильтр
        RowLayout {
            spacing: 10
            TextField {
                id: searchField
                placeholderText: "Поиск по названию…"
                Layout.fillWidth: true
                onTextChanged: refreshModel()
            }
            ComboBox {
                id: categoryFilter
                Layout.preferredWidth: 220
                model: ["Все", "Семена", "Удобрения", "Средства защиты", "Инвентарь", "Топливо"]
                onCurrentTextChanged: refreshModel()
            }
            Button {
                text: "Добавить"
                onClicked: openDialog(null)
            }
        }

        // Заголовок таблицы
        Rectangle {
            Layout.fillWidth: true
            height: 36
            color: "#34495e"
            radius: 4
            RowLayout {
                anchors.fill: parent
                anchors.margins: 8
                Label { text: "ID"; Layout.preferredWidth: 40; color: "white" }
                Label { text: "Название"; Layout.fillWidth: true; color: "white" }
                Label { text: "Категория"; Layout.preferredWidth: 150; color: "white" }
                Label { text: "Кол-во"; Layout.preferredWidth: 110; color: "white" }
                Label { text: "Цена"; Layout.preferredWidth: 110; color: "white" }
                Label { text: "Статус"; Layout.preferredWidth: 90; color: "white" }
                Label { text: ""; Layout.preferredWidth: 100; color: "white" }
            }
        }

        // Список
        ListView {
            id: list
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true
            model: ListModel { id: listModel }

            delegate: MaterialRow {
                width: list.width
                modelData: ({
                    id: model.id, name: model.name, category: model.category,
                    quantity: model.quantity, unit: model.unit, price: model.price,
                    min_quantity: model.min_quantity
                })
                onEditRequested: openDialog(modelData)
                onDeleteRequested: warehouseController.deleteMaterial(modelData.id)
            }
        }
    }

    // ---------- Форма добавления/редактирования ----------
    Dialog {
        id: editDialog
        title: editingId === -1 ? "Добавить материал" : "Редактировать материал"
        modal: true
        width: 460
        property int editingId: -1
        property alias nameFieldText: nameField.text
        property alias qtyFieldText: qtyField.text
        property alias priceFieldText: priceField.text
        property alias minQtyFieldText: minQtyField.text
        property alias unitFieldText: unitField.text
        property alias categoryFieldIndex: categoryField.currentIndex

        contentItem: ColumnLayout {
            spacing: 8
            Label { text: "Название" }
            TextField { id: nameField; Layout.fillWidth: true }
            Label { text: "Категория" }
            ComboBox {
                id: categoryField
                Layout.fillWidth: true
                model: ["Семена", "Удобрения", "Средства защиты", "Инвентарь", "Топливо"]
            }
            Label { text: "Количество" }
            TextField { id: qtyField; Layout.fillWidth: true }
            Label { text: "Единица измерения" }
            TextField { id: unitField; Layout.fillWidth: true; text: "кг" }
            Label { text: "Цена, ₽" }
            TextField { id: priceField; Layout.fillWidth: true }
            Label { text: "Минимальный остаток" }
            TextField { id: minQtyField; Layout.fillWidth: true }
        }

        standardButtons: Dialog.Ok | Dialog.Cancel
        onAccepted: {
            var qty = parseFloat(qtyField.text) || 0
            var price = parseFloat(priceField.text) || 0
            var minQty = parseFloat(minQtyField.text) || 0
            if (editingId === -1) {
                warehouseController.addMaterial(nameField.text, categoryField.currentText,
                    qty, unitField.text, price, minQty)
            } else {
                warehouseController.updateMaterial(editingId, nameField.text,
                    categoryField.currentText, qty, unitField.text, price, minQty)
            }
        }
    }

    function openDialog(data) {
        if (data) {
            editDialog.editingId = data.id
            editDialog.nameFieldText = data.name
            editDialog.qtyFieldText = data.quantity
            editDialog.priceFieldText = data.price
            editDialog.minQtyFieldText = data.min_quantity
            editDialog.unitFieldText = data.unit
            var idx = categoryFilter.model.indexOf(data.category)
            editDialog.categoryFieldIndex = idx >= 0 ? idx - 1 : 0
        } else {
            editDialog.editingId = -1
            editDialog.nameFieldText = ""
            editDialog.qtyFieldText = "0"
            editDialog.priceFieldText = "0"
            editDialog.minQtyFieldText = "0"
            editDialog.unitFieldText = "кг"
            editDialog.categoryFieldIndex = 0
        }
        editDialog.open()
    }

    function refreshModel() {
        var data = warehouseController.searchAndFilter(searchField.text, categoryFilter.currentText)
        listModel.clear()
        for (var i = 0; i < data.length; i++) listModel.append(data[i])
    }

    Connections {
        target: warehouseController
        function onMaterialsChanged() { refreshModel() }
    }

    Component.onCompleted: refreshModel()
}
