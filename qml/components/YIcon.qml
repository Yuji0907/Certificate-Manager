import QtQuick
import QtQuick.Controls
import Qt5Compat.GraphicalEffects

Item {
    id:icon
    property int size :25
    property string svgPath:""
    property var iconColor:'#4ac0ee' 
    property var callback
    width: size; height: size

YInteractive{    
    callback:icon.callback
    Image {
        id: baseSvg
        source: svgPath
        anchors.fill: parent
        visible: false 
    }

    ColorOverlay {
        anchors.fill: baseSvg
        source: baseSvg
        color: iconColor
    }
}
}