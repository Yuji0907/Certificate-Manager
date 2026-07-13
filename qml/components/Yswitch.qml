import QtQuick.Controls
import QtQuick
import "../Theme"
import Qt5Compat.GraphicalEffects

// Rectangle{
    Rectangle {
    id: outer
    property int innerSpace: 4; property int size: 25
        width: size+20
        height:size
        color:Theme.current.borderDark
        radius: width
        border.color: Theme.current.borderDark
        border.width: 1
        Rectangle {
            id: inner
            width: parent.height - innerSpace
            height: parent.height -innerSpace
            anchors.verticalCenter: parent.verticalCenter
            anchors.left: parent.left
            anchors.leftMargin: parent.height - inner.height -1
            anchors.rightMargin: parent.height - inner.height -1
            color:Theme.current.surface
            radius: width
        }
        DropShadow {
            anchors.fill: inner
            source: inner
            radius: 2
            samples: 4
            color: '#d5666666'
            verticalOffset: 1
        }
        // DropShadow {
        //     anchors.fill: inner
        //     source: inner
        //     radius: 20
        //     samples: 4
        //     color: '#c0888888'
        //     verticalOffset: 1
        // }
        // DropShadow {
        //     anchors.fill: outer
        //     source: outer
        //     radius: 7
        //     samples: 20
        //     color: '#94888888'
        //     verticalOffset: 1
        // }
        MouseArea {
            property bool clicked: false
                hoverEnabled: true
                cursorShape: Qt.PointingHandCursor
                anchors.fill: parent
                onClicked: {
                    if (!clicked) 
                    {
                        // candidatesBackend.search() 
                        // printBackend.includeGrounged = false
                        inner.anchors.left= undefined
                        inner.anchors.right=parent.right
                        
                    }else {
                    // printBackend.includeGrounged = true
                    inner.anchors.right=undefined
                    inner.anchors.left= parent.left
                }
                outer.color = !clicked?Theme.current.seccuss :Theme.current.borderDark
                clicked=!clicked
                printBackend.includeGrounged= clicked
            }
            onEntered:{
                    inner.scale=0.1
                    inner.border.color= Theme.current.borderDark
                }
            onExited:{
                    inner.scale=1.0
                    inner.border.color= Theme.current.transparent

                }
        }
    }

// }
