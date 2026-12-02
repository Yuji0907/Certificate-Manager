import QtQuick
import QtQuick.Controls
import "../theme"
// import "../Assets/icons"
// form dateTime import date
Card {
    id:mainContainer
    property color surfaceCalender: '#00ffffff'

        property int marginsValue: 10
            width: 300 + marginsValue
            height: today.height + daysHeader.height +grid.height + marginsValue
            property var dateTimeObj
            property var isranged: false

            property var lowestDay: {
                if (isranged){
                    const [day, month, year]= dateTimeStart.date.split("/")
                    return new Date(year, month - 1, day).getDate()
                }else {
                    return todaysDay()
                }
            }

            property var currentDate: {
            if (dateTimeObj.date.startsWith("dd"))
                if (isranged)
                {
                    const [day, month, year]= dateTimeStart.date.split("/")
                    return new Date(year, month - 1, day)
                }else
                    return new Date()
            else {
                const [day, month, year]= dateTime.date.split("/")
                return new Date(year, month - 1, day)
            }

            }

        Component.onCompleted: {
            dateTime.date = `${currentDate.getDate()}/${ currentDate.getMonth()+1}/${currentDate.getFullYear()} `
        }

        function daysInMonthCount (date){
            return new Date(date.getFullYear(), date.getMonth()+1, 0).getDate()
        }

        function setMonth(num) {
            const today = new Date();

            let month = currentDate.getMonth() + num;
            let year = currentDate.getFullYear();

            // Don't allow months before the current month
            if (
                year < today.getFullYear() ||
                (year === today.getFullYear() && month < today.getMonth())
            ) {
                month = today.getMonth();
                year = today.getFullYear();
            }

            const day =
                month === today.getMonth() && year === today.getFullYear()
                    ? today.getDate()
                    : 1;

            currentDate = new Date(year, month, day);
        }

        function getTheFirstDay(date){
            return new Date(date.getFullYear(), date.getMonth(), 1).getDay()
        }

        function todaysDay(){
            let today = new Date()
            console.log(today.getDate())
            return today.getDate()
        }

        Rectangle {
            id:calenderContainer

            anchors.fill: parent
            // anchors.bottomMargin: 20
            anchors.margins: mainContainer.marginsValue
            // color:"red"
            color:Theme.current.transparent
            Rectangle {
                id : today
                width: parent.width
                height: todayText.implicitHeight
                color:Theme.current.transparent
                // color:"red"
                Row{
                        width: parent.width
                        spacing:10
                        // anchors.left: parent.left
                    Text {
                        width: parent.width /2
                        // anchors.left: parent.left
                        anchors.margins: 10
                        id: todayText
                        font.pixelSize: 18
                        text: {
                            const month = currentDate.toLocaleDateString(Qt.locale(), "MMMM")
                            return `${month} ${currentDate.getFullYear()}`
                        }
                }

                YIcon{
                    svgPath:"../../Assets/icons/circle-chevron-left-solid-full.svg"
                        callback:()=>{
                        setMonth(-1)
                    }
                }
                YIcon{
                    svgPath:"../../Assets/icons/circle-chevron-right-solid-full.svg"
                        callback:()=>{
                        setMonth(1)
                    }
                }

                }


            }


            // header =============
            Row {

                id:daysHeader
                width:parent.width
                height: 20
                // spacing: 1
                anchors.top: today.bottom


                Repeater {
                    model: ["sun", "mon", "tue", "wed", "Thu", "Fri", "Sat"]
                    Text {
                        property int startingDay: getTheFirstDay(currentDate)

                        width: parent.width / 7
                        id: days
                        text: qsTr(modelData)
                        color: "black"
                        // font.bold: true
                        horizontalAlignment: Text.AlignHCenter
                    }
                }
            }
            // Calender Grid ===============
            Grid {
                id: grid
                columns:7
                width:parent.width
                height:180
                anchors.top: daysHeader.bottom
                // property int rangedDay: todaysDay(currentDate)
                property int selectedDay: currentDate.getDate()
                Component.onCompleted: {
                    console.log(selectedDay)
                }
                Repeater {
                    model: 42
                    Rectangle {
                        property int startingDay: getTheFirstDay(currentDate)
                        property int lastDay: daysInMonthCount(currentDate)
                        property int currentDay: index - startingDay +1

                            property bool valid: (index - startingDay) >= 0 && (index - startingDay) <lastDay
                                radius: 500
                                color: currentDay === grid.selectedDay?Theme.current.surfaceCalenderSelected :surfaceCalender
                                width: parent.width / 7
                                height: grid.height / 6
                                Text {
                                    id: day
                                    text: valid ?currentDay:""
                                    color : currentDay === grid.selectedDay? "white":Theme.current.text
                                    font.bold : currentDay === grid.selectedDay
                                    anchors.centerIn: parent
                                    horizontalAlignment: Text.AlignHCenter
                                }
                                MouseArea {
                                    anchors.fill: parent
                                    enabled: valid
                                    hoverEnabled: true
                                    cursorShape: Qt.PointingHandCursor
                                    onClicked: {
                                        console.log(index - startingDay +1)
                                        const selected = index - startingDay +1
                                        const selected_date = new Date(currentDate.getFullYear(), currentDate.getMonth(), selected)
                                        if (selected_date<currentDate)
                                            return
                                        grid.selectedDay= selected_date<currentDate?lowestDay:selected
                                        dateTime.date = `${selected}/${ currentDate.getMonth()+1}/${currentDate.getFullYear()} `
                                    }
                                }
                            }

                            // spaci
                        }
                    }

                }


            }