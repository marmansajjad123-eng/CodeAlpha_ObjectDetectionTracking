# AI Object Detection and Tracking
## Live Demo

Try the deployed application here:

[AI Object Detection and Tracking – Live App](https://codealphaobjectdetectiontracking-3qburqtcqxhnubghrskjsg.streamlit.app/)

## GitHub Repository

[View Source Code on GitHub](https://github.com/marmansajjad123-eng/CodeAlpha_ObjectDetectionTracking)

## Project Overview
AI Object Detection and Tracking is a computer vision application developed using Python, YOLO, OpenCV, and Streamlit. It detects and tracks multiple objects in uploaded videos using artificial intelligence.

## Features
- Upload video files (MP4, AVI, MOV).
- AI-powered object detection using YOLO.
- Object tracking using ByteTrack.
- Automatic bounding boxes around detected objects.
- Object labels and unique tracking IDs.
- Adjustable detection confidence.
- Live processing progress.
- View and download processed videos.

## Technologies Used
- Python
- Streamlit
- OpenCV
- YOLO (Ultralytics)
- ByteTrack

## Project Structure
```text
CodeAlpha_ObjectDetectionTracking/
│
├── app.py
├── tracker.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_ObjectDetectionTracking.git
```

Navigate to the project directory:

```bash
cd CodeAlpha_ObjectDetectionTracking
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

Open the local Streamlit URL in your browser.

## How to Use
1. Open the application.
2. Upload a video.
3. Adjust detection confidence.
4. Click Start Detection.
5. Wait for video processing.
6. View and download the processed video.

## Internship
Developed as part of the CodeAlpha Artificial Intelligence Internship.

## Author
Muhammad Arman Sajjad

## License
This project is developed for educational and internship purposes.