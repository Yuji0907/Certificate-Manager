import QtQuick
Card {
    property string title
    property int value

    Column {
        anchors.fill: parent
        anchors.margins: 20
        anchors.topMargin: 30
        Text {
            width:parent.width
            horizontalAlignment: Text.AlignRight
            text:title
            font.pixelSize: 40
            font.bold:true
            color: Qt.rgba(0.21, 0.21, 0.21)

        }
        Text {
            anchors.margins: 20
            width:parent.width
            horizontalAlignment: Text.AlignRight
            text: value
            font.pixelSize: 40
            font.bold:true
            color: Qt.rgba(0.21, 0.21, 0.21)
        }
    }
}
