import cv2
from config import VIDEO_PATH
from detection.detect import detect_objects
from tracking.tracker import track_objects
from alerts.suspicious_activity import detect_suspicious

cap = cv2.VideoCapture(VIDEO_PATH)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    detections = detect_objects(frame)
    tracked_objects = track_objects(frame, detections)
    alerts = detect_suspicious(tracked_objects)

    for obj in tracked_objects:
        x1,y1,x2,y2 = obj["bbox"]
        cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
        cv2.putText(frame,f"ID:{obj['id']}",(x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)

    for alert in alerts:
        cv2.putText(frame,alert,(50,50),
                    cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

    cv2.imshow("Smart Surveillance",frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
