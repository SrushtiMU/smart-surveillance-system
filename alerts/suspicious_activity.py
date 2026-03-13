def detect_suspicious(tracked_objects):
    alerts = []
    for obj in tracked_objects:
        x1,y1,x2,y2 = obj["bbox"]
        width = x2-x1
        if width > 200:
            alerts.append(f"Suspicious object ID {obj['id']}")
    return alerts
