# SeedVideoAPI MCP Server (`seedvideo-mcp`)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-zuozhu625-seedvideo-agent-kit-664989d4/badge.svg)](https://www.tensorblock.co/mcp/servers/github-zuozhu625-seedvideo-agent-kit-664989d4)


<!-- mcp-name: io.github.zuozhu625/seedvideo-mcp -->

Model Context Protocol (`stdio`) server for discounted pay-as-you-go AI video generation (**Seedance 2.6 Pro/Flash**, **Seedance 2.5**, **MAGI-2 1080P**, **Kling 4.5 Pro**, **Hailuo H3**, **PixVerse V7**, **HappyWan**, **Muse 2.0**) and native 4K UHD images (`image-2.6-sunburst-4k`) via [SeedVideoAPI](https://seedvideo.space/?utm_source=pypi_mcp) — up to 42%–68% off official API pricing, USDT (BEP20) billing, and 100% automatic refunds on failed jobs.

## Quick Start (`uvx` or `pip`)

Run directly without cloning once published to PyPI:

```bash
uvx seedvideo-mcp
```

Or install via `pip`:

```bash
pip install seedvideo-mcp
```

Or install locally from source:

```bash
git clone https://github.com/zuozhu625/seedvideo-agent-kit.git
cd seedvideo-agent-kit/mcp-server
pip install -e .
```

## Configure in Claude Code / Cursor / Codex / Antigravity / Claude Desktop

```json
{
  "mcpServers": {
    "seedvideo": {
      "command": "uvx",
      "args": ["seedvideo-mcp"],
      "env": {
        "SEEDVIDEO_API_KEY": "sk-vid-YOUR_API_KEY"
      }
    }
  }
}
```

Get your API key at https://seedvideo.space/dashboard?utm_source=pypi_mcp (`$0.10` free trial credit on registration).

## Exposed Tools (6 Tools)

| Tool | Description |
| :--- | :--- |
| `list_models` | Fetch live catalog of all 13 models, pricing, resolutions, durations, and reference limits |
| `get_balance` | Query available & frozen USD balance and per-key RPM limit |
| `generate_video` | Submit an async video job (`images`, `videos`, `audios` supported), optionally wait and save `.mp4` locally |
| `get_video_task` | Poll an existing video task and optionally download the finished `.mp4` |
| `generate_4k_image` | Generate a native 4K PNG (`$0.013`/image, up to 6 reference images), optionally wait and save locally |
| `get_image_task` | Poll an existing 4K image task and optionally download the finished `.png` |
