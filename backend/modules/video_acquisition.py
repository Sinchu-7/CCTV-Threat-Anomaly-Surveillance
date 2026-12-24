
import cv2
import os


def read_video(video_path):

    # Check whether video file exists
    if not os.path.exists(video_path):
        print("Error: Video file not found!")
        print("Video Path:", video_path)
        return

    # Open video
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video!")
        return

    # Get video information
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    print("\nCCTV Video Information")
    print("----------------------")
    print("Video:", os.path.basename(video_path))
    print("FPS:", fps)
    print("Width:", width)
    print("Height:", height)
    print("Total Frames:", total_frames)
    print("----------------------")

    frame_count = 0

    # Read video frame by frame
    while True:

        ret, frame = cap.read()

        if not ret:
            break

        frame_count += 1

        # Display frame number
        cv2.putText(
            frame,
            f"Frame: {frame_count}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Display CCTV video
        cv2.imshow("CCTV Surveillance - Video", frame)

        # Press Q to stop video
        if cv2.waitKey(25) & 0xFF == ord('q'):
            print("Video playback stopped by user.")
            break

    print("\nTotal Frames Processed:", frame_count)

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

    print("Video Processing Completed Successfully!")


if __name__ == "__main__":

    # Project root directory
    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )

    # Video file path
    video_path = os.path.join(
        BASE_DIR,
        "backend",
        "uploads",
        "video3.mp4"
    )

    read_video(video_path)
