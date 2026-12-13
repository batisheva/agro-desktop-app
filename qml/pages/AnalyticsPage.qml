import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../components"

Item {
    id: page

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 16

        Label { text: "Аналитика"; font.pixelSize: 26; font.bold: true }

        RowLayout {
            spacing: 16
            MetricCard {
                title: "Всего материалов"
                value: (warehouseController.analytics.total_materials || 0).toString()
            }
            MetricCard {
                title: "Стоимость запасов, ₽"
                value: (warehouseController.analytics.total_stock_value || 0).toFixed(2)
                accent: "#2980b9"
            }
            MetricCard {
                title: "Низкий остаток"
                value: (warehouseController.analytics.low_stock_count || 0).toString()
                accent: "#e74c3c"
            }
        }

        Label { text: "Материалы с низким остатком"; font.pixelSize: 18; font.bold: true }

        ListView {
            Layout.fillWidth: true
            Layout.preferredHeight: 200
            clip: true
            model: ListModel { id: lowStockModel }
            delegate: Rectangle {
                width: ListView.view.width
                height: 40
                color: index % 2 === 0 ? "#fdf2f2" : "white"
                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 8
                    Label { text: model.name; Layout.fillWidth: true }
                    Label { text: model.quantity + " / " + model.min_quantity + " " + model.unit
                            color: "#c0392b" }
                }
            }
        }

        Label { text: "Стоимость по категориям"; font.pixelSize: 18; font.bold: true }

        ListView {
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true
            model: ListModel { id: categoryModel }
            delegate: Rectangle {
                width: ListView.view.width
                height: 40
                color: index % 2 === 0 ? "#fafafa" : "white"
                RowLayout {
                    anchors.fill: parent
                    anchors.margins: 8
                    Label { text: model.cat; Layout.fillWidth: true }
                    Label { text: "Позиций: " + model.count; Layout.preferredWidth: 150 }
                    Label { text: model.value.toFixed(2) + " ₽" }
                }
            }
        }
    }

    function refresh() {
        var a = warehouseController.analytics
        lowStockModel.clear()
        for (var i = 0; i < (a.low_stock || []).length; i++) {
            var m = a.low_stock[i]
            lowStockModel.append({
                name: m.name, quantity: m.quantity,
                min_quantity: m.min_quantity, unit: m.unit
            })
        }
        categoryModel.clear()
        var bc = a.by_category || {}
        for (var key in bc) {
            categoryModel.append({ cat: key, count: bc[key].count, value: bc[key].value })
        }
    }

    Connections {
        target: warehouseController
        function onAnalyticsChanged() { refresh() }
    }

    Component.onCompleted: refresh()
}
