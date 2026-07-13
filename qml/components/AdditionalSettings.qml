import QtQuick
import "../Theme"
import QtQuick.Layouts
ColumnLayout{
    
    property int parentSize
    
    width:parent.width 
    // anchors.right:parent.right
    // spacing:5
    Text {
            text:"المعاقبين"
            font.pixelSize: 17
            font.bold:true
            anchors.right:parent.right
            
            Layout.alignment: Qt.AlignVCenter
        }
    RowLayout {
        width: parent.width
        spacing:20
        LayoutMirroring.enabled:true
        Text {
            
            anchors.right:parent.right
            text:"إستفادة المعاقبين من الإجازة"
            font.pixelSize: 16
            Layout.alignment: Qt.AlignVCenter
            // Layout.fillWidth: true
            horizontalAlignment: Text.AlignLeft
            
        }
        Item { Layout.fillWidth: true; height: 50;}
        Yswitch {Layout.alignment: Qt.AlignVCenter; size:19}
        Item { Layout.fillWidth: true; height: 50;}


    } 
    RowLayout {
        width: parent.width
        spacing:20
        LayoutMirroring.enabled:true
        Text {
            text:" (Reset) إعادة تعيين المعاقبين "
            font.pixelSize: 16
            Layout.alignment: Qt.AlignVCenter
            horizontalAlignment: Text.AlignLeft

        }
        Item { Layout.fillWidth: true; height: 50;}
        YButton{
                // callback:records.NextCode
                text:"↻"
                enabled:true
                callback:()=>{
                    candidatesBackend.resetGrounded()
                }
            }
        Item { Layout.fillWidth: true; height: 50;}


    } 
}