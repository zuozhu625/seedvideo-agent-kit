# SeedVideoAPI MCP Server

Model Context Protocol (`stdio`) server for generating AI videos (Seedance 2.6, Seedance 2.5, Kling 4.5, Hailuo H3, PixVerse V7, HappyWan, Muse 2.0) and native 4K UHD images (`image-2.6-sunburst-4k`) via [SeedVideoAPI](https://seedvideo.space/?utm_source=github).

## Install

```bash
pip install -e .
```

## Configure in Claude Code / Cursor / Codex / Antigravity / Claude Desktop

```json
{
  "mcpServers": {
    "seedvideo": {
      "command": "python",
      "args": ["/absolute/path/to/seedvideo-agent-kit/mcp-server/server.py"],
      "env": {
        "SEEDVIDEO_API_KEY": "sk-vid-YOUR_API_KEY"
      }
    }
  }
}
```

Get your API key at https://seedvideo.space/dashboard?utm_source=github ($0.10 free trial credit on registration).

## Exposed Tools

| Tool | Description |
| :--- | :--- |
| `list_models` | Fetch live catalog of all 12 models, pricing, resolutions, durations, and reference limits |
| `get_balance` | Query available & frozen USD balance and per-key RPM limit |
| `generate_video` | Submit an async video job (`images`, `videos`, `audios` supported), optionally wait and save `.mp4` locally |
| `get_video_task` | Poll an existing video task and optionally download the finished `.mp4` |
| `generate_4k_image` | Generate a native 4K PNG (`$0.013`/image, up to 6 reference images), optionally wait and save locally |
| `get_image_task` | Poll an existing 4K image task and optionally download the finished `.png` |
