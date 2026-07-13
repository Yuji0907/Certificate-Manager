import sqlite3
import os
import numpy as np
CURRENT_DIR= os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)
class Database:
    def __init__(self, db_path=f"{CURRENT_DIR}/data.db"):
        self.db_path = db_path
        self.connect()
        self.data_length=0

    def getFields(self,Schema,smart=False,skip_id=True):
        table_name= Schema["table_name"]
        values="("
        if(smart):
            new_dict = dict(list(Schema.items())[1:self.data_length+1])
        else:
            new_dict = dict(list(Schema.items())[1:])

        feilds = "("
        for key in new_dict.keys():
            if ((key!="id") or not skip_id )and ("FOREIGN KEY" not in key):
                feilds+=key+","
                values+="?, "
        feilds=feilds[:-1]
        values=values[:-2]
        feilds +=")"
        values +=")"
        print(table_name,feilds,values)
        return table_name, feilds ,values
    

    def createSchema(self,Schema):
        cursor=self.cursor
        cmnd = f"CREATE TABLE IF NOT EXISTS {Schema["table_name"]} ("
        new_dict = dict(list(Schema.items())[1:])
        print(new_dict)
        for key in new_dict.keys():
            cmnd+=key+" "+Schema[key]+","
        cmnd=cmnd[:-1]
        cmnd+=");"
        print(cmnd)
        cursor.execute(cmnd)
        self.conn.commit()


    def clearDatabase(self):
        self.cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
        tables  = self.cursor.fetchall() 
        for table in tables:
            if(table[0] == "sqlite_sequence"):
                continue
            cmnd = f" DROP TABLE IF EXISTS {table[0]}"
            self.cursor.execute(cmnd)
            self.conn.commit()
            # self.conn.close()


    def insert(self,schema,rows,skip_id=True,smart=False):
        if(smart):
            self.data_length  = len(rows[0])
        table_name, feilds, values = self.getFields(schema ,smart,skip_id)
        query = f"INSERT INTO {table_name} {feilds} VALUES {values}"
        res= None
        for row in rows:
            # row = list(row)
            if type(row)!=list and type(row)!=np.ndarray:

                res =self.execute_query(query,[row])
            else:
                row = list(row)

                res =self.execute_query(query,row)
            self.conn.commit()    
            print(res)


    def connect(self):
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.cursor = self.conn.cursor()
            print("Database connection successful.")
        except sqlite3.Error as e:
            print(f"Database connection failed: {e}")

    def disconnect(self):
        if hasattr(self, 'conn'):
            self.conn.close()
            print("Database connection closed.")

    def get_data(self,schema,feild,value):
        print(schema["table_name"])
        query = f"SELECT * FROM {schema["table_name"]} where {feild} = '{value}'"
        print(query)
        data = self.execute_query(query)
        return data


    def execute_query(self, query, params=None):
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            self.conn.commit()
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Query execution failed: {e}")
            return []