import QtQuick
import QtQuick.Controls

Button {
    id: control
    property bool active: false
    Layout.fillWidth: true
    height: 44

    background: Rectangle {
        radius: 6
        color: control.active ? "#1abc9c" : (control.hovered ? "#34495e" : "transparent")
    }
    contentItem: Text {
        text: control.text
        color: "white"
        font.pixelSize: 14
        verticalAlignment: Text.AlignVCenter
        leftPadding: 12
    }
}
