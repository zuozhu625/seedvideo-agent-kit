#!/usr/bin/env python3
"""Multimodal reference video example: reference images + reference video + reference audio."""
import base64
import mimetypes
import os
import sys
import time
from pathlib import Path
import httpx

BASE_URL = os.environ.get("SEEDVIDEO_BASE_URL", "https://seedvideo.space").rstrip("/")
API_KEY = os.environ.get("SEEDVIDEO_API_KEY", "").strip()
if not API_KEY:
    sys.exit("Set SEEDVIDEO_API_KEY=sk-vid-... first")

HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def encode_local_image(path: str) -> str:
    """Convert a local image file to a Base64 data URL (<=20 MB)."""
    p = Path(path)
    mime, _ = mimetypes.guess_type(str(p))
    mime = mime or "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode('ascii')}"


def main() -> None:
    # Full multimodal models: seedance-2.6-pro-flat (30/10/10), seedance-2.6-pro (30/10/10),
    # seedance-2.6-flash (10/5/5), pixverse-v7-flat (30/5/5), muse-2.0-720p (20/5/5), hailuo-h3 (9/3/3)
    payload = {
        "model": "seedance-2.6-pro-flat",
        "prompt": (
            "Use the protagonist from image 1 wearing the coat from image 2 in a rainy neon alley. "
            "Follow the smooth tracking camera motion from video 1 and sync footsteps and pacing to audio 1."
        ),
        "resolution": "720p",
        "duration": 15,
        "aspect_ratio": "9:16",
        "images": [
            "https://example.com/assets/character-portrait.jpg",  # or encode_local_image("./portrait.jpg")
            "https://example.com/assets/trench-coat.png",
        ],
        "videos": [
            "https://example.com/assets/camera-motion-ref.mp4",   # public HTTPS URL recommended (32 MB body cap)
        ],
        "audios": [
            "https://example.com/assets/rain-footsteps.mp3",
        ],
    }

    with httpx.Client(timeout=60.0) as client:
        r = client.post(f"{BASE_URL}/v1/videos/generations", headers=HEADERS, json=payload)
        r.raise_for_status()
        task_id = r.json()["task_id"]
        print(f"Submitted multimodal task {task_id}")
        while True:
            time.sleep(5)
            st = client.get(f"{BASE_URL}/v1/videos/tasks/{task_id}", headers=HEADERS).json()
            if st["status"] in ("succeeded", "failed"):
                print(st)
                return


if __name__ == "__main__":
    main()
