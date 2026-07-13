import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

import "../theme"


Rectangle {
    id: dtContainer
    property int contentWidth: text1.implicitWidth+text2.implicitWidth+spacer.width
        Component.onCompleted: {
            if (dtContainer.width <= contentWidth)
                dtContainer.width = contentWidth +45

            // dtContainer.width = dtContainer.width
        }
        property var dateTime
        property string placeHolder1: dateTime.time
            property string placeHolder2: dateTime.date
                property int fontsize: 11
                opacity: enabled?1.0:0.4

                    Rectangle {
                        anchors.fill: parent
                        radius: 10
                        border.width: 1
                        // color:"red"
                        border.color:Theme.current.borderColor

                        Row {
                            id:container
                            anchors.fill: parent
                            anchors.leftMargin: 10
                            anchors.rightMargin: 10
                            // color:"blue"
                            spacing: (parent.width-text1.implicitWidth-text2.implicitWidth-spacer.width)/3
                            Text {
                                // width:20
                                height: parent.height
                                id:text1
                                clip:true
                                text: placeHolder1
                                color: Theme.current.text
                                font.pixelSize: fontsize
                                elide:Text.ElideRight
                                verticalAlignment: Text.AlignVCenter
                            }
                            Rectangle {
                                id:spacer
                                width:2
                                height: parent.height
                                color :Theme.current.borderColor
                            }
                            Text {
                                id:text2
                                height: parent.height
                                text: placeHolder2
                                color: Theme.current.text
                                verticalAlignment: Text.AlignVCenter
                                font.pixelSize: fontsize
                                elide:Text.ElideLeft
                            }
                        }
                    }



                }