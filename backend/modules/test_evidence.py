
import cv2
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

VIDEO_PATH = BASE_DIR / "uploads" / "video3.mp4"
EVIDENCE_DIR = BASE_DIR / "evidence"

EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

cap = cv2.VideoCapture(str(VIDEO_PATH))

if not cap.isOpened():
    print("Error: Could not open CCTV video.")
    exit()

ret, frame = cap.read()

if ret:
    image_path = EVIDENCE_DIR / "test_evidence.jpg"
    cv2.imwrite(str(image_path), frame)
    print("Evidence image saved successfully!")
    print("Image path:", image_path)
else:
    print("Error: Could not capture video frame.")

cap.release()
