import cv2
from yolo_model import detect
from counter import Counter
import database
import time
import os

con = database.connect()
cur = con.cursor()

video_path = os.path.join("data", "4K Road traffic video for object detection and tracking - free download now! - Karol Majek (720p, h264, youtube).mp4")

cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)
title = "Road Traffic Video"
cur.execute("INSERT INTO videos(title, path, fps, date_added) VALUES (?,?,?,?)",
            (title, video_path, fps, time.ctime()))
con.commit()

video_id = cur.lastrowid
cur.execute("INSERT INTO runs(video_id, date, model, confidence) VALUES (?,?,?,?)",
            (video_id, time.ctime(), "yolov8n", 0.5))
con.commit()

run_id = cur.lastrowid

counter = Counter(300)
tracks_prev = {}

while True:
    ret, frame = cap.read()
    if not ret:
        break

    detections = detect(frame)

    for r in detections:
        for box in r.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            cls = r.names[int(box.cls)]
            track_id = int(box.id) if box.id is not None else -1

            y_mid = int((y1 + y2) / 2)
            prev = tracks_prev.get(track_id, y_mid)
            counter.update(track_id, cls, y_mid, prev)
            tracks_prev[track_id] = y_mid

            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (255, 0, 0), 2)
            cv2.putText(frame, f"{cls} {track_id}", (int(x1), int(y1)-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

            cur.execute(
                "INSERT INTO detection_events(run_id, frame, class_name, x1, y1, x2, y2, track_id) VALUES (?,?,?,?,?,?,?,?)",
                (run_id,
                 int(cap.get(cv2.CAP_PROP_POS_FRAMES)),
                 cls,
                 float(x1), float(y1), float(x2), float(y2),
                 track_id)
            )

    counter.draw(frame)
    cv2.imshow("Projet1 YOLO", frame)

    if cv2.waitKey(1) == 27:
        break

con.commit()
cap.release()
cv2.destroyAllWindows()

cur.execute(
    "INSERT INTO count_summaries(run_id, person, bicycle, car, truck) VALUES (?,?,?,?,?)",
    (
        run_id,
        counter.counts["person"],
        counter.counts["bicycle"],
        counter.counts["car"],
        counter.counts["truck"]
    ))
con.commit()
con.close()
