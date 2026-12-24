
import cv2
import numpy as np
from pathlib import Path
import sys


# ==========================================
# PROJECT PATH CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from database.database import initialize_database, insert_event


# ==========================================
# ANOMALY DETECTION SETTINGS
# ==========================================

MOTION_THRESHOLD = 25
ANOMALY_PERCENTAGE = 15


# ==========================================
# VIDEO PATH
# ==========================================

VIDEO_PATH = BASE_DIR / "uploads" / "video3.mp4"


# ==========================================
# ANOMALY DETECTION FUNCTION
# ==========================================

def detect_anomalies(video_path=VIDEO_PATH):

    initialize_database()

    # Create evidence folder
    evidence_folder = BASE_DIR / "evidence"
    evidence_folder.mkdir(parents=True, exist_ok=True)

    # Open CCTV video
    cap = cv2.VideoCapture(str(video_path))

    if not cap.isOpened():
        print("Error: Cannot open video!")
        print("Video Path:", video_path)
        return

    print("\nCCTV Anomaly Detection Started")
    print("--------------------------------")

    # Read first frame
    ret, previous_frame = cap.read()

    if not ret:
        print("Error: Cannot read video!")
        cap.release()
        return

    previous_gray = cv2.cvtColor(
        previous_frame,
        cv2.COLOR_BGR2GRAY
    )

    frame_count = 1
    anomaly_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # Convert current frame to grayscale
        current_gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        # Calculate frame difference
        difference = cv2.absdiff(
            previous_gray,
            current_gray
        )

        # Apply threshold
        _, threshold = cv2.threshold(
            difference,
            MOTION_THRESHOLD,
            255,
            cv2.THRESH_BINARY
        )

        # Calculate changed pixels
        changed_pixels = np.count_nonzero(threshold)
        total_pixels = threshold.size

        motion_percentage = (
            changed_pixels / total_pixels
        ) * 100

        # Check for unusual motion
        if motion_percentage > ANOMALY_PERCENTAGE:

            anomaly_count += 1

            print(
                f"Potential unusual motion detected "
                f"in frame {frame_count}: "
                f"{motion_percentage:.2f}%"
            )

            # Save evidence image
            image_name = f"anomaly_frame_{frame_count}.jpg"

            image_path = evidence_folder / image_name

            cv2.imwrite(str(image_path), frame)

            # Store event in database
            insert_event(
                event_type="Motion Anomaly",
                camera_id="CAM_01",
                description=(
                    f"Unusual motion detected in "
                    f"frame {frame_count}. "
                    f"Motion: {motion_percentage:.2f}%"
                ),
                image_path=str(image_path)
            )

            cv2.putText(
                frame,
                "UNUSUAL MOTION",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                2
            )

        else:

            cv2.putText(
                frame,
                "Normal Motion",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

        # Display motion percentage
        cv2.putText(
            frame,
            f"Motion: {motion_percentage:.2f}%",
            (30, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 0),
            2
        )

        # Display CCTV video
        cv2.imshow(
            "CCTV Anomaly Detection",
            frame
        )

        previous_gray = current_gray

        # Press Q to stop
        if cv2.waitKey(25) & 0xFF == ord("q"):
            print("Detection stopped by user.")
            break

    print("\n--------------------------------")
    print("ANOMALY DETECTION COMPLETED")
    print("--------------------------------")
    print("Total Frames Processed:", frame_count)
    print("Potential Motion Anomalies:", anomaly_count)

    cap.release()
    cv2.destroyAllWindows()


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    detect_anomalies()
