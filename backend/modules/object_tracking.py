
import cv2
import os
import torch

from ultralytics import YOLO
from deep_sort_realtime.deepsort_tracker import DeepSort


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR, "backend", "yolov8n.pt"
)

VIDEO_PATH = os.path.join(
    BASE_DIR, "backend", "uploads", "video3.mp4"
)


# ==========================================
# PYTORCH COMPATIBILITY
# ==========================================

original_torch_load = torch.load


def compatible_torch_load(*args, **kwargs):
    kwargs["weights_only"] = False
    return original_torch_load(*args, **kwargs)


torch.load = compatible_torch_load


# ==========================================
# LOAD YOLO MODEL
# ==========================================

print("Loading YOLOv8 Model...")

model = YOLO(MODEL_PATH)

print("YOLOv8 Model Loaded Successfully!")


# ==========================================
# INITIALIZE DEEPSORT
# ==========================================

tracker = DeepSort(
    max_age=30,
    n_init=2,
    max_cosine_distance=0.4
)

print("DeepSORT Tracker Initialized Successfully!")


# ==========================================
# OBJECT TRACKING FUNCTION
# ==========================================

def track_objects(video_path=VIDEO_PATH):

    if not os.path.exists(video_path):
        print("Error: Video file not found!")
        print("Path:", video_path)
        return

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video!")
        return

    print("\nCCTV Object Tracking Started")
    print("--------------------------------")

    frame_count = 0
    total_tracks = set()

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # YOLOv8 detection
        results = model(
            frame,
            conf=0.40,
            verbose=False
        )

        detections = []

        # Extract detection information
        for box in results[0].boxes:

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            confidence = float(box.conf[0])

            class_id = int(box.cls[0])

            label = model.names[class_id]

            width = x2 - x1
            height = y2 - y1

            detections.append((
                [x1, y1, width, height],
                confidence,
                label
            ))

        # DeepSORT tracking
        tracks = tracker.update_tracks(
            detections,
            frame=frame
        )

        # Draw tracking information
        for track in tracks:

            if not track.is_confirmed():
                continue

            track_id = track.track_id

            total_tracks.add(track_id)

            l, t, r, b = map(
                int,
                track.to_ltrb()
            )

            cv2.rectangle(
                frame,
                (l, t),
                (r, b),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"ID: {track_id}",
                (l, max(t - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

        # Display frame number
        cv2.putText(
            frame,
            f"Frame: {frame_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

        cv2.imshow(
            "CCTV Object Tracking - DeepSORT",
            frame
        )

        if cv2.waitKey(25) & 0xFF == ord("q"):
            print("Tracking stopped by user.")
            break

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

    print("\n--------------------------------")
    print("OBJECT TRACKING COMPLETED")
    print("--------------------------------")
    print("Total Frames Processed:", frame_count)
    print("Unique Track IDs:", len(total_tracks))


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    track_objects()
