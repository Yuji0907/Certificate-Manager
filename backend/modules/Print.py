from db.data_base import Database
from PySide6.QtCore import QObject, Signal, Property,Slot
from datetime import datetime
from backend.modules.DateTimePicker import DateTimePicker
from pdf_gen.src.pdfFiller import generate_certeficates,open_new_file
import threading
import time
class Print(QObject):
    Startchanged = Signal()  
    EndChanged = Signal()  
    groundedSignal = Signal()  
    leaveTypeSignal = Signal()  
    checklistCompletedSignal = Signal()  
    printedCountChanged = Signal()  
    printStatusChanged = Signal()  
    noteChanged = Signal()  
    isItExpChanged = Signal()  
    # includGroundedChanged = Signal()  
    _printStatus = False
    template =    {
        "num":"01",
        "name":"name01",
        "grade":"grade01",
        "section":"01",
    }
    generalInformation = {}
    grouped_data = []
    preped_data = []
    def __init__(self):
        self._dateTimeStart  = DateTimePicker()
        self._dateTimeEnd  = DateTimePicker()
        self._includeGrounded = False
        self._isItExp =False
        self._leaveType = ""
        self._note = ""
        self._printedCount = 0
        self._checklistCompleted = self._dateTimeStart._dateTimechecked and self._dateTimeEnd._dateTimechecked
        super().__init__()
        
    @Property(bool, notify=printStatusChanged)  
    def printStatus(self):
        return self._printStatus
    
    @Property(str, notify=noteChanged)  
    def note(self):
        return self._note
    
    @note.setter
    def note(self, value):
        if self._note != value:
            self._note = value
            self.noteChanged.emit()

    @Property(bool, notify=checklistCompletedSignal)  
    def checklistCompleted(self):
        return self._checklistCompleted
    
    @Slot()
    def checklistValidator(self):
        self._checklistCompleted = self._dateTimeStart._dateTimechecked and self._dateTimeEnd._dateTimechecked
        print("self._checklistCompleted" )
        print(self._checklistCompleted )
        self.checklistCompletedSignal.emit()

    @Property(bool, notify=groundedSignal)  
    def includeGrounged(self):
        return self._includeGrounded
    
    @includeGrounged.setter
    def includeGrounged(self, value):
        if self._includeGrounded != value:
            self._includeGrounded = value
            self.groundedSignal.emit()



    
    
    @Property(str, notify=leaveTypeSignal)  
    def leaveType(self):
        return self._leaveType
    
    @Property(bool, notify=isItExpChanged)  
    def isItExp(self):
        return self._isItExp
    
    
    @leaveType.setter
    def leaveType(self, value):
        if self._leaveType != value:
            print(value)
            self._isItExp = value == "إجازة إستثنائية" 
            self.isItExpChanged.emit()
            print(self._isItExp )
            self._leaveType = value
            self.leaveTypeSignal.emit()

    @Property(int, notify=printedCountChanged)  
    def printedCount(self):
        return self._printedCount
    
    @Property(object, notify=Startchanged)  
    def dateTimeStart(self):
        return self._dateTimeStart
    
    @Property(object, notify=EndChanged)  
    def dateTimeEnd(self):
        return self._dateTimeEnd
    # @Slot()

    def prep_candidatesdata(self,data,numbering,exceptional):
        # data = data[1:]
        self._printedCount=0
        print('data')
        print(data)
        self.preped_data=[]
        keys= list(self.template.keys())
        for item in  data:
            item = item[1:]
            if item[4] == 1 and not exceptional and not self._includeGrounded:
                continue
            
            self._printedCount+=1
            self.printedCountChanged.emit()

            self.template={}
            item=item[:len(keys)]
            for indx,key in enumerate(keys):
                if indx == 0:
                    self.template[key] = numbering
                else:
                    self.template[key] = item[indx]
            numbering+=1
            self.preped_data.append(self.template)

    def SetPritnStatus(self):
        self._printStatus = not self._printStatus
        self.printStatusChanged.emit()
        
    @Slot()
    def submitt(self) :
        open_new_file()
        self.SetPritnStatus()
        # self.pdfGen_thread = threading.Thread(target=lambda:generate_certeficates(self.preped_data,callback=self.SetPritnStatus))
        self.pdfGen_thread = threading.Thread(target=lambda:generate_certeficates(self.grouped_data,callback=self.SetPritnStatus))
        self.pdfGen_thread.start()
        self.grouped_data= []

    @Slot(list,int,int)
    def add_group(self,candidates,numbering,exceptional) :
        self.prep_candidatesdata(candidates,numbering,exceptional)
        today = datetime.today().strftime("%d/%m/%Y")
        self.generalInformation  = {
        "start_date":self._dateTimeStart.date,
		"start_time":self._dateTimeStart.time,
		"end_date": self._dateTimeEnd.date,
		"end_time":self._dateTimeEnd.time,
        # "leave_type":"إجازة نهاية المرحلة الثالثة",  #<=====
        "leave_type":self.leaveType,  #<=====
        # "leave_type":"إجازة نهاية الأسبوع ",
        "school":"المدرسة الوطنية للحماية المدنية",
		"today":today,
        "note": f"ملاحظة: {self._note}" if self._note else "",
        # "note":"ملاحظة : الإلتحاق بالمدرسة الوطنية أيام الخميس والجمعة يكون على الساعة20:00 مساءا"
        # "note":"ملاحظة :على المعني الإلتحاق بمكان إجرائه للتربص التطبيقي يوم 2026/08/02 على 08:00 صباحا"
        }
        self.grouped_data.append([self.generalInformation,self.preped_data])
        print([self.generalInformation,self.preped_data])
        
        
        




