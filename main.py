import sys
import os
from db.data_base import Database 
from backend.modules.Data import Data 
from PySide6.QtGui import QGuiApplication
from PySide6.QtCore import QUrl, QObject, Signal
from PySide6.QtQml import QQmlApplicationEngine
from backend.modules.Candidates import CandidateBackend
from backend.modules.Filters import Filters
from backend.modules.Statistics import Statistics 
from backend.modules.Print import Print
from backend.modules.Records import RecordBackend
if __name__ == "__main__":

    app = QGuiApplication(sys.argv)
    engine = QQmlApplicationEngine()


    print_backend = Print()
    db = Database()
    candidateBackend = CandidateBackend(db)
    dateTimeStart  = print_backend.dateTimeStart
    dateTimeEnd  = print_backend.dateTimeEnd

    print("dateTime value ")
    print(dateTimeStart.value)
    # candidatesData = candidateBackend.candidatesData
    filters = Filters(db)
    statistics = Statistics()
    recordes = RecordBackend(db)
    dataBackend = Data(db)

    engine.rootContext().setContextProperty("dataBackend", dataBackend)   
    engine.rootContext().setContextProperty("printBackend", print_backend)   
    engine.rootContext().setContextProperty("dateTimeStart", dateTimeStart)   
    engine.rootContext().setContextProperty("dateTimeEnd", dateTimeEnd)   
    engine.rootContext().setContextProperty("candidatesBackend", candidateBackend)   
    engine.rootContext().setContextProperty("candidatesData", candidateBackend.candidatesData)   
    engine.rootContext().setContextProperty("filtersData", filters)   
    engine.rootContext().setContextProperty("statistics", statistics.statisticsData)   
    engine.rootContext().setContextProperty("records", recordes)   

    qml_file = os.path.join(os.path.dirname(__file__), "qml", "main.qml") 
    # qml_file = "snadBox.qml" 
    engine.load(QUrl.fromLocalFile(qml_file))
    
    if not engine.rootObjects():
        sys.exit(-1)
    
    sys.exit(app.exec())


# import os
# import PySide6

# # Check if the calendar QML module exists
# pyside_path = os.path.dirname(PySide6.__file__)
# qml_path = os.path.join(pyside_path, "Qt", "qml")
# calendar_path = os.path.join(qml_path, "Qt", "labs", "calendar")

# print(f"PySide6 path: {pyside_path}")
# print(f"QML path: {qml_path}")
# print(f"Calendar module exists: {os.path.exists(calendar_path)}")

# if os.path.exists(calendar_path):
#     print("Contents:", os.listdir(calendar_path))