import QtQuick
import QtQuick.Controls
import "../theme"

Rectangle {
    id:textContainer
    property string text
    property int textSize
    property color fontColor: Theme.current.text
        property string align: "c"
            width: parent.width
            height: todayText.implicitHeight
            color:Theme.current.transparent

            Text {
                width: parent.width
                anchors.left: align === "l"? parent.left: Null

                // anchors.margins: 10
                id: todayText
                font.pixelSize: 18
                text: textContainer.text
            }
        }


