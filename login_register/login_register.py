import sqlite3 as sql
import os
script_dir = os.path.dirname(os.path.abspath(__file__))

db_name = "registration_health_project.db"
db_path = os.path.join(script_dir, db_name)

conn = sql.connect(db_path,check_same_thread=False)
cur = conn.cursor()

def reg(data):
    try:
        cur.execute("INSERT INTO user (name,email,pass) VALUES(?,?,?)",data)
        conn.commit()
        return True
    except Exception as e:
        print(e)
        return False

def log(data):
    try:
        cur.execute("SELECT * FROM user WHERE email=? AND pass=?",data)
        if cur.fetchone():
            return True
        else:
            return False
    except Exception as e:
        print(e)
        return False

