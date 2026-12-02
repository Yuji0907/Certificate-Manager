import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Dialogs
import "../Theme"


Card{
    property bool showCalender: false
    property var dtLoader
    signal valueChanged(bool showCalender)
    Column{
        id:rootColumn
        property int columnsCount:height >700 ? 1:2
        readonly property int breakPoint:
                height<640 ? 0:
                height<960 ? 1:
                height<1280 ? 2:
                height<1600 ? 3:
                height<1920 ? 4:5
        anchors.fill:parent
        Component.onCompleted: {
        console.log("hieght")
        console.log(height)
        // console.log(breakPoint-)
        }
        anchors.margins:30

        //Top section =====================================
        // number and leave type
        GridLayout{
        width: parent.width
        rowSpacing:30
        columnSpacing:40
        columns:rootColumn.columnsCount
        rows:3 - rootColumn.columnsCount
        
        RowLayout {
            spacing:10  
            Layout.fillWidth: true;        
            Item { Layout.fillWidth: true; height: 50;}
            YButton{
                text:"↶"
                callback:records.PrevCode
                enabled:true
            }
            Rectangle {
                height:35
                radius: 10         
                Layout.minimumWidth:40
                // Layout.fillWidth: true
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
        YCombobox{
            Layout.fillWidth: true;        
            title:"نوع الإجازة"
            comboList:[
            "إجازة نهاية الأسبوع",
            "إجازة إستثنائية",
            "إجازة نهاية المرحلة الأولى",
            "إجازة نهاية المرحلة الثانية",
            "إجازة نهاية المرحلة الثالثة",
            ]
        }
        
    }
        
    // ====================================
    // leave date and time
    Spacer {align:"right";spacing:20}
    Text {
                width:parent.width
                horizontalAlignment: Text.AlignRight
                text: "تاريخ و وقت الإجــازة"
                font.pixelSize: 18
                font.bold:true
                color: Qt.rgba(0.21, 0.21, 0.21)
            }
    GridLayout{
        width: parent.width
        rowSpacing:30
        
        columnSpacing:40
        Component.onCompleted: {
            console.log(height)
            console.log("height")
            console.log(rootColumn.columnsCount)
        }
        columns:rootColumn.columnsCount
        rows:3 - rootColumn.columnsCount
        
        RowLayout {
                id:leave_date
                Layout.fillWidth: true;        
                spacing: 10
                Item { Layout.fillWidth: rootColumn.columnsCount!=2 ; height: 50;}
                YdateTimeInput {
                    id:dt1
                    Layout.fillWidth: true;
                    height:40
                    fontsize:12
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
                // Layout.fillWidth: rootColumn.columnsCount!=2 ;
                text:"إبتداء من";
                 font.bold:true
            }

        }


        RowLayout {
            id:leave_date02
            spacing: 10                
            Layout.fillWidth: true;        

            Item { Layout.fillWidth:rootColumn.columnsCount!=2  ; height: 50;}
            YdateTimeInput {
                Layout.fillWidth: true;
                
                height:40
                fontsize:12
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
                text:"إلى غايــة";
                // Layout.fillWidth: rootColumn.columnsCount!=2 ;
                font.bold:true
            }

        }
    }
    Spacer {align:"right";spacing:10}
    // ======================================
    // =============
    //   filters
    // =============
    ScrollView{
        id:scrool
        width: parent.width
    height:rootColumn.height >700 ? 300:200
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
    // ==============================

    // =============
    // additional settings
    // =============

    AdditionalSettings {
        width: parent.width
        parentSize:width
    }

    RowLayout{
            width: parent.width
            YButton{
        enabled:printBackend.checklistCompleted && !printBackend.printStatus 
        text:printBackend.printStatus ?"إنشـــاء......":"إنشاء الملف"
        spacing:"normal"
        text_size:rootColumn.columnsCount ==2? 12 :14
        callback:()=>{
            console.log("printing")
                let lastNumber =0
                    lastNumber = records.newCode + candidatesBackend.exceptionalCandidates.length -1
                    printBackend.submitt()

                records.newRecord([[dateTimeEnd.date,dateTimeEnd.time,lastNumber]])
                candidatesBackend.applyGrounding(printBackend.includeGrounged)
            }
    }
        YButton{
        visible:true
        text:"إضافة"
        spacing:"normal"
        enabled:printBackend.checklistCompleted && !printBackend.printStatus 
        callback:()=>{
            noteDialog.open()

        }
    }
    YButton{
        visible: candidatesBackend.exceptionalCandidates.length >0
        enabled: candidatesBackend.exceptionalCandidates.length >0
        text:!candidatesBackend.toggleList?"إظهار القائمة":"إخفاء القائمة"
        text_size:rootColumn.columnsCount ==2? 12 :14
        spacing:"normal"
        callback:()=>{
            candidatesBackend.toggleList = !candidatesBackend.toggleList
            candidatesBackend.toggleExList()
            console.log(candidatesBackend.toggleList )
        }
    }
    }



    }
    Popup {
    id: noteDialog
    modal: true
    focus: true
    anchors.centerIn: Overlay.overlay
    width: 700
    padding: 20
    closePolicy: Popup.CloseOnEscape

    onOpened: {
        noteField.text = ""
        noteField.forceActiveFocus()
    }

    // same logic that used to be in the "إضافة" button
    function addGroup() {
        printBackend.note = noteField.text.trim()
        if (candidatesBackend.exceptionalCandidates.length > 0) {
            printBackend.add_group(candidatesBackend.exceptionalCandidates, records.newCode, true)
        } else {
            printBackend.add_group(candidatesBackend.candidates, records.newCode, false)
        }
        noteDialog.close()
    }

    background: Rectangle {
        radius: 12
        color: "white"
        border.color: "#dddddd"
    }

    contentItem: ColumnLayout {
        spacing: 15
        LayoutMirroring.enabled: true
        LayoutMirroring.childrenInherit: true

        Text {
            Layout.fillWidth: true
            horizontalAlignment: Text.AlignRight
            text: "إضافة ملاحظة"
            font.pixelSize: 18
            font.bold: true
            color: Qt.rgba(0.21, 0.21, 0.21)
        }

        ScrollView {
            Layout.fillWidth: true
            Layout.preferredHeight: 120
            TextArea {
                id: noteField
                wrapMode: TextArea.Wrap
                horizontalAlignment: Text.AlignRight
                placeholderText: "اكتب الملاحظة هنا (اختياري)"
                font.pixelSize: 14
                background: Rectangle {
                    radius: 8
                    color: "#f5f5f5"
                    border.color: noteField.activeFocus ? "#888" : "#ddd"
                }
            }
        }

        RowLayout {
            Layout.fillWidth: true
            spacing: 10
            YButton {
                text: "إضافة"
                spacing: "normal"
                callback: () => noteDialog.addGroup()
            }
            YButton {
                text: "بدون ملاحظة"
                spacing: "normal"
                callback: () => { noteField.text = ""; noteDialog.addGroup() }
            }
            YButton {
                text: "إلغاء"
                spacing: "normal"
                callback: () => noteDialog.close()
            }
        }
    }
}
}