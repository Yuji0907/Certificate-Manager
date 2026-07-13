
import os
import pandas as pd
from enum import Enum

from .data_base import Database
from .Schemas import (
    CANDIDATES,
    GRADES,
    SECTIONS,
    PENALTIES,
    RECORDES,
)


CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(CURRENT_DIR)
DATA_LOCATION = os.path.join(CURRENT_DIR, "data")


class Options(Enum):
    REPLACE = "replace"
    APPEND = "append"
    CLEAR = "clear"


class DataImporter:
    def __init__(self,db):
        self.db = db

    def match_columns(self, df, selected_columns=None, new_columns=None):
        selected_columns = selected_columns or []
        new_columns = new_columns or []

        if selected_columns:
            df = df[selected_columns]
            data_length = len(selected_columns)
        else:
            data_length = len(df.columns)

        df.columns = new_columns[:data_length]

        additional_columns = new_columns[data_length:]

        for column in additional_columns:
            df[column] = None

        return df

    def convert_data_type(self, df, column, target_type):
        df[column] = df[column].apply(target_type)

    def extract_relations(
        self,
        df,
        relations=None,
        tables=None,
        dominant=0,
    ):
        relations = relations or []
        tables = tables or []

        if not relations:
            return

        if len(relations) != len(tables):
            return

        non_dominant = 1 - dominant

        data = df.drop_duplicates(subset=relations)
        data = data[relations]

        unique_data = data[relations[non_dominant]].drop_duplicates()

        self.db.insert(
            tables[non_dominant],
            unique_data.to_numpy(),
        )

        dominant_rows = []

        for row in data.to_numpy():
            result = self.db.get_data(
                tables[non_dominant],
                "name",
                row[non_dominant],
            )

            foreign_id = result[0][0]

            dominant_rows.append(
                [foreign_id, row[dominant]]
            )

        self.db.insert(
            tables[dominant],
            dominant_rows,
        )

    def get_section_id(self, row):
        row = list(row)
        section = row[3]
        if(type(row[3]) == str ):
            section = f"'{row[3]}'"
        query = f"""
        SELECT sections.id
        FROM sections
        INNER JOIN grades
            ON sections.grades_id = grades.id
        WHERE grades.name = '{row[2]}'
        AND sections.section_number = {section}
        """

        print(query)
        result = self.db.execute_query(query)
        print(result)
        return result[0][0]

    def populate_candidates(self, df):
        df = self.match_columns(
            df,
            new_columns=[
                "id",
                "grade",
                "section",
                "name",
                "section_id",
            ],
        )

        for index, row in enumerate(df.itertuples()):
            section_id = self.get_section_id(row)

            df.iloc[
                index,
                df.columns.get_loc("section_id"),
            ] = section_id

        candidates_data = df[
            ["id", "name", "section_id"]
        ]

        candidates_data = candidates_data.dropna()

        self.convert_data_type(
            candidates_data,
            "id",
            int,
        )

        self.db.insert(
            CANDIDATES,
            candidates_data.to_numpy(),
            skip_id=False,
            smart=True,
        )

    def convert_to_sql(self, data_path):
        df = pd.read_excel(data_path)

        df = df.dropna()

        print(df)

        df = self.match_columns(
            df,
            new_columns=[
                "id",
                "grade",
                "section",
                "name",
            ],
        )

        print("========= Stage one ==========")
        print(df)

        self.extract_relations(
            df,
            relations=["grade", "section"],
            tables=[GRADES, SECTIONS],
            dominant=1,
        )

        print("========= Stage two ==========")

        self.populate_candidates(df)

    def create_schemas(self):
        self.db.createSchema(Schema=GRADES)
        self.db.createSchema(Schema=SECTIONS)
        self.db.createSchema(Schema=PENALTIES)
        self.db.createSchema(Schema=CANDIDATES)
        self.db.createSchema(Schema=RECORDES)

    def clearLists(self):
        self.db.clearDatabase()
        # self.db.disconnect()

    def import_data(self, links, option=Options.APPEND):
        if option == Options.CLEAR:
            self.db.clearDatabase()
            return

        if option == Options.REPLACE:
            self.db.clearDatabase()

        # self.db = Database()
        self.create_schemas()

        for link in links:
            self.convert_to_sql(link)



# importer = DataImporter(Database())
# importer.clearLists()













# import os
# import pandas as pd
# import sqlite3
# from enum import Enum
# from data_base import Database
# from Schemas import CANDIDATES, GRADES, SECTIONS,PENALTIES,RECORDES
# CURRENT_DIR= os.path.dirname(os.path.abspath(__file__))

