    
    
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme"
    Item {
            id:interactive
            property var callback:console.log("clicked")
            property string text
            anchors.fill: parent
    
            MouseArea {
                // enabled:ybutton.enabled
                hoverEnabled:true
                cursorShape:Qt.PointingHandCursor
                anchors.fill: parent
                onClicked:interactive.callback?interactive.callback():console.log("clicked")
                onEntered:{
                    interactive.scale=0.98
                }
                onExited:{
                    interactive.scale=1.0
                }
            }
        }
