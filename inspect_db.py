import sqlite3

con = sqlite3.connect("projet.sqlite3")
cur = con.cursor()

print("USERS :")
for row in cur.execute("SELECT * FROM users"):
    print(row)

print("\nVIDEOS :")
for row in cur.execute("SELECT * FROM videos"):
    print(row)

print("\nRUNS :")
for row in cur.execute("SELECT * FROM runs"):
    print(row)

print("\nDETECTIONS (20 premières) :")
for row in cur.execute("SELECT id, run_id, frame, class_name, track_id FROM detection_events LIMIT 20"):
    print(row)

print("\nCOUNT SUMMARIES :")
for row in cur.execute("SELECT * FROM count_summaries"):
    print(row)

con.close()
