import QtQuick
import QtQuick.Controls
import "../theme"
import Qt5Compat.GraphicalEffects

Rectangle {
    property var loder: parent
        property var ranged: false
            property var dateTime
            anchors.fill: parent
            color:Theme.current.transparent
            Component.onCompleted: {
                console.log("dateTime")
                console.log(ranged)
            }
            Rectangle {
                id:rec
                color:Theme.current.backdrop
                anchors.fill: parent
                z:1
                MouseArea {
                    anchors.fill: parent
                    z:1
                    // hoverEnabled: true
                    // cursorShape: Qt.PointingHandCursor
                    onClicked: {
                        // loder.source = ""
                    }
                }
            }
            FastBlur {
                anchors.fill: parent
                source : rec
                radius:2000
            }
            Card {
                width:600
                height:400
                anchors.centerIn: parent
                // color:"red"
                z:100
                Column {
                    id:container
                    anchors.fill: parent
                    anchors.margins: 20
                    spacing:20
                    Text {
                        width:parent.width
                        horizontalAlignment: Text.AlignRight
                        text: "تاريخ الإجــازة"
                        font.pixelSize: 18
                        font.bold:true
                        color: Qt.rgba(0.21, 0.21, 0.21)
                    }
                    Row {
                        width: parent.width
                        spacing:10
                        YCalendre {
                            id:ycalender
                            dateTimeObj:dateTime
                            isranged:ranged
                        }
                        YTimePicker {
                            width: parent.width - ycalender.width - container.anchors.margins
                            height:ycalender.height
                            dateTimeObj:dateTime
                        }
                    }
                    Card {
                        width: okText.implicitWidth + 100
                        height: okText.implicitHeight + 20
                        Text {
                            id:okText
                            anchors.fill: parent
                            anchors.centerIn: parent
                            text:"Ok"
                            horizontalAlignment:Text.AlignHCenter
                            verticalAlignment:Text.AlignVCenter
                        }
                        MouseArea {
                            anchors.fill: parent
                            hoverEnabled: true
                            cursorShape: Qt.PointingHandCursor
                            onClicked: {
                                // dateTime.value=("ss", "12/10/2026" )
                                loder.source = ""
                        printBackend.checklistValidator()

                            }
                        }
                    }
                }


            }
        }