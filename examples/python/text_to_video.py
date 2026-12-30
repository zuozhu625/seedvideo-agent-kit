#!/usr/bin/env python3
"""Text-to-video example for SeedVideoAPI (auto-polls & downloads MP4)."""
import os
import sys
import time
from pathlib import Path
import httpx

BASE_URL = os.environ.get("SEEDVIDEO_BASE_URL", "https://seedvideo.space").rstrip("/")
API_KEY = os.environ.get("SEEDVIDEO_API_KEY", "").strip()
if not API_KEY:
    sys.exit("Set SEEDVIDEO_API_KEY=sk-vid-... first (get one at https://seedvideo.space/dashboard?utm_source=github)")

HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def main() -> None:
    payload = {
        "model": "seedance-2.6-flash",
        "prompt": "Wide aerial shot gliding over misty coastal cliffs at sunrise, golden rim light, 35mm cinema film",
        "resolution": "720p",
        "duration": 5,
        "aspect_ratio": "16:9",
    }
    with httpx.Client(timeout=60.0) as client:
        r = client.post(f"{BASE_URL}/v1/videos/generations", headers=HEADERS, json=payload)
        r.raise_for_status()
        task = r.json()
        task_id = task["task_id"]
        print(f"Submitted {task_id} (estimated ${task['estimated_cost_usd']})")

        while True:
            time.sleep(5)
            st = client.get(f"{BASE_URL}/v1/videos/tasks/{task_id}", headers=HEADERS).json()
            print(f"  status={st['status']}")
            if st["status"] == "succeeded":
                out = Path("output_video.mp4")
                with client.stream("GET", st["video_url"], follow_redirects=True, timeout=180.0) as dl:
                    dl.raise_for_status()
                    with out.open("wb") as f:
                        for chunk in dl.iter_bytes(65536):
                            f.write(chunk)
                print(f"Saved {out.resolve()} (actual cost: ${st['actual_cost_usd']})")
                return
            if st["status"] == "failed":
                sys.exit(f"Job failed (auto-refunded={st['refunded']}): {st.get('error_message')}")


if __name__ == "__main__":
    main()
