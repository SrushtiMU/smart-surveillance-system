import streamlit as st
import cv2
import tempfile
from ultralytics import YOLO

st.title("Smart Surveillance Dashboard")

video_file = st.file_uploader("Upload CCTV Video")

if video_file is not None:

    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(video_file.read())

    model = YOLO("yolov8n.pt")

    cap = cv2.VideoCapture(tfile.name)

    frame_window = st.image([])

    while cap.isOpened():

        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        annotated_frame = results[0].plot()

        frame_window.image(annotated_frame, channels="BGR")

    cap.release()