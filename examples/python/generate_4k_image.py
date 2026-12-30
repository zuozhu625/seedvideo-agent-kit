#!/usr/bin/env python3
"""Native 4K UHD (3840x2160) PNG generation via image-2.6-sunburst-4k ($0.013/image)."""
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


def main() -> None:
    payload = {
        "model": "image-2.6-sunburst-4k",
        "prompt": "Minimalist studio photography of a brushed titanium cinema lens on dark basalt stone, soft directional rim light, 4K sharp focus",
        "aspect_ratio": "16:9",
        "images": [],  # Optional: up to 6 reference HTTPS URLs or Base64 data URLs
    }
    with httpx.Client(timeout=60.0) as client:
        r = client.post(f"{BASE_URL}/v1/images/generations", headers=HEADERS, json=payload)
        r.raise_for_status()
        task_id = r.json()["task_id"]
        print(f"Submitted {task_id} ($0.013)")

        while True:
            time.sleep(5)
            st = client.get(f"{BASE_URL}/v1/images/tasks/{task_id}", headers=HEADERS).json()
            print(f"  status={st['status']}")
            if st["status"] == "succeeded":
                out = Path("output_4k.png")
                img = client.get(st["image_url"], follow_redirects=True, timeout=120.0)
                img.raise_for_status()
                out.write_bytes(img.content)
                print(f"Saved {out.resolve()} ({len(img.content):,} bytes)")
                return
            if st["status"] == "failed":
                sys.exit(f"Failed (auto-refunded={st['refunded']}): {st.get('error_message')}")


if __name__ == "__main__":
    main()
