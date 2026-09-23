import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Dialogs
import "../Theme"

Card {
    property bool showCalender: false
        property var dtLoader
        signal valueChanged(bool showCalender)
        Column {
            anchors.fill:parent
            anchors.margins:30
            // spacing:5

// =================================
// File Dialog
// =================================

    // FileDialog{
    //     id:fileDialog
    //     title:"selectfile"
    //     fileMode: FileDialog.OpenFiles
    //     nameFilters:["Excel Files (*.xlsx *.xls)"]
    //     onAccepted:{
    //         console.log(fileDialog.selectedFiles)
    //     }

    // }
    // YButton{
    //     text:"↥"
    //     spacing:"tight"
    //     callback:()=>{
    //         fileDialog.open()
    //     }
    // }

            RowLayout {
            width: parent.width
            spacing:10          
            Item { Layout.fillWidth: true; height: 50;}
            // Item { Layout.fillWidth: true; height: 50;}
            YButton{
                text:"↶"
                callback:records.PrevCode
                enabled:true
            }
            Rectangle {
                height:35
                radius: 10              
                Layout.fillWidth: true
                YTextInput {
                    anchors.fill: parent
                    placeHolder: records.lastCode
                    value:records.newCode
                    // value:records.lastCode == records.newCode ? null : records.newCode
                    cursorAlign:"left"
                    radius:parent.radius
                    validator:IntValidator{
                        bottom:0
                        top:9999999
                    }
                    fontsize:12
                    callback: (value)=>{
                        records.setNewCode(value)
                        console.log(records.newCode)
                    }
                }
            }
            YButton{
                callback:records.NextCode
                text:"↷"
                enabled:true
            }
            Item { Layout.fillWidth: true; height: 50;}
            Text {
                text:"رقم الإجازة"
                font.bold:true
                font.pixelSize: 16
                Layout.alignment: Qt.AlignVCenter
            }

        } 

    // Spacer {align:"right";spacing:10}
    YCombobox{
        title:"نوع الإجازة"
        comboList:["إجازة نهاية الأسبوع","إجازة إستثنائية"]
    }

    Spacer {align:"right";spacing:20}
            Text {
                width:parent.width
                horizontalAlignment: Text.AlignRight
                text: "تاريخ و وقت الإجــازة"
                font.pixelSize: 18
                font.bold:true
                color: Qt.rgba(0.21, 0.21, 0.21)
            }

            RowLayout {
                id:leave_date
                width: parent.width
                spacing: 10
                Item { Layout.fillWidth: true; height: 50;}
                YdateTimeInput {
                    id:dt1
                    width:200
                    height:40
                    fontsize:14
                    dateTime:dateTimeStart
                    MouseArea {
                        hoverEnabled: true
                        cursorShape: Qt.PointingHandCursor
                        anchors.fill: parent
                        onClicked: {
                            dtLoader.setSource("YDateTimePicker.qml", {
                            dateTime:dateTimeStart
                        })
                        // printBackend.checklistValidator()
                    }
                }
            }
            Text {
                text:"إبتداء من"; font.bold:true
            }

        }


        RowLayout {
            id:leave_date02
            width: parent.width
            spacing: 10
            Item { Layout.fillWidth: true; height: 50;}
            YdateTimeInput {
                width:200
                height:40
                fontsize:14
                dateTime:dateTimeEnd
                enabled:dateTimeStart.dateTimechecked
                MouseArea {
                    anchors.fill: parent
                    hoverEnabled: true
                    cursorShape: Qt.PointingHandCursor
                    onClicked: {
                        dtLoader.setSource("YDateTimePicker.qml", {
                        dateTime:dateTimeEnd,
                        ranged:true

                    })

                }
            }
        }
        Text {
            text:"إلى غايــة"; font.bold:true
        }

    }

    // =============
    //   filters
    // =============
    ScrollView{
        id:scrool
        width: parent.width
    height:100
    ScrollBar.vertical.policy : ScrollBar.AsNeeded
    ScrollBar.horizontal.policy : ScrollBar.AlwaysOff
    Column {
        // enabled:false
        width: scrool.width - scrool.width*0.05
        // anchors.rightMargin: 200
        spacing:5
        Repeater {
            model:filtersData.filtersData
            delegate:Rectangle {
                width:parent.width 
                height:content.implicitHeight
                // color:"red"
                color: '#00f0f0f0'
 
                Column {
                    id : content
                    // anchors.fill: parent
                    width: parent.width
                    anchors.right:parent.right
                    anchors.bottom: parent.bottom
                    spacing:5
                    Text {
                        width:parent.width
                        horizontalAlignment: Text.AlignRight
                        text: modelData.title
                        font.pixelSize: 18
                        font.bold:true
                        color: Qt.rgba(0.21, 0.21, 0.21)
                    }

                    YFilter {
                        width:parent.width
                        // height: Math.round(parent.height * 0.3)
                        items:modelData.options
                        anchors.right:parent.right
                    }
                    }
                    // Item {width: parent.width;height:10}
                }
            }
        }
    }

    



    
    // =============
    // additional settings
    // =============
    Spacer {align:"right";spacing:10}


    // Spacer {align:"right";spacing9:5}
    AdditionalSettings {}
    Spacer {align:"right";spacing:5}
    RowLayout{
            width: parent.width
            YButton{
        enabled:printBackend.checklistCompleted && !printBackend.printStatus 
        text:printBackend.printStatus ?"إنشـــاء......":"إنشاء الملف"
        spacing:"normal"
        callback:()=>{
            console.log("printing")
                let lastNumber =0
                if(candidatesBackend.exceptionalCandidates.length >0){
                    console.log("exeptional")
                    printBackend.submitt(candidatesBackend.exceptionalCandidates,records.newCode,true)
                    lastNumber = records.newCode + candidatesBackend.exceptionalCandidates.length -1
                }
                else{
                    printBackend.submitt(candidatesBackend.candidates,records.newCode,false)
                    lastNumber = records.newCode + printBackend.printedCount -1
                }
                console.log("include")
                console.log(printBackend.includeGrounged)

                records.newRecord([[dateTimeEnd.date,dateTimeEnd.time,lastNumber]])
                candidatesBackend.applyGrounding(printBackend.includeGrounged)
            }
    }

    YButton{
        visible: candidatesBackend.exceptionalCandidates.length >0
        enabled: candidatesBackend.exceptionalCandidates.length >0
        text:!candidatesBackend.toggleList?"إظهار القائمة":"إخفاء القائمة"
        spacing:"normal"
        callback:()=>{
            candidatesBackend.toggleList = !candidatesBackend.toggleList
            candidatesBackend.toggleExList()
            console.log(candidatesBackend.toggleList )
        }
    }
    }


}

}


