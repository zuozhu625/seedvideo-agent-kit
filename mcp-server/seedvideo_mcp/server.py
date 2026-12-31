#!/usr/bin/env python3
"""
SeedVideoAPI MCP Server (stdio)

Exposes 6 MCP tools for Claude Code, Cursor, Codex, Antigravity, and Claude Desktop:
  - list_models: Fetch live 13-model catalog, pricing, and reference limits
  - get_balance: Check available/frozen USD balance and RPM limit
  - generate_video: Submit a video job (optionally wait & download MP4 locally)
  - get_video_task: Poll an existing video task
  - generate_4k_image: Submit a native 4K UHD image job (optionally wait & download PNG)
  - get_image_task: Poll an existing 4K image task

Required env var:
  SEEDVIDEO_API_KEY=sk-vid-...
Optional env var:
  SEEDVIDEO_BASE_URL=https://seedvideo.space
"""
from __future__ import annotations

import asyncio
import base64
import mimetypes
import os
from pathlib import Path
from typing import Any, Optional

import httpx
try:
    from mcp.server.mcpserver import MCPServer as _MCPServer
except ImportError:
    from mcp.server.fastmcp import FastMCP as _MCPServer

from seedvideo_mcp import __version__

BASE_URL = os.environ.get("SEEDVIDEO_BASE_URL", "https://seedvideo.space").rstrip("/")
mcp = _MCPServer("seedvideo-api")


def _auth_headers() -> dict[str, str]:
    api_key = os.environ.get("SEEDVIDEO_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "SEEDVIDEO_API_KEY environment variable is not set. "
            "Create a key at https://seedvideo.space/dashboard?utm_source=pypi_mcp"
        )
    return {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": f"seedvideo-mcp/{__version__}",
    }


def _normalize_media_item(item: str) -> str:
    """Pass through https:// URLs or data: URIs; encode local image/media paths as Base64 data URLs."""
    val = item.strip()
    if val.startswith(("http://", "https://", "data:")):
        return val
    p = Path(val).expanduser()
    if not p.is_file():
        raise ValueError(f"Local media file not found: {val}")
    size_mb = p.stat().st_size / (1024 * 1024)
    if size_mb > 20.0:
        raise ValueError(
            f"Local file '{p.name}' is {size_mb:.1f} MB (>20 MB). "
            "Upload large videos/audios to a public HTTPS URL and pass the URL instead."
        )
    mime, _ = mimetypes.guess_type(str(p))
    mime = mime or "application/octet-stream"
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


async def _download_file(url: str, output_path: str) -> str:
    dest = Path(output_path).expanduser().resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    async with httpx.AsyncClient(timeout=180.0, follow_redirects=True) as client:
        async with client.stream("GET", url) as resp:
            resp.raise_for_status()
            with dest.open("wb") as f:
                async for chunk in resp.aiter_bytes(65536):
                    f.write(chunk)
    return str(dest)


@mcp.tool()
async def list_models() -> dict[str, Any]:
    """List all live SeedVideoAPI video & 4K image models, pricing, resolutions, durations, and reference limits."""
    async with httpx.AsyncClient(timeout=20.0) as client:
        r = await client.get(f"{BASE_URL}/v1/models")
        r.raise_for_status()
        return r.json()


@mcp.tool()
async def get_balance() -> dict[str, Any]:
    """Query current available USD balance, frozen escrow, discount rate, and per-key RPM limit."""
    async with httpx.AsyncClient(timeout=20.0) as client:
        r = await client.get(f"{BASE_URL}/v1/account/balance", headers=_auth_headers())
        r.raise_for_status()
        return r.json()


