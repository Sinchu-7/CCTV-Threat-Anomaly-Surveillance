
import cv2
from ultralytics import YOLO


# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")


def detect_objects(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video!")
        return

    print("YOLOv8 Object Detection Started")

    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # Detect objects in the frame
        results = model(frame, conf=0.40, verbose=False)

        # Draw bounding boxes and labels
        output_frame = results[0].plot()

        cv2.imshow(
            "CCTV - YOLOv8 Object Detection",
            output_frame
        )

        if cv2.waitKey(25) & 0xFF == ord('q'):
            break

    print("Total Frames Processed:", frame_count)

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":

    video_path = "uploads/test_video.mp4"

    detect_objects(video_path)
