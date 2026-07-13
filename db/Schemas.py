#   - candidates(id, name, section_id, pinulties_number, grounded)
CANDIDATES={
    "table_name":"candidates",
    "id":"INTEGER PRIMARY KEY ",
    "name":"TEXT NOT NULL",
    "section_id":"INTEGER",
    # "penalty_count":"INTEGER DEFAULT 0",
    "grounded":"BOOL DEFAULT FALSE",
    "selected":"BOOL DEFAULT FALSE ",
    "FOREIGN KEY":"(section_id) REFERENCES sections(id)",
}

#   - pinulties(id, candidates_id, pinulty , cause , date, applied) ?
PENALTIES={
    "table_name":"penalties",
    "id":"INTEGER PRIMARY KEY AUTOINCREMENT",
    "candidate_id": "INTEGER ",
    "record_id":"INTEGER",
    "cause":"TEXT",
    "FOREIGN KEY":"(candidate_id) REFERENCES candidates(id)",
    "FOREIGN KEY":"(record_id) REFERENCES recordes(id)",
}
    

#   - grades( id , grades_name)
GRADES={
    "table_name":"grades",
    "id":"INTEGER PRIMARY KEY AUTOINCREMENT",
    "name": "TEXT"
}

#   - sections( id, grades_id, section_number)
SECTIONS={
    "table_name":"sections",
    "id":"INTEGER PRIMARY KEY AUTOINCREMENT",
    "grades_id": "INTEGER",
    "section_number":"TEXT",
    "FOREIGN KEY":"(grades_id) REFERENCES grades(id)",
}
#   - records( id, date, time, total_number, last_code)
RECORDES={
    "table_name":"records",
    "id":"INTEGER PRIMARY KEY AUTOINCREMENT",
    "start_date": "DATE",
    "start_time":"TIME",
    "last_code":"INTEGER"

}