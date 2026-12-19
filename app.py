
import streamlit as st
import cv2
import tempfile
import os
from tracker import ObjectTracker

st.set_page_config(
    page_title="AI Object Detection & Tracking",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Object Detection & Tracking")
st.write("Real-time object detection and tracking using YOLO and OpenCV.")

st.sidebar.header("Settings")

confidence = st.sidebar.slider(
    "Detection Confidence",
    min_value=0.1,
    max_value=1.0,
    value=0.4,
    step=0.05
)

st.sidebar.info("Upload a video to detect and track objects.")

uploaded_file = st.file_uploader(
    "Upload Video",
    type=["mp4", "avi", "mov"]
)

if uploaded_file is not None:

    st.success("Video uploaded successfully!")

    if st.button("Start Detection"):

        tracker = ObjectTracker()

        temp_input = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp4"
        )

        temp_output = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".mp4"
        )

        input_path = temp_input.name
        output_path = temp_output.name

        temp_input.write(uploaded_file.read())
        temp_input.close()
        temp_output.close()

        cap = cv2.VideoCapture(input_path)

        fps = cap.get(cv2.CAP_PROP_FPS)
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        if fps <= 0:
            fps = 25

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        out = cv2.VideoWriter(
            output_path,
            fourcc,
            fps,
            (width, height)
        )

        progress = st.progress(0)
        status = st.empty()

        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        processed = 0

        try:
            while cap.isOpened():

                ret, frame = cap.read()

                if not ret:
                    break

                results = tracker.model.track(
                    frame,
                    persist=True,
                    tracker="bytetrack.yaml",
                    conf=confidence,
                    verbose=False
                )

                annotated_frame = results[0].plot()

                out.write(annotated_frame)

                processed += 1

                if total_frames > 0:
                    progress.progress(
                        min(processed / total_frames, 1.0)
                    )

                status.write(
                    f"Processing frame: {processed}"
                )

        finally:
            cap.release()
            out.release()

        status.success("Detection and tracking completed!")

        st.subheader("Processed Video")

        st.video(output_path)

        with open(output_path, "rb") as video:
            st.download_button(
                "Download Processed Video",
                data=video.read(),
                file_name="detected_video.mp4",
                mime="video/mp4"
            )

        try:
            os.remove(input_path)
            os.remove(output_path)
        except PermissionError:
            pass
