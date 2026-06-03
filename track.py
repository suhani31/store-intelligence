from ultralytics import YOLO

model = YOLO("yolov8n.pt")

video_path = r"C:\Users\91982\Downloads\CCTV Footage-20260529T160731Z-3-00144614ea\CCTV Footage\CAM 1.mp4"

results = model.track(
    source=video_path,
    tracker="bytetrack.yaml",
    persist=True,
    save=False,
    show=False,
    classes=[0],   # person only
    imgsz=320,
    vid_stride=10  # every 10th frame
)

print("Tracking completed!")