import QtQuick
import QtQuick.Controls

Rectangle {
    property string title: ""
    property string value: ""
    property string accent: "#1abc9c"

    Layout.fillWidth: true
    Layout.preferredHeight: 110
    radius: 10
    color: "white"
    border.color: "#ecf0f1"

    Column {
        anchors.centerIn: parent
        spacing: 6
        Label {
            text: title
            color: "#7f8c8d"
            font.pixelSize: 13
            anchors.horizontalCenter: parent.horizontalCenter
        }
        Label {
            text: value
            color: accent
            font.pixelSize: 26
            font.bold: true
            anchors.horizontalCenter: parent.horizontalCenter
        }
    }
}
