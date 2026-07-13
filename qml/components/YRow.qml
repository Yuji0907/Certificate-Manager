import QtQuick
import "../Theme"
import QtQuick.Layouts

RowLayout {
    width: parent.width
    spacing:20
    // property string direction:"right"
    // layoutDirection: direction==="right"
    Yswitch {Layout.alignment: Qt.AlignVCenter; size:19}
    Item { Layout.fillWidth: true; height: 50;}
    Text {
        text:"إستفادة المعاقبين في الإجازة"
        font.pixelSize: 16
        Layout.alignment: Qt.AlignVCenter
    }

} 