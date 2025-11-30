import cv2

class Tracker:
    def __init__(self):
        self.tracker = cv2.TrackerCSRT_create()

    def update(self, frame):
        ok, box = self.tracker.update(frame)
        return ok, box
