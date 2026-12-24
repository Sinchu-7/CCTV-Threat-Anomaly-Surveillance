
import cv2
from pathlib import Path
import sys
from ultralytics import YOLO


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from database.database import initialize_database, insert_event


# ==========================================
# MODEL AND VIDEO PATHS
# ==========================================

MODEL_PATH = BASE_DIR / "yolov8n.pt"

VIDEO_PATH = BASE_DIR / "uploads" / "video3.mp4"

# Objects to flag for review
THREAT_OBJECTS = ["knife", "scissors"]


# ==========================================
# LOAD YOLOv8 MODEL
# ==========================================

print("Loading YOLOv8 Model...")

model = YOLO(str(MODEL_PATH))

print("YOLOv8 Model Loaded Successfully!")


# ==========================================
# THREAT DETECTION FUNCTION
# ==========================================

def detect_threats(video_path=VIDEO_PATH):

    initialize_database()

    # Create evidence folder
    evidence_folder = BASE_DIR / "evidence"
    evidence_folder.mkdir(parents=True, exist_ok=True)

    if not Path(video_path).exists():
        print("Error: Video file not found!")
        print("Path:", video_path)
        return

    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        print("Error: Cannot open video!")
        return

    print("\nCCTV Threat Detection Started")
    print("--------------------------------")

    frame_count = 0
    threat_count = 0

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

        # Examine detected objects
        for box in results[0].boxes:

            class_id = int(box.cls[0])
            label = model.names[class_id]
            confidence = float(box.conf[0])

            if label in THREAT_OBJECTS:

                threat_count += 1

                print(
                    f"Potential threat object detected: "
                    f"{label}, Frame: {frame_count}, "
                    f"Confidence: {confidence:.2f}"
                )

                # Save evidence image
                image_name = f"threat_frame_{frame_count}.jpg"

                image_path = evidence_folder / image_name

                cv2.imwrite(str(image_path), output_frame)

                # Store event in SQLite
                insert_event(
                    event_type="Potential Threat",
                    camera_id="CAM_01",
                    description=(
                        f"Potential {label} detected "
                        f"in frame {frame_count}. "
                        f"Confidence: {confidence:.2f}"
                    ),
                    image_path=str(image_path)
                )

        # Display frame number
        cv2.putText(
            output_frame,
            f"Frame: {frame_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow(
            "CCTV Threat Detection - YOLOv8",
            output_frame
        )

        if cv2.waitKey(25) & 0xFF == ord("q"):
            print("Detection stopped by user.")
            break

    cap.release()
    cv2.destroyAllWindows()

    print("\n--------------------------------")
    print("THREAT DETECTION COMPLETED")
    print("--------------------------------")
    print("Total Frames Processed:", frame_count)
    print("Potential Threat Detections:", threat_count)


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    detect_threats()
