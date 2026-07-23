import cv2
import os

video_path = "temp/video1.mp4"
output_folder = "temp/frames"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Open video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Get video FPS
fps = cap.get(cv2.CAP_PROP_FPS)

# Number of frames corresponding to 5 seconds
frame_interval = int(fps * 5)

frame_count = 0
saved_count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Save one frame every 5 seconds
    if frame_count % frame_interval == 0:
        filename = os.path.join(output_folder, f"frame{saved_count + 1}.jpg")
        cv2.imwrite(filename, frame)
        print(f"Saved: {filename}")
        saved_count += 1

    frame_count += 1

cap.release()

print("\nFrame extraction completed!")
print(f"Total frames saved: {saved_count}")