@mcp.tool()
async def generate_video(
    prompt: str,
    model: str = "seedance-2.6-flash",
    resolution: str = "720p",
    duration: int = 5,
    aspect_ratio: str = "16:9",
    images: Optional[list[str]] = None,
    videos: Optional[list[str]] = None,
    audios: Optional[list[str]] = None,
    wait: bool = True,
    output_path: Optional[str] = None,
    poll_interval_seconds: int = 5,
    max_wait_seconds: int = 420,
) -> dict[str, Any]:
    """Submit an AI video generation job to SeedVideoAPI.

    Supports public HTTPS URLs or local file paths (<=20 MB) in images/videos/audios.
    When wait=True, polls until succeeded/failed (auto-refunded on failure) and optionally saves the MP4 to output_path.
    """
    payload: dict[str, Any] = {
        "model": model,
        "prompt": prompt,
        "resolution": resolution,
        "duration": duration,
        "aspect_ratio": aspect_ratio,
    }
    if images:
        payload["images"] = [_normalize_media_item(x) for x in images]
    if videos:
        payload["videos"] = [_normalize_media_item(x) for x in videos]
    if audios:
        payload["audios"] = [_normalize_media_item(x) for x in audios]

    headers = _auth_headers()
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.post(f"{BASE_URL}/v1/videos/generations", headers=headers, json=payload)
        if r.status_code >= 400:
            raise RuntimeError(f"HTTP {r.status_code}: {r.text}")
        created = r.json()

        if not wait:
            return created

        task_id = created["task_id"]
        elapsed = 0
        while elapsed < max_wait_seconds:
            await asyncio.sleep(max(3, poll_interval_seconds))
            elapsed += max(3, poll_interval_seconds)
            pr = await client.get(f"{BASE_URL}/v1/videos/tasks/{task_id}", headers=headers)
            pr.raise_for_status()
            data = pr.json()
            if data.get("status") == "succeeded":
                if output_path and data.get("video_url"):
                    data["saved_path"] = await _download_file(data["video_url"], output_path)
                return data
            if data.get("status") == "failed":
                return data

        return {
            "task_id": task_id,
            "status": "processing",
            "note": f"Still rendering after {max_wait_seconds}s. Call get_video_task(task_id='{task_id}') to finish polling.",
        }


@mcp.tool()
async def get_video_task(task_id: str, output_path: Optional[str] = None) -> dict[str, Any]:
    """Poll status and retrieve downloadable MP4 URL for an existing video task."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        r = await client.get(f"{BASE_URL}/v1/videos/tasks/{task_id}", headers=_auth_headers())
        r.raise_for_status()
        data = r.json()
        if data.get("status") == "succeeded" and output_path and data.get("video_url"):
            data["saved_path"] = await _download_file(data["video_url"], output_path)
        return data


@mcp.tool()
async def generate_4k_image(
    prompt: str,
    aspect_ratio: str = "16:9",
    images: Optional[list[str]] = None,
    wait: bool = True,
    output_path: Optional[str] = None,
    poll_interval_seconds: int = 5,
    max_wait_seconds: int = 180,
) -> dict[str, Any]:
    """Generate a native 4K UHD (3840x2160) PNG using image-2.6-sunburst-4k ($0.013/image).

    Supports up to 6 optional reference images (public HTTPS URLs or local image paths).
    """
    payload: dict[str, Any] = {
        "model": "image-2.6-sunburst-4k",
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
    }
    if images:
        payload["images"] = [_normalize_media_item(x) for x in images]

    headers = _auth_headers()
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.post(f"{BASE_URL}/v1/images/generations", headers=headers, json=payload)
        if r.status_code >= 400:
            raise RuntimeError(f"HTTP {r.status_code}: {r.text}")
        created = r.json()

        if not wait:
            return created

        task_id = created["task_id"]
        elapsed = 0
        while elapsed < max_wait_seconds:
            await asyncio.sleep(max(3, poll_interval_seconds))
            elapsed += max(3, poll_interval_seconds)
            pr = await client.get(f"{BASE_URL}/v1/images/tasks/{task_id}", headers=headers)
            pr.raise_for_status()
            data = pr.json()
            if data.get("status") == "succeeded":
                if output_path and data.get("image_url"):
                    data["saved_path"] = await _download_file(data["image_url"], output_path)
                return data
            if data.get("status") == "failed":
                return data

        return {
            "task_id": task_id,
            "status": "processing",
            "note": f"Still rendering after {max_wait_seconds}s. Call get_image_task(task_id='{task_id}') to finish polling.",
        }


@mcp.tool()
async def get_image_task(task_id: str, output_path: Optional[str] = None) -> dict[str, Any]:
    """Poll status and retrieve downloadable 4K PNG URL for an existing image task."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        r = await client.get(f"{BASE_URL}/v1/images/tasks/{task_id}", headers=_auth_headers())
        r.raise_for_status()
        data = r.json()
        if data.get("status") == "succeeded" and output_path and data.get("image_url"):
            data["saved_path"] = await _download_file(data["image_url"], output_path)
        return data


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
