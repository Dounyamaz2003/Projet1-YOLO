import cv2

class Counter:
    def __init__(self, line_y):
        self.line_y = line_y
        self.counts = {"person": 0, "bicycle": 0, "car": 0, "truck": 0}
        self.passed = set()

    def update(self, track_id, cls, y, prev_y):
        if prev_y < self.line_y and y >= self.line_y:
            if track_id not in self.passed:
                self.passed.add(track_id)
                if cls in self.counts:
                    self.counts[cls] += 1

    def draw(self, frame):
        cv2.line(frame, (0, self.line_y), (frame.shape[1], self.line_y), (0, 0, 255), 2)
        y = 30
        for k, v in self.counts.items():
            cv2.putText(frame, f"{k}: {v}", (10, y), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
            y += 30
