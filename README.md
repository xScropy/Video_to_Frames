<p align="center"><img src="docs/banner.png" alt="Video to Frames: turn any video into still images at the rate you choose"></p>

<p align="center">
  <img src="https://img.shields.io/badge/platform-Python%203-444?style=flat-square" alt="Platform: Python 3">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-444?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/xScropy/Video_to_Frames"><img src="https://img.shields.io/github/stars/xScropy/Video_to_Frames?style=flat-square" alt="Stars"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#usage">Usage</a> ·
  <a href="#examples">Examples</a>
</p>

# Video to Frames

One small Python script that saves a video as numbered JPG images. Use it for datasets, thumbnails, storyboards, or finding the one perfect frame.

<p align="center">
  <img src="docs/screenshots/frames.png" alt="Twelve frames from a two-second clip at 6 frames a second">
</p>

<p align="center"><sub>A two-second clip at <code>--fps 6</code> gives 12 images.</sub></p>

## Why this one

- **Pick any rate**, including one frame every few seconds.
- **Never invents frames.** If you ask for more than the video has, it saves every real frame and tells you.
- **One file, one dependency.** Easy to read and easy to change.

## Install

```bash
git clone https://github.com/xScropy/Video_to_Frames.git
cd Video_to_Frames
pip install opencv-python
```

## Usage

```bash
python Video_to_Frames.py --fps 6
```

It asks for the video and the output folder. Paths work with or without quotes, and the folder is created if it does not exist.

```text
Enter the path to the input video file: "C:\Videos\clip.mp4"
Enter the path to the output directory: "C:\Frames"
Created output directory: C:\Frames
Saved frame 0 to C:\Frames\frame0.jpg
...
Done. Extracted 12 frames at 6.0 fps (source video was 30.00 fps).
```

## Examples

| Command | Result |
|---|---|
| `python Video_to_Frames.py` | 24 frames a second, the default |
| `python Video_to_Frames.py --fps 1` | One frame a second |
| `python Video_to_Frames.py --fps 0.5` | One frame every two seconds |
| `python Video_to_Frames.py --fps 60` | Up to 60 a second, if the video has them |

## Contributing

Bug reports and ideas are welcome in [Issues](https://github.com/xScropy/Video_to_Frames/issues). For code, open a pull request that does one thing and says how you tested it.

If this is useful to you, a star helps other people find it.

## License

[MIT](LICENSE) © xScropy
