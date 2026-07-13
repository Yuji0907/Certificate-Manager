    
    
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme"
    
Card {
    id:ybutton
        property var callback:console.log("clicked")
        property string text
        property string loadingText
        color: Theme.current.background
        property int  text_size : 14
        property string spacing :"tight" //normal
        width: okText.implicitWidth +( spacing==="tight"?20: 100)
        height: okText.implicitHeight +( spacing==="tight"?10: 20)
        enabled:true
        // property var callback

        Text {
            id:okText
            anchors.fill: parent
            anchors.centerIn: parent
            text:ybutton.text
            horizontalAlignment:Text.AlignHCenter
            verticalAlignment:Text.AlignVCenter
            font.pixelSize: text_size
            font.bold:true

        }
        MouseArea {
            enabled:ybutton.enabled
            hoverEnabled:true
            cursorShape:Qt.PointingHandCursor
            anchors.fill: parent
            onClicked:ybutton.callback?ybutton.callback():console.log("clicked")
            onEntered:{
                ybutton.scale=0.98
            }
            onExited:{
                ybutton.scale=1.0
            }
        }
    }