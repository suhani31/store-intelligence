from ultralytics import YOLO

print("Loading model...")

model = YOLO("yolov8n.pt")

video_path = r"C:\Users\91982\Downloads\CCTV Footage-20260529T160731Z-3-00144614ea\CCTV Footage\CAM 1.mp4"

print("Running detection...")

results = model.predict(
    source=video_path,
    save=True,
    conf=0.4
)

print("Detection completed!")