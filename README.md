# Vedio_to_Frames.py

## Overview

`Vedio_to_Frames.py` is a Python script created by xScropy for extracting frames from a video. This README provides information on the script's requirements and implementation.

## Requirements

1. **Python:** Ensure Python is installed on your system.

2. **OpenCV:** Install the OpenCV library using the following command:
    ```
    pip install opencv-python
    ```

## Usage

1. **Clone the Repository:**
   ```
   git clone https://github.com/Sh-bharat/Vedio_to_Frames.git
   cd Vedio_to_Frames
   ```

2. **Run the Script:**
   ```
   python Vedio_to_Frames.py
   ```

3. **Follow the Prompts:**
   - Enter the path to the input video file.
   - Enter the path to the output directory.

4. **Review Output:**
   - The script extracts frames from the video at a fixed rate of **24 frames per second**, regardless of the source video's original FPS.
   - For example, a 10-second video will produce 240 extracted frames.
   - If the source video's FPS is lower than 24, the script will extract every available frame instead and print a warning.
   - All extracted frames are saved as `.jpg` images in the specified output directory.

## Extraction Rate

By default, the script extracts frames at **24 FPS**. You can change this by editing the `TARGET_FPS` variable near the top of the script:

```python
TARGET_FPS = 24  # frames to extract per second of video
```

## Example

```bash
Enter the path to the input video file: path/to/input/video.mp4
Enter the path to the output directory: path/to/output/directory
Created output directory: path/to/output/directory
Saved frame 0 to path/to/output/directory/frame0.jpg
Saved frame 1 to path/to/output/directory/frame1.jpg
...
Done. Extracted 240 frames at 24 fps (source video was 30.00 fps).
```
