import cv2
from ultralytics import YOLO
from emit import save_count
import time

model = YOLO("yolov8n.pt")

video_path = "../videos/CAM 1.mp4"

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Video not found!")
    exit()

last_save = time.time()
while cap.isOpened():
    success, frame = cap.read()

    if not success:
        break

    results = model(frame)
    person_count = 0

    for box in results[0].boxes:
        cls = int(box.cls[0])

        if cls == 0:  # person
            person_count += 1

    print("Customers:", person_count)
    if time.time() - last_save > 5:
        save_count(person_count)
        last_save = time.time()

    annotated = results[0].plot()
    cv2.putText(
        annotated,
        f"Customers: {person_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Store Intelligence", annotated)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()