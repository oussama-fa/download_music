#!/usr/bin/env python3
"""DownloadMusic - convert a YouTube URL to a high-quality MP3 file."""

import os
import re
import shutil
import sys
import yt_dlp


YOUTUBE_URL_PATTERN = re.compile(
    r"(?:https?://)?(?:www\.|m\.|music\.)?(?:youtube\.com/(?:watch\?.*v=|shorts/|embed/|v/)|youtu\.be/)([A-Za-z0-9_-]{11})"
)

BANNER = r"""
 ____  _   _  ____  _   _ ____  ____  _   _ _   _  ____  ____  ____
|  _ \| | | |/ ___|| | | |  _ \|  _ \| | | | \ | |/ ___||  _ \|  _ \
| |_) | |_| | |    | |_| | |_) | |_) | | | |  \| | |    | |_) | |_) |
|  __/|  _  | |___ |  _  |  _ <|  _ <| |_| | |\  | |___ |  _ <|  _ <
|_|   |_| |_|\____||_| |_|_| \_\_| \_\\___/|_| \_|\____||_| \_\_| \_\
"""


def parse_url(raw: str) -> str:
    """Validate and normalize a YouTube URL, returning a canonical watch URL."""
    raw = raw.strip()
    if not raw:
        raise ValueError("URL cannot be empty.")
    match = YOUTUBE_URL_PATTERN.search(raw)
    if not match:
        raise ValueError("Invalid YouTube URL. Please provide a valid YouTube link.")
    video_id = match.group(1)
    return f"https://www.youtube.com/watch?v={video_id}"


def build_options(output_dir: str) -> dict:
    return {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        "noplaylist": True,
        "quiet": False,
        "no_warnings": False,
    }


def main() -> int:
    print(BANNER)
    if not shutil.which("ffmpeg"):
        print("\nError: FFmpeg is not installed or not on PATH. Install it first.")
        return 1
    output_dir = os.path.join(os.getcwd(), "music")
    os.makedirs(output_dir, exist_ok=True)

    try:
        raw_url = input("Enter YouTube URL: ").strip()
        url = parse_url(raw_url)
    except ValueError as exc:
        print(f"\nError: {exc}")
        return 1

    print(f"\nAnalyzing URL: {url}")
    options = build_options(output_dir)

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get("title", "Unknown")
            duration = info.get("duration", 0)
            print(f"Title: {title}")
            print(f"Duration: {duration // 60}:{duration % 60:02d}")
            print("Downloading and converting to MP3...")
            ydl.download([url])
        print("\nDownload completed! File saved in the 'music' folder.")
        return 0
    except Exception as exc:
        print(f"\nError: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
