import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "components"
import "pages"

ApplicationWindow {
    id: root
    visible: true
    width: 1200
    height: 750
    title: "Складские запасы — АПК"

    property string currentPage: "materials"

    // Всплывающее уведомление
    function showMessage(text) {
        msgPopup.text = text
        msgPopup.open()
    }

    Connections {
        target: warehouseController
        function onErrorOccurred(msg) { root.showMessage("Ошибка: " + msg) }
        function onSuccessOccurred(msg) { root.showMessage(msg) }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        // ---------- Боковое меню ----------
        Rectangle {
            Layout.preferredWidth: 230
            Layout.fillHeight: true
            color: "#2c3e50"

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 12
                spacing: 8

                Label {
                    text: "АГРО СКЛАД"
                    color: "white"
                    font.bold: true
                    font.pixelSize: 20
                    Layout.alignment: Qt.AlignHCenter
                    Layout.topMargin: 12
                    Layout.bottomMargin: 20
                }

                NavButton {
                    text: "Материалы"
                    active: root.currentPage === "materials"
                    onClicked: root.currentPage = "materials"
                }
                NavButton {
                    text: "Поступления и расход"
                    active: root.currentPage === "movement"
                    onClicked: root.currentPage = "movement"
                }
                NavButton {
                    text: "Аналитика"
                    active: root.currentPage === "analytics"
                    onClicked: root.currentPage = "analytics"
                }

                Item { Layout.fillHeight: true }
            }
        }

        // ---------- Контент ----------
        StackLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            currentIndex: root.currentPage === "materials" ? 0 :
                          root.currentPage === "movement" ? 1 : 2

            MaterialsPage {}
            MovementPage {}
            AnalyticsPage {}
        }
    }

    Popup {
        id: msgPopup
        property string text: ""
        x: (parent.width - width) / 2
        y: 40
        width: 500
        modal: false
        closePolicy: Popup.CloseOnEscape | Popup.CloseOnPressOutside
        background: Rectangle { color: "#ecf0f1"; radius: 8; border.color: "#7f8c8d" }
        contentItem: Label {
            text: msgPopup.text
            padding: 12
            wrapMode: Text.WordWrap
        }
        Timer {
            interval: 2500
            running: msgPopup.opened
            onTriggered: msgPopup.close()
        }
    }
}
