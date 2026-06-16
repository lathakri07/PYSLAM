import cv2
import os

folder_name = r"C:/Users/Acer/Desktop/python/main/training frames"
video_filename = "Recording 2026-03-31 213129.mp4"

def extract_even_frames(folder, filename):
    video_path = os.path.join(folder, filename)

    if not os.path.exists(video_path):
        print(f"Error: Could not find '{filename}' in '{folder}'")
        return

    cap = cv2.VideoCapture(video_path)

    count = 0
    saved_count = 0

    print("Starting extraction...")

    while True:
        success, frame = cap.read()

        if not success:
            break

        if count % 2 == 0:
            output_name = os.path.join(folder, f"frame_{count:05d}.jpg")
            cv2.imwrite(output_name, frame)
            saved_count += 1

        count += 1

    cap.release()
    print(f"Finished! Total frames processed: {count}")
    print(f"Total even frames saved to '{folder}': {saved_count}")

extract_even_frames(folder_name, video_filename)