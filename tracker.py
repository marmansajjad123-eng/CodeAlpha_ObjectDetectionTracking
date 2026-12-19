
from ultralytics import YOLO

class ObjectTracker:
    def __init__(self):
        # Load pretrained YOLO model
        self.model = YOLO("yolo11n.pt")

    def track_objects(self, frame):
        # Detect and track objects
        results = self.model.track(
            source=frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=0.4,
            verbose=False
        )

        # Draw bounding boxes and tracking IDs
        annotated_frame = results[0].plot()

        return annotated_frame
