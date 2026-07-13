from db.data_base import Database
from PySide6.QtCore import QObject, Signal, Property,Slot

class DateTimePicker(QObject):
    valueChanged = Signal()  
    dateChanged = Signal()  
    timeChanged = Signal()  
    dateTimecheckedChanged = Signal()  
    
    def __init__(self):
        super().__init__()
        self._date ="dd/mm/yyyy"
        self._time ="hh:mm"
        self._value =[self._date,self._time]
        self._dateTimechecked = False


    @Property(bool, notify=dateTimecheckedChanged)  
    def dateTimechecked(self):
        return self._dateTimechecked

    @Property(list, notify=valueChanged)  
    def value(self):
        return self._value
    
    @Property(str, notify=dateChanged)  
    def date(self):
        return self._date
    
    @Property(str, notify=timeChanged)  
    def time(self):
        return self._time
    
    @value.setter
    def value(self,date,time):
            self._value = [date,time]
            self.valueChanged.emit()

    @date.setter
    def date(self,date):
            self._date = date
            self._dateTimechecked = self.dateTimeValidator()
            self.dateTimecheckedChanged.emit()
            self.dateChanged.emit()

    @time.setter
    def time(self,time):
            self._time = time
            self._dateTimechecked = self.dateTimeValidator()
            self.timeChanged.emit()
            self.dateTimecheckedChanged.emit()

    


    def dateTimeValidator(self):
        print("vaaalid")
        print(self._date !=  "dd/mm/yyyy" and self._time != "hh:mm")
        return self._date !=  "dd/mm/yyyy" and self._time != "hh:mm"



