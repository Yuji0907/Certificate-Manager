import QtQuick
import QtQuick.Controls
import QtQuick.Window
// import Qt.labs.qmlmodels
import "components"
import "windows"
ApplicationWindow {
    visible: true
    visibility: Window.Maximized   //
    Rectangle {
        anchors.fill: parent
        color: Qt.rgba(0.95, 0.95, 0.95)
        Column {
            width: parent.width
            height: parent.height
            Rectangle {
                id: header
                width: parent.width
                height: 60
                color: Qt.rgba(0.77, 0.77, 0.77)
            }
            Item {
                id: filters
                width: parent.width
                height: 400
                anchors.top: header.bottom
                Column {
                    spacing: 10
                    Repeater {
                        model:filtersData
                        delegate:Column {
                            spacing: 5
                            Text {
                                text: modelData.title
                                font.pixelSize: 16
                                color: Qt.rgba(0.21, 0.21, 0.21)
                            }
                            Repeater {
                                model: modelData.options
                                delegate: Text {
                                    text: modelData
                                    font.pixelSize: 14
                                    color: Qt.rgba(0.21, 0.21, 0.21)
                                }
                            }
                        }
                    }
                }
            }

            Rectangle {
                width: parent.width
                anchors.top: filters.bottom
                anchors.bottom: parent.bottom
                color: Qt.rgba(1, 1, 1)
                Column {
                    anchors.fill: parent
                    HorizontalHeaderView {
                        id: headerView
                        width: parent.width
                        height: 40
                        clip : true
                        model: candidatesData
                        delegate: Rectangle {
                            implicitWidth: 300
                            implicitHeight: 40
                            color: Qt.rgba(0.16, 0.73, 1)
                            Text {
                                anchors.centerIn: parent
                                text: display
                                font.bold: true
                                color: "white"
                            }
                        }
                    }
                    YTable {
                        id: candidatesTable
                        model: candidatesData
                    }

                }
            }
        }
    }
}