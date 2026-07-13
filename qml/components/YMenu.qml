
import QtQuick.Controls
import QtQuick.Window
import QtQuick.Layouts
import QtQuick.Dialogs



MenuBar{
        FileDialog{
        id:fileDialog
        title:"selectfile"
        fileMode: FileDialog.OpenFiles
        nameFilters:["Excel Files (*.xlsx *.xls)"]
        onAccepted:{
            console.log(fileDialog.selectedFiles)
            dataBackend.importData(fileDialog.selectedFiles)
            filtersData.loadFilters()
            candidatesBackend.hidrate()
            // let cleanLocalPath = Qt.resolvedUrl(fileDialog.selectedFiles).toLocalFile()

        }

    }
    id:yMenu
    LayoutMirroring.enabled:true
    LayoutMirroring.childrenInherit:true
    Menu{        
        title:"&قوائم"
        Action{text:"إضافة&";onTriggered:fileDialog.open()}
        Action{text:"عرض&";onTriggered:console.log("عرض")}
        Action{text:"إعادة التعيين&";onTriggered:{
            dataBackend.clearLists()
            candidatesBackend.clear()
            filtersData.loadFilters()

            }
            }
    }
}

