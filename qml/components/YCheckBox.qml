import QtQuick
import QtQuick.Controls
import "../theme"


Rectangle{
    id : checkbox
    property var size: 15
    property var checked: false
    opacity: enabled?1.0:0.4
    
    width: size
    height: size
    border.color:Theme.current.primary
    border.width: 1
    radius: size /3
    property var callback:console.log("clicked")
    
    MouseArea{
        anchors.fill: parent
    onClicked: {
        inner.visible = !inner.visible
        checkbox.callback?checkbox.callback():console.log("clicked")

    }
    }
    Rectangle{
        id : inner
        visible: checkbox.checked
        anchors.fill: parent
        anchors.margins: size * .2
        color: Theme.current.primary
        radius: size /4
    }
}