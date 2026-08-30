import cv2
import os

input_video = input("Enter the path to the input video file: ")
output_directory = input("Enter the path to the output directory: ")

TARGET_FPS = 24  # frames to extract per second of video

if not os.path.isfile(input_video):
    print(f"Error: Input video file '{input_video}' does not exist.")
    exit()

if not os.path.exists(output_directory):
    os.makedirs(output_directory)
    print(f"Created output directory: {output_directory}")

vidcap = cv2.VideoCapture(input_video)
source_fps = vidcap.get(cv2.CAP_PROP_FPS)

if not source_fps or source_fps <= 0:
    print("Error: Could not determine the video's FPS.")
    exit()

if TARGET_FPS > source_fps:
    print(f"Warning: Video's source FPS ({source_fps:.2f}) is lower than the "
          f"target ({TARGET_FPS}). Extracting every frame instead.")

# How many source frames to advance per extracted frame (can be fractional)
frame_step = source_fps / TARGET_FPS

count = 0             # number of frames saved
next_frame_pos = 0.0  # next source frame index (float) to grab

while True:
    frame_index = round(next_frame_pos)
    vidcap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
    success, image = vidcap.read()

    if not success:
        break

    frame_filename = os.path.join(output_directory, f"frame{count}.jpg")
    cv2.imwrite(frame_filename, image)

    if not os.path.isfile(frame_filename):
        print(f"Error: Failed to save frame {count}.")
        exit()

    print(f"Saved frame {count} to {frame_filename}")

    count += 1
    next_frame_pos += frame_step

vidcap.release()
print(f"Done. Extracted {count} frames at {TARGET_FPS} fps "
      f"(source video was {source_fps:.2f} fps).")