from db.data_base import Database
from PySide6.QtCore import QObject, Signal, Property,Slot
from .YTable import YTable
from db.Schemas import PENALTIES
from datetime import datetime

class CandidateBackend(QObject):
    candidatesChanged = Signal()  # pyqtSignal -> Signal
    candidatesTableChanged = Signal()  # pyqtSignal -> Signal
    filterListChanged = Signal()  # pyqtSignal -> Signal
    exceptionalCandidatesChanged = Signal()  # pyqtSignal -> Signal
    toggleListChanged = Signal()  # pyqtSignal -> Signal
    StatChanged = Signal()  # pyqtSignal -> Signal
    groundedCandidatesChanged = Signal()  # pyqtSignal -> Signal

    def __init__(self,db):
        super().__init__()
        self.db = db
        self.searchValue = ""
        self._candidates = []
        self._exceptionalCandidates = []
        self._filter_list=[]
        self._groundedCandidates=[]
        self._toggleList = False
        self._stat = {
            "candidatesCount":0,
            "groundedCount":0,
            # "selectedCount":0,
        }
        self.load_candidates()
        self._candidatesData=None
        self._candidatesData = YTable(self._candidates, [ "عدد العقوبات","الحالة","الفصيلة","الرتبة"," الاسم واللقب","رقم القيد","تحديد"])
        self.InitFilters()
        self.filtersTotalNumber = len(self._filter_list)
        self.resetSelection()
        self.refresh()


    def InitFilters(self):
        self._filter_list=[]
        query  ="SELECT id FROM sections "
        rows = self.db.execute_query(query) 
        if rows is None:
            rows = [] 
        for row in rows:
            self._filter_list.append(row[0])
        self.filterListChanged.emit()


###################################
#    Statistics
###############################
    @Slot()
    def totalCandidatesCount(self):
        query = f" SELECT count(*) FROM  candidates " 
        rows =self.db.execute_query(query)
        if(len(rows)==0):
            self._stat["candidatesCount"] =0
            return    

        self._stat["candidatesCount"] = rows[0][0] 
        self.StatChanged.emit()
        # return rows[0][0]    
        
    @Slot()
    def getGroundedCount(self):
        query = f" SELECT count(*) FROM  candidates  WHERE grounded =1   " 
        rows =self.db.execute_query(query)
        if(len(rows)==0):
            self._stat["groundedCount"] =0    
            return    
        self._stat["groundedCount"] = rows[0][0] 
        self.StatChanged.emit()
    
#############################################
    def load_candidates(self):
        # query = "SELECT c.id,c.name, g.name AS grade_name, s.section_number FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id;" 
        query = """SELECT c.selected , c.id,c.name, g.name AS grade_name, s.section_number, c.grounded, (
                SELECT COUNT(*)
                FROM penalties p
                WHERE p.candidate_id = c.id) AS penalty_count
                    FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id
                    ORDER BY grade_name DESC, s.section_number ASC
                    ;"""
        rows = self.db.execute_query(query) 
        if rows is None:
            rows = [] 
        # rows.insert()
        self._candidates = rows
        self.candidatesChanged.emit()  

    def load_candidate(self,id):
        # query = "SELECT c.id,c.name, g.name AS grade_name, s.section_number FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id;" 
        query = """SELECT c.selected , c.id,c.name, g.name AS grade_name, s.section_number, c.grounded, (
                SELECT COUNT(*)
                FROM penalties p
                WHERE p.candidate_id = c.id) AS penalty_count
                    FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id
                    WHERE c.id = ?
                    ORDER BY grade_name DESC, s.section_number ASC
                    ;"""
        rows = self.db.execute_query(query,[id]) 
        if rows is None:
            rows = [] 
        # rows.insert()
        # self._candidates = rows
        # self.candidatesChanged.emit()  
        return rows


    def getCandidate(self,id):
        query = f" SELECT * FROM  candidates  WHERE id = ?" 
        rows =self.db.execute_query(query,[int(id)])
        print(rows[0])
        return rows[0]

    @Slot(int)
    def filterInCandidates(self,item):
        self._filter_list.append(item)
        self.filterListChanged.emit()
        print("self._filter_list")
        print(self._filter_list)
        print(self.searchValue==None)
        if(self.searchValue!= None):
            self.search(self.searchValue)
            return
        

    @Slot(int)
    def filterOutCandidates(self,item):
        self._filter_list.remove(item)
        self.filterListChanged.emit()
        if(self.searchValue!= None):
            self.search(self.searchValue)
            return
        # placeholder = ','.join(["?"]*len(self._filter_list))
        # query = f"""SELECT c.id,c.name, g.name AS grade_name, s.section_number, c.grounded, c.penalty_count
        #         FROM candidates c JOIN sections s 
        #         ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id WHERE c.section_id IN({placeholder}) ;"""
        # rows = self.db.execute_query(query,self._filter_list) 
        # if rows is None:
        #     rows = [] 
        # self._candidates = rows
        # self.candidatesChanged.emit()  
        # self.candidatesData.update_data(self._candidates)
        

    @Slot(int)
    def filterStandAlone(self,item):
        self._filter_list= [item]
        self.filterListChanged.emit()
        if(self.searchValue!= None):
            self.search(self.searchValue)
            return

    @Slot()
    def refresh(self):
        placeholder = ','.join(["?"]*len(self._filter_list))
        query = f"""SELECT c.selected, c.id,c.name, g.name AS grade_name, s.section_number, c.grounded, (
                SELECT COUNT(*)
                FROM penalties p
                WHERE p.candidate_id = c.id) AS penalty_count
                FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g
                ON s.grades_id = g.id WHERE c.section_id IN({placeholder}) 
                    ORDER BY grade_name DESC, s.section_number  ASC
                ;"""
        rows = self.db.execute_query(query,self._filter_list) 
        self._candidates = rows
        self.candidatesChanged.emit()  
        self.candidatesData.update_data(self._candidates)
        self._exceptionalCandidates =self.getSelectedCandidates()
        self.exceptionalCandidatesChanged.emit()
        self.totalCandidatesCount()
        self.getGroundedCount()

    @Slot()
    def hidrate(self):
        self.load_candidates()
        self.candidatesData.update_data(self._candidates)
        self.InitFilters()
        self.resetSelection()
        self.refresh()

    @Slot()
    def clear(self):
        self.searchValue = ""
        self._candidates = []
        self.candidatesData.update_data([])
        self._filter_list=[]
        self._exceptionalCandidates = []
        self._groundedCandidates=[]
        self._toggleList = False

        self._stat = {
            "candidatesCount":0,
            "groundedCount":0,
        }
        self.filterListChanged.emit()
        self.candidatesTableChanged.emit()
        self.candidatesChanged.emit()  
        self.exceptionalCandidatesChanged.emit()  
        self.StatChanged.emit()
        self.groundedCandidatesChanged.emit()
        

    @Slot()   
    def reset(self):
        self.InitFilters()
        self.load_candidates()
        self.candidatesData.update_data(self._candidates)

