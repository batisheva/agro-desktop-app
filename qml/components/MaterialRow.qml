import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root
    property var modelData: ({})
    signal editRequested()
    signal deleteRequested()

    Layout.fillWidth: true
    height: 48
    color: index % 2 === 0 ? "#fafafa" : "white"

    RowLayout {
        anchors.fill: parent
        anchors.margins: 8
        spacing: 6

        Label { text: modelData.id;          Layout.preferredWidth: 40 }
        Label { text: modelData.name;        Layout.fillWidth: true; elide: Text.ElideRight }
        Label { text: modelData.category;    Layout.preferredWidth: 150 }
        Label { text: modelData.quantity + " " + modelData.unit; Layout.preferredWidth: 110 }
        Label { text: modelData.price.toFixed(2) + " ₽"; Layout.preferredWidth: 110 }
        Label {
            text: modelData.quantity < modelData.min_quantity ? "НИЗКИЙ" : ""
            color: "#e74c3c"
            font.bold: true
            Layout.preferredWidth: 90
        }
        Button { text: "✎"; onClicked: root.editRequested(); Layout.preferredWidth: 40 }
        Button { text: "✕"; onClicked: root.deleteRequested(); Layout.preferredWidth: 40 }
    }
}
