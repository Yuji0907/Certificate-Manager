from db.data_base import Database

from PySide6.QtCore import QObject, Signal, Property

class Filters(QObject):
    filtersDataChanged = Signal()  # pyqtSignal -> Signal
    def __init__(self):
        super().__init__()
        self.db = Database()
        self._filterOptions = []
        self._filtersData = []
        self.loadFilters()
        # self._SectionfiltersData = {"title": "الفصيلة", "options": ["1", "2"]}
        # self._state = [{"title": "الحالة", "options": ["معاقب"]}]
        # self._filtersData.append(self._filterTitles)
        self._filtersData.extend(self._filtersData)
        # self._filtersData.extend(self._state)
    def loadFilters(self):
        query = "SELECT g.name AS grade_name, s.section_number FROM sections s   JOIN grades g ON s.grades_id = g.id;" 
        rows = self.db.execute_query(query)
        grade =""
        filters={}
        for row in rows :
            print(row)
            if not (row[0]==grade):
                print(row[0])
                filters={"title":row[0],"options":[]}
                self._filtersData.append(filters)
                grade= row[0]
            filters["options"].append(f"{row[1]}الفصيلة")
            
        print("filters")
        print(self._filtersData)

        self.filtersDataChanged.emit()
        
    @Property(list, notify=filtersDataChanged)  # PySide6 uses Property instead of pyqtProperty
    def filtersData(self):
        return self._filtersData
    
    @filtersData.setter
    def filtersData(self, value):
        if self._filtersData != value:
            self._filtersData = value
            self.filtersDataChanged.emit()