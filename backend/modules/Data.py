from db.importData import  DataImporter
from PySide6.QtCore import QObject, Signal, Property,Slot
# from db.data_base import Database
from PySide6.QtCore import QUrl
class Data(QObject):
    dataLinksChanged = Signal()  
    
    def __init__(self,db):
        super().__init__()
        self.importer = DataImporter(db)

        self._dataLinks =[]


    @Property(list, notify=dataLinksChanged)  
    def dataLinks(self):
        return self._dataLinks

    @dataLinks.setter
    def date(self,value):
            self._dataLinks = value
            self.dataLinksChanged.emit()
    @Slot()
    def clearLists(self):
        self.importer.clearLists()

    @Slot(list)
    def importData(self,links):
        self._dataLinks = links 
        self.dataLinksChanged.emit()
        paths = [QUrl(link).toLocalFile() for link in links]
        self.importer.import_data(links=paths)


