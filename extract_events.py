from ultralytics import YOLO
import json

model = YOLO("yolov8n.pt")

video_path = input("Enter video path: ")
camera_id = input("Enter camera id (e.g. CAM_1): ")

events = []

results = model.track(
    source=video_path,
    stream=True,      # IMPORTANT
    persist=True,
    tracker="bytetrack.yaml",
    classes=[0],
    imgsz=320,
    vid_stride=10,
    save=False,
    show=False
)

frame_no = 0

for result in results:
    frame_no += 1

    if result.boxes.id is not None:

        ids = result.boxes.id.cpu().tolist()

        for track_id in ids:
            events.append({
                "frame": frame_no,
                "track_id": int(track_id),
                "camera_id": camera_id,
                "event_type": "PERSON_DETECTED"
            })

with open("events.json", "w") as f:
    json.dump(events, f, indent=4)

print(f"Generated {len(events)} events")

