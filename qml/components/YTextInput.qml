import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../Theme"



Item {
    id:textinput
    property string placeHolder: "type here"
    property string cursorAlign : "right"
        property int fontsize: 11
        property int radius:10
            property var callback
            property var validator
            property var value:null
            // height:20
            Rectangle {
                anchors.fill: parent
                radius: parent.radius
                anchors.verticalCenter: parent.verticalCenter
                border.width: 1
                color:Theme.current.transparent
                border.color: "#ccc"
                // color:"red"
            }

            TextInput {
                id: input
                text:value
                anchors.margins: (textinput.height - input.implicitHeight) / 2
                font.pixelSize: fontsize
                anchors.fill: parent
                // cursorShape: Qt.IBeamCursor
                // LayoutMirroring.enabled:true
                LayoutMirroring.childrenInherit:false
                LayoutMirroring.enabled:false
                horizontalAlignment:textinput.cursorAlign==="left"?TextInput.AlignLeft:TextInput.AlignRight
                validator:textinput.validator?textinput.validator:null
                onTextChanged: {
                    if(callback){
                        callback(text)
                        
                    }else{

                    const pasedText =parseInt(text)
                    if (!isNaN(pasedText))
                    {
                        console.log("pasedText")
                        console.log(pasedText)
                        candidatesBackend.search(pasedText)
                    }

                    else
                        candidatesBackend.search(text)
                    }
                }
                }

                Text {
                    text: placeHolder
                    color: "#888"
                    anchors.fill: parent
                    font.pixelSize: fontsize
                    anchors.margins: (textinput.height - input.implicitHeight) / 2
                    anchors.left: parent.left
                    visible: input.text.length === 0
                }
                // MouseArea {
                //     anchors.fill: parent
                //     hoverEnabled: true
                //     cursorShape: Qt.IBeamCursor
                // }

            }