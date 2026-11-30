from flask import Flask, render_template 
import sqlite3

app = Flask(__name__)

def GetDB():
    db = sqlite3.connect("app.db")
    db.row_factory = sqlite3.Row
    return db

@app.route("/")
def hello_world():
    db = GetDB()
    subjects = db.execute('SELECT * FROM subjects').fetchall()
    db.close()

    return render_template('index.html', subjects=subjects)
