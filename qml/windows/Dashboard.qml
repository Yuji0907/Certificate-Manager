import QtQuick
import QtQuick.Controls
import QtQuick.Window


Item {
    property int pletunes: 0
    property int total: 0
    property int out : 0

    
        Row {
            anchors.centerIn: parent
            spacing: 20

            Text {
                text:`الطلاب: ${backend.a}`
                font.pixelSize: 24
                font.bold: true
                color: Qt.rgba(0.16, 0.73, 1)
            }
            Text {
                text: backend.c
                font.pixelSize: 24
                font.bold: true
                color: Qt.rgba(0.16, 1, 0.82)
            }
            Text {
                text:`الفصائل: ${backend.b}`
                font.pixelSize: 24
                font.bold: true
                color: Qt.rgba(1, 0.22, 0.16)
            }

        }
    

}