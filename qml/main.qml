import QtQuick
import QtQuick.Controls
import QtQuick.Window
import QtQuick.Layouts
// import QtQuick.Calendar
// import Qt.labs.calendar 1.0
// import Qt
import "components"
import "windows"
import "theme"
// import Lomiri.Components 1.3
// import Lomiri.Components.Pickers 1.0
ApplicationWindow {
    visible: true
    visibility: Window.Maximized
    color: Theme.current.background
    property bool calendarVisible: false
    menuBar:YMenu{}
    // LayoutDirection:Qt.LeftToRight

        Item {
            id:root
            readonly property int breakPoint:
                width<640 ? 0:
                width<960 ? 1:
                width<1280 ? 2:
                width<1600 ? 3:
                width<1920 ? 4:5
            onBreakPointChanged: {
                console.log("Breakpoint:", breakPoint)
            }   
            onWidthChanged: {
                console.log("Width:", width)
            }
                Component.onCompleted: {
                console.log("columns")
                console.log(root.tableContentWidth)
                console.log(root.breakPoint)
                }
            anchors.margins:20
            anchors.fill : parent
            RowLayout {
                anchors.fill : parent
                layoutDirection: Qt.RightToLeft
                // Statistics {}
                ColumnLayout {
                    Statistics{
                        Layout.fillWidth: true
                        height:50
                    }
                    SidePanleR {
                            enabled: candidatesBackend.stat.candidatesCount>0
                            id: sidePanle
                            // width:300
                            Layout.fillWidth: true
                            Layout.preferredWidth: 500
                            
                            Layout.fillHeight:true
                            dtLoader: dateTimeLoader
                        }

                }
                ColumnLayout {
                    // Layout.fillWidth: true
                    Rectangle {
                        id:searchInput
                        Layout.preferredWidth:tableContainer.contentWidth *4
                        height:60
                        YTextInput {
                            radius:20
                            anchors.fill: parent
                            placeHolder:"البحث"
                            fontsize:14
                        }

                    }
                    Rectangle {
                        id:tableContainer
                        property int contentWidth: root.breakPoint === 3? 200:
                                        root.breakPoint === 4? 300:400

                            Layout.preferredWidth: contentWidth * 4
                            Layout.fillHeight: true
                            radius: 20
                            border.color: Theme.current.borderColor
                            border.width: 1
                            clip:true

                            Text{
                                anchors.fill: parent
                                text:"لا يــوجد قوائم"
                                font.pixelSize : 20
                                font.bold : true
                                opacity:0.5
                                horizontalAlignment:Text.AlignHCenter
                                verticalAlignment:Text.AlignVCenter
                                visible : candidatesBackend.stat.candidatesCount == 0
                            }
                            YTable {
                                visible: candidatesBackend.stat.candidatesCount > 0 
                                anchors.fill: parent
                                detailLoader:detailLoader
                                // contentWidth:contentWidth
                            }
                        }
                    }
                }

            }
            Loader {
                anchors.fill: parent
                id : dateTimeLoader
            }
            Loader {
                anchors.fill: parent
                id : detailLoader
            }
            Loader {
                anchors.fill: parent
                id : printLoader
            }


        }

