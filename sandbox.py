from db.db import Database
import os 

CURRENT_DIR= os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)

db = Database(f"{CURRENT_DIR}/db/data.db")
db.connect()

query = "SELECT DISTINCT  الرتبة,الفصيلة FROM data_table"
rows = db.execute_query(query)
print(len(rows))