###############################################################
# Search
###############################################################
    @Slot("QVariant")
    def search(self,value):
        query=""
        self.searchValue = value
        rows =[]
        placeholder = ','.join(["?"]*len(self._filter_list))
        payload = self._filter_list
        if isinstance(value,float):
            query = f"""SELECT c.selected, c.id,c.name, g.name AS grade_name, s.section_number, c.grounded,(
                SELECT COUNT(*)
                FROM penalties p
                WHERE p.candidate_id = c.id) AS penalty_count
            FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g 
            ON s.grades_id = g.id WHERE c.section_id IN({placeholder}) and  c.id = ? 
            ORDER BY grade_name DESC, s.section_number ASC


            ;"""
            payload.append(int(value))
            rows = self.db.execute_query(query,payload) 
            print("value")
            print(value)
            print(rows)
            query = f" SELECT * FROM  candidates  WHERE id = ?" 
            self._candidates = rows
            self.candidatesChanged.emit()
        elif isinstance(value,str): 
            query = f"""SELECT c.selected, c.id,c.name, g.name AS grade_name, s.section_number, c.grounded, (
                SELECT COUNT(*)
                FROM penalties p
                WHERE p.candidate_id = c.id) AS penalty_count
            FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id 
            WHERE c.section_id IN({placeholder}) and c.name LIKE ?
            ORDER BY grade_name DESC, s.section_number ASC
            ;""" 

            payload.append(f"%{value}%")
            rows = self.db.execute_query(query,payload)
            
            print(rows)
            if not(len(value) > 0  and len(self._filter_list) >0):
                self._candidates = rows
                self.candidatesChanged.emit()
            # if(len(value) <= 0 or len(self._filter_list) >0 ): 
            #     self._candidates = rows
            #     self.candidatesChanged.emit()

        self.candidatesData.update_data(rows)
        self.totalCandidatesCount()
        self.getGroundedCount()



##############################################
#     Grounding
##############################################
    @Slot()
    def getGroundedList(self):
        list =[]
        for item in self._candidates:
            if item[5] == 1:
                list.append(item)
        return list
    
    def getLastRecord(self):
        query  ="SELECT id FROM records"
        rows = self.db.execute_query(query) 
        return rows[-1][0] 

