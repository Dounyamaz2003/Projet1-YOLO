import sqlite3

def connect():
    con = sqlite3.connect("projet.sqlite3")
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, email TEXT, role TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS videos(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, path TEXT, fps REAL, date_added TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS runs(id INTEGER PRIMARY KEY AUTOINCREMENT, video_id INTEGER, date TEXT, model TEXT, confidence REAL)")
    cur.execute("CREATE TABLE IF NOT EXISTS detection_events(id INTEGER PRIMARY KEY AUTOINCREMENT, run_id INTEGER, frame INTEGER, class_name TEXT, x1 REAL, y1 REAL, x2 REAL, y2 REAL, track_id INTEGER)")
    cur.execute("CREATE TABLE IF NOT EXISTS count_summaries(id INTEGER PRIMARY KEY AUTOINCREMENT, run_id INTEGER, person INTEGER, bicycle INTEGER, car INTEGER, truck INTEGER)")
    con.commit()
    return con
