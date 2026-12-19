
import cv2
from ultralytics import YOLO

# Load pre-trained YOLO model
model = YOLO("yolo11n.pt")


def process_video(input_path, output_path):

    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        raise ValueError("Unable to open video file.")

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    output = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (width, height)
    )

    total_frames = 0
    tracked_ids = set()

    while True:
        success, frame = cap.read()

        if not success:
            break

        # Detect and track objects
        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            verbose=False
        )

        result = results[0]

        if result.boxes is not None:
            if result.boxes.id is not None:
                ids = result.boxes.id.int().cpu().tolist()
                tracked_ids.update(ids)

        # Draw detection boxes and tracking IDs
        annotated_frame = result.plot()

        output.write(annotated_frame)
        total_frames += 1

    cap.release()
    output.release()

    return total_frames, len(tracked_ids)
