
import cv2
import os
from ultralytics import YOLO


# ==========================================
# CCTV OBJECT DETECTION MODULE
# ==========================================

# Find project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

# YOLO model path
MODEL_PATH = os.path.join(BASE_DIR, "backend", "yolov8n.pt")

# Video path
VIDEO_PATH = os.path.join(
    BASE_DIR,
    "backend",
    "uploads",
    "video3.mp4"
)


# ==========================================
# LOAD YOLOv8 MODEL
# ==========================================

print("Loading YOLOv8 Model...")

model = YOLO(MODEL_PATH)

print("YOLOv8 Model Loaded Successfully!")


# ==========================================
# OBJECT DETECTION FUNCTION
# ==========================================

def detect_objects(video_path=VIDEO_PATH):

    if not os.path.exists(video_path):
        print("Error: Video file not found!")
        print("Path:", video_path)
        return

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open CCTV video!")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print("\nCCTV Object Detection Started")
    print("--------------------------------")
    print("Video:", os.path.basename(video_path))
    print("FPS:", fps)
    print("Resolution:", width, "x", height)

    frame_count = 0
    total_detections = 0
    detected_classes = set()

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # YOLOv8 object detection
        results = model(
            frame,
            conf=0.40,
            verbose=False
        )

        output_frame = results[0].plot()

        # Count detected objects
        detection_count = len(results[0].boxes)

        total_detections += detection_count

        # Collect detected object names
        for box in results[0].boxes:

            class_id = int(box.cls[0])

            object_name = model.names[class_id]

            detected_classes.add(object_name)

        # Display detection information
        cv2.putText(
            output_frame,
            f"Frame: {frame_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.putText(
            output_frame,
            f"Objects Detected: {detection_count}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

        # Display CCTV detection window
        cv2.imshow(
            "CCTV Threat Surveillance - YOLOv8",
            output_frame
        )

        # Press Q to stop
        if cv2.waitKey(25) & 0xFF == ord("q"):
            print("Detection stopped by user.")
            break

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

    print("\n--------------------------------")
    print("OBJECT DETECTION COMPLETED")
    print("--------------------------------")
    print("Total Frames Processed:", frame_count)
    print("Total Object Detections:", total_detections)
    print("Unique Object Classes:", len(detected_classes))
    print("Detected Classes:", sorted(detected_classes))


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    detect_objects()