# PARENT_DIR = os.path.dirname(CURRENT_DIR)
# DATA_LOCATION= os.path.join(CURRENT_DIR,"data")



# class Options(Enum):
#     REPLACE = 'replace'
#     APPEND = 'append'
#     CLEAR = 'clear'

# # def insert_excel_to_sql(
# #         option: Options=Options.APPEND,
# #       ):
    
# #     data = df[selected_columns]
# #     data.columns = sql_columns
# #     for new_column in additional_columns :
# #         data[new_column]= None
# #     print(data.columns)

# def Match_columns(  df, selected_columns=[],new_columns=[]):
#     data_length =len(selected_columns)
#     if(data_length>0):
#         df =  df[selected_columns] 
#     else:
#         data_length = len(df.columns)
#     print(data_length)
#     df.columns = new_columns[:data_length]
#     additional_columns =  new_columns[data_length:]
#     for new_column in additional_columns :
#         df[new_column]= None
#     return df

# db = Database()


# def extract_relations(df,relations=[],tables=[],dominant=0):
#     nonDominant=1-dominant
#     if(len(relations)==0):
#         return
#     if(len(relations)!=len(tables)):
#         return
    
#     data  = df.drop_duplicates(subset=relations)
#     data = data[relations]

#     #insert the uniques
#     data_unique = data[relations[nonDominant]].drop_duplicates()
#     db.insert(tables[nonDominant],data_unique.to_numpy())

#     #insert dominant
#     dominant_rows= []
#     for row in data.to_numpy():
#         data = db.get_data(tables[nonDominant],"name",row[nonDominant])
#         id = data[0][0]
        
#         dominant_rows.append([id,row[dominant]])
#     db.insert(tables[dominant],dominant_rows)

# def populate_candidates(df):
#     # =========================
#     # extract candidates informations
#     df = Match_columns(df,new_columns=["id","grade","section","name","section_id"])

#     # print(df)
#     for i,row  in enumerate(df.itertuples()):
#         sectionID = section_ids(row)  
#         df.iloc[i,df.columns.get_loc("section_id")]= sectionID

    
#     candidates_data = df[["id","name","section_id"]]
#     candidates_data= candidates_data.dropna()
#     convert_dataType(candidates_data,"id",int)
#     db.insert(CANDIDATES,candidates_data.to_numpy(),skip_id=False,smart=True)

# def section_ids(row):
#         row = list(row)
#         query = f"SELECT sections.id FROM sections INNER JOIN grades ON sections.grades_id = grades.id   WHERE grades.name = '{row[2]}' AND sections.section_number = {row[3]} "
#         res = db.execute_query(query)
#         return res[0][0]
    
# # def populate_feild(df,function):
    

# def convert_dataType(df,column,to_type):
#     df[column]=df[column].apply(lambda x: to_type(x))

# def convert_to_sql(data_path):
#     df = pd.read_excel(data_path)
#     # insert_excel_to_sql(df=df,sql_columns=[])
#     df = df.dropna()
#     print(df)
#     df = Match_columns(df,new_columns=["id","grade","section","name"])
#     print("========= Stage one ==========")
#     print("data after dropna")
#     print(df)
#     print("extract relations")
#     extract_relations(df,["grade","section"],[GRADES,SECTIONS],1)
#     print("========= Stage two ==========")

#     #=================
#     populate_candidates(df)


# def import_data(links,Option:Options):


#     if Option == Options.CLEAR:
#         db.clearDatabase()
#         return

#     if Option == Options.REPLACE:
#         db.clearDatabase()
#     db.createSchema(Schema=GRADES)
#     db.createSchema(Schema=SECTIONS)
#     db.createSchema(Schema=PENALTIES)   
#     db.createSchema(Schema=CANDIDATES)   
#     db.createSchema(Schema=RECORDES)   
#     for link in links:
#         convert_to_sql(link)


# # import_data(Options.APPEND,CURRENT_DIR + '\\data2.xlsx')
# # links=[os.path.join(DATA_LOCATION,"data2.xlsx")]
# # links=["file:///D:/Coding/pyQT6-QML/certificate-printer/db/data/data2.xlsx"]
# # links=[os.path.join(DATA_LOCATION,"data1.xlsx"),os.path.join(DATA_LOCATION,"data2.xlsx")]
# # import_data(links,Options.REPLACE) 
# # db.clearDatabase()
