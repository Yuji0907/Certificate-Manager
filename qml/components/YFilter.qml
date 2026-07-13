
import QtQuick
import QtQuick.Controls
import QtQuick.Window
import "../theme"
import Qt5Compat.GraphicalEffects


Flow {
    property var items: []  
    id:flowfilter
    spacing:10
    layoutDirection: Qt.RightToLeft
    // anchors.fill: parent
    // anchors.margins: 10
    property int standAlone: -1
        // clip : true
        Repeater {
            model: items.slice().reverse()
            // id : rep
            delegate: Rectangle {
                id:item

                        // anchors.margins: 10

                width: textFilter.implicitWidth + 20
                height: textFilter.implicitHeight + 20
                // anchors.centerIn: parent
                property var selected: {
                    return candidatesBackend.filterList.indexOf(modelData[1])>=0
                }
                Rectangle{
                    width: parent.width
                    height: parent.height
                    radius:50
                Rectangle {
                    Text {
                        id: textFilter
                        text: modelData[0]
                        font.bold:true
                        anchors.centerIn: parent
                        color : selected? Theme.current.surface: Theme.current.primary
                    }
                    id :checkbox
                    color: selected? Theme.current.primary: Theme.current.background
                    border.color: Theme.current.borderDark
                    border.width: selected?0:1
                    anchors.fill: parent
                    radius:50

                }
                }
                MouseArea {
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onDoubleClicked: {
                        // console.log("dclick")
                        // console.log(isSelected)
                        candidatesBackend.filterStandAlone(modelData[1])

                    }
                    onPressAndHold: {
                        const isSelected = candidatesBackend.filterList.indexOf(modelData[1])>=0
                        console.log("Hold")
                        console.log(isSelected)
                        candidatesBackend.reset()

                    }
                    onClicked: {
                        const isSelected = candidatesBackend.filterList.indexOf(modelData[1])>=0
                        const reversed_list =items.slice().reverse()
                        console.log("click")
                        console.log(isSelected)
                        if (isSelected)
                        {
                            candidatesBackend.filterOutCandidates(reversed_list[index][1])
                        }else {
                        candidatesBackend.filterInCandidates(reversed_list[index][1])
                    }

                }
                onEntered:{
                    item.scale=1.02
                }
                onExited:{
                    item.scale=1.0
                }
            }
            // DropShadow {
            //     anchors.fill: checkbox
            //     source: checkbox
            //     radius: 7
            //     samples: 20
            //     color: '#94888888'
            //     verticalOffset: 1
            // }
        }
    }
}
