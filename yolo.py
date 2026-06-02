import cv2
import time
from ultralytics import YOLO

model = YOLO("yolov8n.pt")


vehicle_classes = ["car", "truck", "bus", "motorcycle"]



cap = cv2.VideoCapture("traffic.mp4")

frame_count = 0
prev_time = time.time()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame_count += 1

    results = model(frame, verbose=False)

    vehicle_count = 0

    for result in results:

        boxes = result.boxes

        for box in boxes:

            confidence = float(box.conf[0])

            
            if confidence < 0.5:
                continue

            class_id = int(box.cls[0])
            class_name = model.names[class_id]

           
            if class_name not in vehicle_classes:
                continue

            vehicle_count += 1

            
            x1, y1, x2, y2 = map(int, box.xyxy[0])

          
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

         
            label = f"{class_name} {confidence:.2f}"

            cv2.putText(
                frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (0, 255, 0),
                2
            )

    
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time

   
    cv2.rectangle(
        frame,
        (0, 0),
        (frame.shape[1], 50),
        (255, 0, 0),
        -1
    )

    cv2.putText(
        frame,
        "TRAFFIC DETECTOR",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    
    count_color = (0, 255, 0)

    if vehicle_count > 5:
        count_color = (0, 0, 255)

    cv2.putText(
        frame,
        f"Vehicles: {vehicle_count}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        count_color,
        2
    )

    
    cv2.putText(
        frame,
        f"FPS: {fps:.1f}",
        (frame.shape[1] - 150, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    
    cv2.putText(
        frame,
        f"Frame: {frame_count}",
        (frame.shape[1] - 180, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    cv2.imshow("Traffic Detector", frame)

    key = cv2.waitKey(1) & 0xFF

    # Save Screenshot
    if key == ord('s'):
        cv2.imwrite("screenshot.jpg", frame)
        print("Screenshot saved as screenshot.jpg")

    # Quit
    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()