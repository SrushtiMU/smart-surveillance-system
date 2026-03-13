from deep_sort_realtime.deepsort_tracker import DeepSort

tracker = DeepSort(max_age=30)

def track_objects(frame, detections):
    tracks = tracker.update_tracks(detections, frame=frame)
    tracked_objects = []

    for track in tracks:
        if not track.is_confirmed():
            continue
        track_id = track.track_id
        l,t,r,b = track.to_ltrb()
        tracked_objects.append({
            "id":track_id,
            "bbox":[int(l),int(t),int(r),int(b)]
        })

    return tracked_objects
