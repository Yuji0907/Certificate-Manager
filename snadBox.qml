import QtQuick
import QtQuick.Controls
import Qt5Compat.GraphicalEffects
Window {
    width: 400
    height: 400
    visible: true
    title: "PySide6 QML SVG Example"
    color: "#f0f0f0"

    Column {
        anchors.centerIn: parent
        spacing: 20

Item {
    property int size :20
    width: size; height: size
    Image {
        id: baseSvg
        source: "circle-chevron-left-solid-full.svg"
        anchors.fill: parent
        visible: false 
    }

    ColorOverlay {
        anchors.fill: baseSvg
        source: baseSvg
        color: '#b3ce76' 
    }
}

        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Crisp Vector Scaling"
            font.pixelSize: 16
        }
    }
}