
import QtQuick
import "../Theme"

Rectangle {
    property int borderwidth: 1
        property int spacing: 10
            property int padding: 40
                property string align: "center"
                    implicitWidth: parent.width
                    implicitHeight: spacing
                    color:Theme.current.transparent
                    Rectangle {
                        // anchors.margins: 20
                        anchors.horizontalCenter: align === "center" ? parent.horizontalCenter : undefined
                        anchors.verticalCenter: parent.verticalCenter
                        anchors.right: align === "right" ? parent.right : undefined
                        anchors.left: align === "left" ? parent.left : undefined
                        implicitWidth: parent.width -padding
                        implicitHeight: borderwidth
                        color: Theme.current.borderDark
                    }
                }