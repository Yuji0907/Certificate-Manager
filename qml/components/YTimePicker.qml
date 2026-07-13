import QtQuick
import QtQuick.Controls
import "../theme"

Card {
    // width: 100
    // height: 200
    property var dateTimeObj
    Rectangle {
        id : selectedTime
        width:parent.width
        height: timeText.implicitHeight + 10
        anchors.top: parent.top
        anchors.left: parent.left
        anchors.right: parent.right
        color:Theme.current.transparent
        anchors.margins: 10
        Text {
            id: timeText
            text: { root.selectedTime>0? root.timelist[root.selectedTime] : "HH : MM"}
            font.pixelSize: 16
            font.bold:true
            anchors.left: parent.left
            anchors.leftMargin: 10
            anchors.verticalCenter: parent.verticalCenter
        }
        Rectangle {
            anchors.top: timeText.bottom
            anchors.margins: 10
            width: parent.width
            height:1
            color: Theme.current.borderDark
        }

    }

    // Spacer {align:"left";spacing:20}
    ListView {
        id : root
        property var timelist: {
            let list = []
            let j = 8
            for (let i =1; i<48;i++ ) {
                if (j >=24)
                    return list
                if (i%2==0)
                {
                    list.push(j<10?`0${j}:30`:`${j}:30`)
                    j++
                }
                else
                    list.push(j<10?`0${j}:00`:`${j}:00`)
                }
                return list
            }
            width: parent.width
            height: parent.height

            // anchors.fill: parent
            anchors.top: selectedTime.bottom
            anchors.bottom: parent.bottom
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.margins: 10
            snapMode: ListView.SnapToItem
            clip: true
            property int selectedTime: {
                return timelist.indexOf(dateTimeObj.time)
            }
            model: root.timelist
            delegate: Rectangle {
                property color backdrop: Theme.current.surfaceCalenderSelected
                    width:root.width
                    height: seconds.implicitHeight + 10
                    anchors.leftMargin: 5
                    anchors.rightMargin: 5
                    radius:3
                    color: root.selectedTime === index ? backdrop:"transparent"
                    Text {
                        id: seconds
                        text: modelData
                        font.pixelSize: 14
                        anchors.left: parent.left
                        anchors.leftMargin: 10

                        // font.bold: true
                        anchors.verticalCenter: parent.verticalCenter
                    }
                    MouseArea {
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        anchors.fill: parent
                        onClicked: {
                            dateTimeObj.time = root.timelist[index]
                            root.selectedTime = index
                        }
                    }
                }

            }


        }

