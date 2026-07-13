            Item{
                id: filters
                width: parent.width
                height: 100
                anchors.top: header.bottom
                Column{
                    spacing: 10
                Repeater {
                    model:[{'title': 'الرتبة', 'options': ['ملازم', 'ملازم أول']}, {'title': 'الفصيلة', 'options': ['1', '2']}]
                    delegate:Column{
                        spacing: 5
                        // Text{
                        //     text: modelData.title
                        //     font.pixelSize: 16
                        //     color: Qt.rgba(0.21, 0.21, 0.21)
                        // }
            YFilter {
                anchors.top: filters.top
                id: filters
                width: parent.width
                height: 100
                items: ["01", "02"]
            }
                    }
                }
                }
            }