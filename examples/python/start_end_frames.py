#!/usr/bin/env python3
"""Start-frame to end-frame 1080p transition using Kling 4.5 Pro (10-45s)."""
import os
import sys
import time
import httpx

BASE_URL = os.environ.get("SEEDVIDEO_BASE_URL", "https://seedvideo.space").rstrip("/")
API_KEY = os.environ.get("SEEDVIDEO_API_KEY", "").strip()
if not API_KEY:
    sys.exit("Set SEEDVIDEO_API_KEY=sk-vid-... first")

HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def main() -> None:
    # kling-4.5-pro rules: duration 10-45s, 0-2 images only (images[0]=start, images[1]=end),
    # output aspect ratio follows images[0]; no videos[] or audios[] supported.
    payload = {
        "model": "kling-4.5-pro",
        "prompt": "Continuous aerial glide transitioning from the morning harbor in image 1 to the illuminated night skyline in image 2",
        "resolution": "1080p",
        "duration": 10,
        "aspect_ratio": "16:9",
        "images": [
            "https://example.com/assets/start-frame.jpg",
            "https://example.com/assets/end-frame.jpg",
        ],
    }
    with httpx.Client(timeout=60.0) as client:
        r = client.post(f"{BASE_URL}/v1/videos/generations", headers=HEADERS, json=payload)
        r.raise_for_status()
        task_id = r.json()["task_id"]
        print(f"Submitted {task_id}")
        while True:
            time.sleep(5)
            st = client.get(f"{BASE_URL}/v1/videos/tasks/{task_id}", headers=HEADERS).json()
            if st["status"] in ("succeeded", "failed"):
                print(st)
                return


if __name__ == "__main__":
    main()
