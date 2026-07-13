from db.data_base import Database
import os 

CURRENT_DIR= os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)

class Controller:
    def __init__(self):
        self.db = Database(f"{CURRENT_DIR}/db/data.db")
        self.db.connect()

    def getStudents(self):
        query = "SELECT * FROM candidates"
        rows = self.db.execute_query(query) 
        return rows
    
    def getstudents_count(self):
        query = "SELECT * FROM candidates"
        count = self.db.execute_query(query) 
        return len(count)
    
    def getSectionsNumber(self):
        query = "SELECT DISTINCT  الرتبة,الفصيلة FROM candidates"
        count = self.db.execute_query(query) 
        return len(count)
    
    def getDashboardData(self):
        students_count = self.getstudents_count()
        sections_number = self.getSectionsNumber()

        return {
            "students_count": students_count,
            "sections_number": sections_number
        }


# con = Controller()
# con.getStudents()