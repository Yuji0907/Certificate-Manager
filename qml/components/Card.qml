import QtQuick
import QtQuick.Controls
import "../theme"
import Qt5Compat.GraphicalEffects
Rectangle {
        opacity: enabled?1.0:0.4
        // color: Theme.current.surface
        radius: 10
    Rectangle {
        id: card
        width: parent.width
        height: parent.height
        // color: Theme.current.surface
        radius: 10
        antialiasing: true
        border.color: Theme.current.borderColor
        border.width: 1


    }
    DropShadow {
        anchors.fill: card
        source: card
        radius:8
        samples: 14
        color: '#0c000030'
        verticalOffset: 2
    }
}