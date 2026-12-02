
import QtQuick
import QtQuick.Controls
import QtQuick.Window
import "../theme"
Column {
    width: parent.width
    height: parent.height
    
    property var detailLoader

    property int margin: 10;
        anchors.margins: margin
        property int contentWidth: parseInt((parent.width-margin)/7);

            HorizontalHeaderView {
                id : header
                width: parent.width
                height: 40
                clip : true
                model: candidatesData
                delegate: Rectangle {
                    implicitWidth: contentWidth
                    implicitHeight: 40
                    Text {
                        anchors.centerIn: parent
                        text: display
                        font.bold: true
                        color: Theme.current.text
                    }
                }
            }
            TableView {
                id: tableView
                model: candidatesData
                // anchors.top: header.bottom
                height: parent.height - 40
                width: parent.width
                clip: true
                reuseItems: false          // helpful while debugging
                ScrollBar.vertical: ScrollBar{
                    policy: ScrollBar.AlwaysOn
                }
                delegate: Rectangle {
                    implicitWidth: contentWidth
                    implicitHeight: 60

                    // Background color for the cell
                    color: "transparent"   // or row % 2 ? alternate color

                    Rectangle {
                        anchors.fill: parent
                        color: "transparent"

                        // Bottom border
                        Rectangle {
                            width: parent.width
                            height: 1
                            anchors.bottom: parent.bottom
                            color: Theme.current.borderLight
                        }

                        // Normal text cells
                        Text {
                            visible: column !== 1 && column !== 6
                            anchors.centerIn: parent
                            text: display
                            color: Theme.current.text
                        }
                        MouseArea {
                                anchors.fill: parent
                                hoverEnabled: true
                                cursorShape: Qt.PointingHandCursor

                                onDoubleClicked: {
                                    detailLoader.setSource("../windows/CandidateDetails.qml")}
                                    }
                        // Special "grounded" column
                        Rectangle {
                            visible: column === 1
                            anchors.centerIn: parent
                            width: grounded.implicitWidth + 25
                            height: grounded.implicitHeight + 10
                            radius: 50
                            color: (display == 0) ? Theme.current.seccussLight :(display == 2)? Theme.current.exeptionLight   : Theme.current.failLight 

                            Text {
                                id: grounded
                                anchors.centerIn: parent
                                text: (display == 0) ? "مسمــوح" :(display == 2)? "إجازة إستثنائية": "معاقب"
                                font.pixelSize: 14
                                color: (display == 0) ? Theme.current.seccuss :(display == 2)? Theme.current.exeption  : Theme.current.fail
                            }
                            MouseArea {
                                anchors.fill: parent
                                hoverEnabled: true
                                cursorShape: Qt.PointingHandCursor

                                onClicked: {
                                    let candidateId = candidatesData.data(candidatesData.index(row, 5), Qt.DisplayRole)
                                    candidatesBackend.grounding(candidateId, 1 )
                                }
                            }
                        }

                        // Special "select" column
                        Rectangle {
                            id:checkbox
                            visible: column === 6
                            anchors.centerIn: parent
                            property bool leaveType 
                            Component.onCompleted: {
                                checkbox.leaveType = printBackend.leaveType == "إجازة إستثنائية"
                            }
                            YCheckBox{
                                enabled: checkbox.leaveType
                                // checked:true
                                checked: display ==1 || (!checkbox.leaveType && candidatesData.data(candidatesData.index(row, 1), Qt.DisplayRole)==0)
                                callback:()=>{
                                    let candidateId = candidatesData.data(candidatesData.index(row, 5), Qt.DisplayRole)
                                    console.log("id")
                                    console.log(candidateId)
                                    candidatesBackend.select(candidateId,row)
                                    // candidatesBackend.grounding(candidateId, 2 )

                                    }
                            }

                    
                        }


                    }

                }
            }
        }





        // Rectangle {
        //     anchors.fill: parent
        //     visible:column === 1
        //     color:Theme.current.transparent
        //     Rectangle {
        //         width:grounded.implicitWidth +25
        //         height:grounded.implicitHeight + 10
        //         radius:50
        //         anchors.centerIn: parent
        //         color: (display == 0)?Theme.current.seccussLight:Theme.current.failLight
        //         Text {
        //             id: grounded
        //             anchors.centerIn: parent
        //             text: (display == 0)?"Alowed":"grounded"
        //             font.pixelSize : 14
        //             // font.bold:true
        //             color: (display == 0)?Theme.current.seccuss:Theme.current.fail
        //         }
        //         MouseArea {
        //             anchors.fill: parent
        //             onPressed: {
        //                 console.log("column")

        //             }
        //             onClicked: {
        //                 console.log("column")
        //                 console.log(row)
        //                 // candidatesBackend.grounding()
        //             }
        //         }
        //     }
        // }


        //         TableView {
        //     model: candidatesData
        //     // anchors.top: header.bottom
        //     height: parent.height - 40
        //     width: parent.width
        //     clip : true
        //     // interactive:false
        //     Component.onCompleted: {
        //         console.log(width, height)
        //     }
        //     delegate:Rectangle {
        //         implicitWidth: contentWidth
        //         implicitHeight: 60

        //         // Rectangle {
        //         //     implicitWidth: contentWidth
        //         //     implicitHeight: 1
        //         //     color: Theme.current.borderLight
        //         // }

        //         Text {
        //             // visible:column != 1
        //             anchors.centerIn: parent
        //             text: display
        //             color: Theme.current.text
        //         }
        //         MouseArea {
        //             anchors.fill: parent
        //             onPressed: {
        //                 console.log("column")

        //             }
        //             onClicked: {
        //                 console.log("column")
        //                 console.log(row)
        //                 // candidatesBackend.grounding()
        //             }
        //         }


        //     }
        // }