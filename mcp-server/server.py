#!/usr/bin/env python3
"""Backwards-compatible entrypoint for `python mcp-server/server.py`."""
from seedvideo_mcp.server import (
    generate_4k_image,
    generate_video,
    get_balance,
    get_image_task,
    get_video_task,
    list_models,
    main,
    mcp,
)

__all__ = [
    "mcp",
    "list_models",
    "get_balance",
    "generate_video",
    "get_video_task",
    "generate_4k_image",
    "get_image_task",
    "main",
]

if __name__ == "__main__":
    main()
