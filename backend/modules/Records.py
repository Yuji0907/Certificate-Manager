from db.data_base import Database
from PySide6.QtCore import QObject, Signal, Property,Slot
from db.Schemas import RECORDES
from datetime import datetime
class RecordBackend(QObject):
    lastCodeChanged = Signal()  
    newCodeChanged = Signal()  
    today = datetime.today()

    def __init__(self,db):
        super().__init__()
        self.db = db
        self.checkEmptyRecord()
        self.jump_step =-1
        self._lastCode  =self.getLastCode()
        self.lastCodeChanged.emit()
        self._newCode = self._lastCode +1


    @Slot()
    def setLastCode(self):
        pass
    

#   - records( id, date, time, total_number, last_code)
    @Slot(list)
    def newRecord(self,record):
        self.db.insert(RECORDES,record)
        self._newCode = record[0][-1] +1
        self.newCodeChanged.emit()


    def checkEmptyRecord(self):
        query  ="SELECT last_code FROM records"
        rows = self.db.execute_query(query) 
        if len(rows) == 0:
            self.newRecord([[datetime.today().strftime("%d/%m/%y"),datetime.now().time().strftime("%H:%M:%S"),0]])
        return 1
        
    def getLastCode(self):
        query  ="SELECT last_code FROM records"
        rows = self.db.execute_query(query) 
        if(len(rows)==0):
            return 0
        return rows[-1][0]
    
    def getrecordsCount(self):
        query  ="SELECT Count(*) FROM records"
        rows = self.db.execute_query(query) 
        return rows[0][0]
    
    @Slot()    
    def getLastRecord(self):
        query  ="SELECT id FROM records"
        rows = self.db.execute_query(query) 
        return rows[-1][0] 
        

    def jump(self,direction:bool):
        recordesCount =self.getrecordsCount() * -1
        step=1 if direction else -1
        self.jump_step+=step 
        if(self.jump_step < recordesCount):
            self.jump_step=recordesCount

        if(self.jump_step >-1):
            self.jump_step=-1

        
        print(self.jump_step)
        # self.jump_step= 0 if self.jump_step> 0 else  
    @Slot()    
    def PrevCode(self):
        self.jump(direction=False)
        query  ="SELECT last_code FROM records"
        rows = self.db.execute_query(query) 
        self._newCode = rows[self.jump_step][0] +1
        self.newCodeChanged.emit()


    @Slot()    
    def NextCode(self):
        self.jump(direction=True)
        query  ="SELECT last_code FROM records"
        rows = self.db.execute_query(query) 
        self._newCode = rows[self.jump_step][0] +1
        self.newCodeChanged.emit()


    @Property(int,notify=lastCodeChanged)
    def lastCode(self):
        return self.getLastCode() +1

    @Property(int,notify=newCodeChanged)
    def newCode(self):
        return self._newCode
    
    # @newCode.setter(int)
    # def newCode(self,value):
    #     if self._newCode != value:
    #         self._newCode = value
    #         self.newCodeChanged.emit()

    @Slot(int)
    def setNewCode(self,value):
        print(value)
        if value==0:
            # print(self.lastCode)
            self._newCode = self.getLastCode() +1
            self.newCodeChanged.emit()
        else:
            value = int(value)
            if self._newCode != value:
                self._newCode = value
                self.newCodeChanged.emit()
    