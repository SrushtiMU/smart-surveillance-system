from ultralytics import YOLO
from config import MODEL_PATH

model = YOLO(MODEL_PATH)

def detect_objects(frame):
    results = model(frame)
    detections = []
    for result in results:
        for box in result.boxes:
            x1,y1,x2,y2 = box.xyxy[0]
            conf = box.conf[0]
            detections.append([int(x1),int(y1),int(x2),int(y2),float(conf)])
    return detections