#   - pinulties(id, candidates_id, pinulty , cause , date, applied) ?
    @Slot(bool)
    def applyGrounding(self,includeGrounged):
        if includeGrounged :
            return
        record_id= self.getLastRecord()
        today = datetime.today()
        print("grounded list ===")
        grounded =self.getGroundedList()
        payload = []
        for id  in grounded :
            payload.append([id[1],record_id,""])
        print(payload)
        self.db.insert(PENALTIES,payload)
        # return rows[0][0]     


    @Slot()
    def resetGrounded(self):
        query = f" UPDATE  candidates  SET grounded = ? " 
        print(self.db.execute_query(query,[0,]))
        self._exceptionalCandidates = []
        self.exceptionalCandidatesChanged.emit()
        if(self.searchValue ==  None):
            self.refresh()
        else:
            self.search(self.searchValue)

    def getGroundedValue(self,id):
        query = f" SELECT grounded FROM  candidates  WHERE id = ?" 
        rows =self.db.execute_query(query,[int(id)])
        print(rows[0])
        return rows[0][0]

    @Slot(int,int)
    def grounding(self,id,status):
        print(id,status)
        if(status == 1):
            self._groundedCandidates.append(id)
        else:
            self._groundedCandidates.remove(id)

        self.groundedCandidatesChanged.emit()

        new_graounded_value = 1 - self.getGroundedValue(id)
        self.filterListChanged.emit()
        query = f" UPDATE  candidates  SET grounded = ? WHERE id = ?" 
        print(self.db.execute_query(query,[new_graounded_value,id]))
        if(self.searchValue ==  None):
            self.refresh()
        else:
            self.search(self.searchValue)




##############################################
# expetional leave condidate selection
##############################################

    
    def getSelectedValue(self,id):
        query = f" SELECT selected FROM  candidates  WHERE id = ?" 
        rows =self.db.execute_query(query,[int(id)])
        print(rows[0])
        return rows[0][0]
    


    def getSelectedCandidates(self):
        # query = "SELECT c.id,c.name, g.name AS grade_name, s.section_number FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id;" 
        query = """SELECT c.selected , c.id,c.name, g.name AS grade_name, s.section_number, c.grounded, (
                SELECT COUNT(*)
                FROM penalties p
                WHERE p.candidate_id = c.id) AS penalty_count
                    FROM candidates c JOIN sections s ON c.section_id = s.id JOIN grades g ON s.grades_id = g.id
                    WHERE c.selected = ?
                    ;"""
        rows = self.db.execute_query(query,[1]) 
        print("rows")
        print(rows)
        self._exceptionalCandidates=rows
        self.exceptionalCandidatesChanged.emit()
        if rows is None:
            rows = [] 
        return rows
    
    @Slot(int,int)
    def select(self,id,index):
        slectedValue = 1 - self.getSelectedValue(id)
        query = f" UPDATE  candidates  SET selected = ? WHERE id = ?" 
        self.db.execute_query(query,[slectedValue,id])
        self._exceptionalCandidates=self.getSelectedCandidates()
        self.exceptionalCandidatesChanged.emit()
        print(self._exceptionalCandidates)

        if(self.searchValue ==  None):
            self.toggleExList()
        else:
            if self._toggleList and len(self._exceptionalCandidates) > 0:
                self.candidatesData.update_data(self._exceptionalCandidates)
            else:
                self.search(self.searchValue)

            if len(self._exceptionalCandidates) == 0 :
                self._toggleList = False
                self.toggleListChanged.emit()



    @Slot()
    def resetSelection(self):
        query = f" UPDATE  candidates  SET selected = ? " 
        print(self.db.execute_query(query,[0,]))
        self._exceptionalCandidates = []
        self.exceptionalCandidatesChanged.emit()
        if(self.searchValue ==  None):
            self.refresh()
        else:
            self.search(self.searchValue)
    


    @Slot()
    def toggleExList(self):
        self.getSelectedCandidates()
        if self._toggleList:
            self.candidatesData.update_data(self._exceptionalCandidates)
        else:
            self.candidatesData.update_data(self._candidates)
    
    
####################################################################################






    ################################
    # properties
    ########################################


    @Property('QVariantMap', notify=StatChanged) 
    def stat(self):
        return self._stat

    

    @Property(list, notify=groundedCandidatesChanged) 
    def groundedCandidates(self):
        return self._groundedCandidates
    
    @groundedCandidates.setter
    def groundedCandidates(self, value):
        if self._groundedCandidates != value:
            self._groundedCandidates = value 
            self.groundedCandidatesChanged.emit()


    @Property(int, notify=toggleListChanged) 
    def toggleList(self):
        return self._toggleList
    
    @toggleList.setter
    def toggleList(self, value):
        if self._toggleList != value:
            self._toggleList = value 
            self.toggleListChanged.emit()

    @Property(list, notify=filterListChanged) 
    def filterList(self):
        return self._filter_list
    
    @Property(list, notify=candidatesChanged) 
    def candidates(self):
        return self._candidates
    

    @Property(list, notify=exceptionalCandidatesChanged) 
    def exceptionalCandidates(self):
        return self._exceptionalCandidates
    

    @candidates.setter
    def candidates(self, value):
        if self._candidates != value:
            self._candidates = value
            self.candidatesChanged.emit()



    @Property(object, notify=candidatesTableChanged)  # pyqtProperty -> Property
    def candidatesData(self):
        return self._candidatesData
    
    # Optional: Add a setter if you need to modify candidates from QML
    @candidatesData.setter
    def candidatesData(self, value):
        if self._candidatesData != value:
            self._candidatesData = value 
            self.candidatesTableChanged.emit()