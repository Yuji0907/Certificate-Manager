import QtQuick
import QtQuick.Layouts

Card {
    Rectangle{
        anchors.fill: parent
        anchors.margins: 10

        RowLayout{
            id : main
            spacing:10
        property var stat : candidatesBackend.stat
        anchors.right: parent.right
            Row{
                Text{font.pixelSize: 15
                    font.bold:true
                text:` ${main.stat.candidatesCount}`}
                Text{font.pixelSize: 15
                    font.bold:true
                text:`العدد الكـلي :`}
            }
            Row{
                Text{
                    font.pixelSize: 15
                    font.bold:true
                    text:{
                        if(printBackend.isItExp){
                            let CandidateLen  = candidatesBackend.exceptionalCandidates.length
                            return  `${CandidateLen>0? CandidateLen : candidatesBackend.candidates.length } :`

                        }

                        return`${printBackend.includeGrounged?candidatesBackend.candidates.length:(candidatesBackend.candidates.length - main.stat.groundedCount)} :`
                    }
                }
                Text{font.pixelSize: 15
                    font.bold:true
                text:`عدد الإجازات`  }
            }
            Row{
                Text{font.pixelSize: 15
                    font.bold:true
                text:` ${main.stat.groundedCount} :`}
                Text{font.pixelSize: 15
                    font.bold:true
                text:`عدد المعاقبين`}
            }
        }
    }

}