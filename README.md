# DownloadMusic

![DownloadMusic banner](banner.svg)

A small, professional command-line tool that downloads audio from a YouTube URL and converts it to a high-quality MP3 file.

## How it works

1. You paste a YouTube URL (watch, short, embed, or `youtu.be` link).
2. The tool parses and validates the URL, extracting the video ID.
3. It analyzes the video metadata (title, duration) before downloading.
4. It downloads the best available audio stream and converts it to MP3 (192 kbps) using FFmpeg.
5. The resulting `.mp3` file is saved into the `music/` folder.

## Requirements

- Python 3.9+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg](https://ffmpeg.org/) (required for MP3 conversion)

## Installation

```bash
git clone https://github.com/oussama-fa/download_music
cd download_music
python -m venv venv
source venv/bin/activate
pip install yt-dlp
```

Make sure `ffmpeg` is available on your `PATH`.

## Usage

```bash
python download_music.py
```

Then enter a YouTube URL when prompted:

```
Enter YouTube URL: https://www.youtube.com/watch?v=LXEKuttVRIo
```

Output:

```
Analyzing URL: https://www.youtube.com/watch?v=LXEKuttVRIo
Title: ...
Duration: 3:32
Downloading and converting to MP3...

Download completed! File saved in the 'music' folder.
```

The converted `.mp3` file is written to `./music/`.

## Project layout

```
DownloadMusic/
├── download_music.py   # Main entry point
├── banner.svg          # Project banner used in README
├── music/              # Downloaded MP3 files (created at runtime)
└── README.md
```

## License

MIT
