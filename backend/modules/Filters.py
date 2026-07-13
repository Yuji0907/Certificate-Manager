from db.data_base import Database

from PySide6.QtCore import QObject, Signal, Property,Slot

class Filters(QObject):
    filtersDataChanged = Signal()  # pyqtSignal -> Signal
    def __init__(self,db):
        super().__init__()
        self.db = db
        self._filterOptions = []
        self._filtersData = []
        self.loadFilters()
        # self._filtersData = self._filtersData.reverse()
        # self.filtersDataChanged.emit()

    @Slot()
    def loadFilters(self):
        self._filtersData = []
        query = "SELECT g.name AS grade_name, s.section_number, s.id AS section_id FROM sections s   JOIN grades g ON s.grades_id = g.id;" 
        rows = self.db.execute_query(query)
        rows= rows[::-1]
        grade =""
        filters={}
        for row in rows :
            print(row)
            if not (row[0]==grade):
                print(row[0])
                filters={"title":row[0],"options":[]}
                self._filtersData.append(filters)
                grade= row[0]
            try:
                if(int(row[1])>=10):
                    filters["options"].append([f"{row[1]}الفصيلة",row[2]])
                else:
                    filters["options"].append([f"0{row[1]}الفصيلة",row[2]])
            except:
                if(type(row[1]) == str):
                    filters["options"].append([f"{row[1]}",row[2]])

            
        print("filters")
        print(self._filtersData)

        self.filtersDataChanged.emit()



    @Property(list, notify=filtersDataChanged)  
    def filtersData(self):
        return self._filtersData
    
    @filtersData.setter
    def filtersData(self, value):
        if self._filtersData != value:
            self._filtersData = value
            self.filtersDataChanged.emit()