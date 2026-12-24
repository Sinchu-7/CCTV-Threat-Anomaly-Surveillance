
import cv2
import numpy as np


def preprocess_frame(frame):

    # 1. Resize frame to 640 x 640
    resized_frame = cv2.resize(frame, (640, 640))

    # 2. Convert BGR image to RGB
    rgb_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2RGB)

    # 3. Normalize pixel values between 0 and 1
    normalized_frame = rgb_frame.astype(np.float32) / 255.0

    return normalized_frame


if __name__ == "__main__":

    video_path = "uploads/test_video.mp4"

    cap = cv2.VideoCapture(video_path)

    ret, frame = cap.read()

    if ret:

        processed_frame = preprocess_frame(frame)

        print("Frame preprocessing successful!")
        print("Original frame shape:", frame.shape)
        print("Processed frame shape:", processed_frame.shape)
        print("Minimum pixel value:", processed_frame.min())
        print("Maximum pixel value:", processed_frame.max())

    else:
        print("Error: Could not read video frame!")

    cap.release()
