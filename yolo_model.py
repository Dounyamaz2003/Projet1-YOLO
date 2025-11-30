from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect(frame):
    return model(frame, stream=True)



#https://github.com/Dounyamaz2003/Projet1-YOLO.git#