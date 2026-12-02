import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../theme"
RowLayout{
    id:combo
    property string title
    property var comboList
    anchors.right:parent.right
    spacing:5
    Item { Layout.fillWidth: true; height: 50;}
    
    ComboBox{
        id:comboB
        model: comboList
        background:Rectangle{
                    width: parent.width
        height: parent.height
        color: Theme.current.background
        radius: 10
        antialiasing: true
        border.color: Theme.current.borderColor
        border.width: 1
        // anchors.margins: 10
        }
        contentItem:Text{
            text:comboB.displayText
            padding:5
            leftPadding:30
            rightPadding:10
            font.pixelSize: 14
        }
        indicator:Text{
            text:"\u25BC"
            color:Theme.current.primary
            anchors.leftMargin: 10
            anchors.left: parent.left
            anchors.verticalCenter: parent.verticalCenter
            }
            
        onCurrentTextChanged:{ 
            printBackend.leaveType=currentText
            print(printBackend.leaveType)
            candidatesBackend.resetSelection()
            candidatesBackend.refresh()
        }
    }
            Item { Layout.fillWidth: true; height: 50;}
    Text{
        // anchors.verticalCenter: parent.verticalCenter
        text: combo.title
        font.bold:true
        font.pixelSize: 16
    }
}
