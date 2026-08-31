# Video_to_Frames.py

## Overview

`Video_to_Frames.py` is a Python script created by xScropy for extracting frames from a video. This README provides information on the script's requirements and implementation.

## Requirements

1. **Python:** Ensure Python is installed on your system.

2. **OpenCV:** Install the OpenCV library using the following command:
    ```
    pip install opencv-python
    ```

## Usage

1. **Clone the Repository:**
   ```
   git clone https://github.com/xScropy/Video_to_Frames.git
   cd Video_to_Frames
   ```

2. **Run the Script:**
   ```
   python Video_to_Frames.py
   ```
   Or with a custom FPS:
   ```
   python Video_to_Frames.py --fps 30
   ```

3. **Follow the Prompts:**
   - Enter the path to the input video file.
   - Enter the path to the output directory.
   - Paths can be entered **with or without surrounding quotes** (e.g., `"C:\path\to\video.mp4"` works fine).

4. **Review Output:**
   - The script extracts frames from the video at the specified rate (default: **24 frames per second**).
   - For example, a 10-second video at the default 24 FPS will produce 240 extracted frames.
   - If the source video's FPS is lower than the target, the script will extract every available frame instead and print a warning.
   - All extracted frames are saved as `.jpg` images in the specified output directory.

## Command-Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `--fps` | Number of frames to extract per second of video | `24` |

### Examples

```bash
# Default 24 FPS
python Video_to_Frames.py

# Extract 1 frame per second
python Video_to_Frames.py --fps 1

# Extract 60 frames per second
python Video_to_Frames.py --fps 60

# Extract at a fractional rate (e.g., 0.5 = one frame every 2 seconds)
python Video_to_Frames.py --fps 0.5
```

## Example Session

```
$ python Video_to_Frames.py --fps 30
Enter the path to the input video file: "C:\Videos\clip.mp4"
Enter the path to the output directory: "C:\Frames\output"
Created output directory: C:\Frames\output
Saved frame 0 to C:\Frames\output\frame0.jpg
Saved frame 1 to C:\Frames\output\frame1.jpg
...
Done. Extracted 300 frames at 30.0 fps (source video was 60.00 fps).
```
