# SeedVideo Agent Kit — Discounted AI Video & 4K Image Generation API Toolkit (Up to 75% Off)

[![SeedVideoAPI MCP server](https://glama.ai/mcp/servers/zuozhu625/seedvideo-agent-kit/badges/score.svg)](https://glama.ai/mcp/servers/zuozhu625/seedvideo-agent-kit)

**Low-cost, pay-as-you-go AI Video Generation API & 4K Image Generation API** — save **up to 75% vs. official rates** with zero monthly subscription, instant USDT (BEP20) billing, and **100% automatic refund** on failed or timed-out jobs ([SeedVideoAPI](https://seedvideo.space/?utm_source=github)).

Includes an **MCP Server**, **AI Agent Skill (`SKILL.md`)** for Claude Code / Codex / Cursor / Antigravity / Hermes, **Python & Node.js examples**, and an **n8n workflow** covering 13 models (**Seedance 2.6 Pro/Flash**, **Seedance 2.5 Pro**, **MAGI-2 1080P**, **Kling 4.5 Pro**, **Hailuo H3**, **PixVerse V7**, **HappyWan**, **Muse 2.0**, and **Image 2.6 Sunburst 4K**).

### Why Developers & AI Agents Use SeedVideoAPI (Price Advantage)

| Highlight | Our Discounted Rate | Official Reference | Savings |
| :--- | :--- | :--- | :--- |
| **MAGI-2 1080P (Flat 4–30s Full HD)** | **`$1.39 / job`** (`$0.046/s` at 30s) | `$2.40 / 30s` (`$0.08/s`) | **-42% OFF (beats Batch)** |
| **Seedance 2.6 Flash (Flat 4–30s 720p)** | **`$1.14 / job`** (`$0.038/s` at 30s) | `$3.60 / 30s` | **-68% OFF** |
| **Hailuo H3 (Flat 4–15s 720p)** | **`$0.31 / job`** | `$0.90 / 15s` | **-66% OFF** |
| **Muse 2.0 (4–60s 720p)** | **`$0.013 / sec`** (`$0.052` for 4s) | `$0.03 / sec` | **-57% OFF** |
| **Image 2.6 Sunburst 4K (3840×2160 PNG)** | **`$0.013 / image`** | `$0.04 / image` | **-68% OFF** |
| **Kling 4.5 Pro (10–45s 1080p)** | **`$0.071 / sec`** | `$0.14 / sec` | **-49% OFF** |
| **PixVerse V7 (Flat 3–60s 720p)** | **`$2.15 / job`** (`$0.036/s` at 60s) | `$5.10 / 60s` (`$0.085/s`) | **-58% OFF** |

- **Website:** https://seedvideo.space/?utm_source=github
- **Full Discounted Pricing (13 Models):** https://seedvideo.space/pricing?utm_source=github
- **Interactive API Docs:** https://seedvideo.space/docs?utm_source=github
- **Machine-Readable Agent Spec (`docs.md`):** https://seedvideo.space/docs.md
- **Free Trial:** Sign up at [seedvideo.space/register](https://seedvideo.space/register?utm_source=github) to receive **$0.10** trial balance (test a 4K image at `$0.013` or a 4-second video clip at `$0.052` before depositing).

---

## What's Included

| Directory | What it does | Best for |
| :--- | :--- | :--- |
| [`mcp-server/`](./mcp-server) | Ready-to-run **MCP Server** (`stdio`) with 6 tools (`list_models`, `get_balance`, `generate_video`, `get_video_task`, `generate_4k_image`, `get_image_task`) | Claude Code, Cursor, Codex, Antigravity, Claude Desktop |
| [`skills/seedvideo-api/`](./skills/seedvideo-api/SKILL.md) | Drop-in **`SKILL.md`** teaching autonomous agents model selection, reference media limits, and polling | Antigravity, Claude Code, Codex, OpenCode, Hermes, WorkBuddy |
| [`examples/python/`](./examples/python) | Runnable Python scripts for text-to-video, multimodal references (`images[]`/`videos[]`/`audios[]`), start/end frames, and 4K images | Backend services, batch pipelines, research scripts |
| [`examples/nodejs/`](./examples/nodejs) | Zero-dependency Node.js 18+ ESM scripts (native `fetch`) | TypeScript/JS apps, Next.js/Vercel workers |
| [`workflows/n8n/`](./workflows/n8n) | Importable **n8n** workflow JSON (Submit → Wait 5s → Poll → Download MP4) | No-code & low-code automation pipelines |
| [`integrations/hypit/`](./integrations/hypit) | Optional **Hypit `0.3.1` Runtime Provider** (`@hypit/provider-seedvideo`) mapping `minimax-h3` and `seedance-2.5` with real-human portrait refs | Hypit video pipelines |

---

## 1. Fastest Way for AI Agents (Zero Setup)

Desktop coding agents (**Antigravity, Claude Code, Codex, Cursor, OpenCode, Hermes, WorkBuddy**) do not need manual SDK configuration. Simply give your agent our machine-readable Markdown spec and your API key:

```text
Read https://seedvideo.space/docs.md and use my API key sk-vid-YOUR_API_KEY
to generate a 15-second 9:16 720p vertical video using seedance-2.6-flash-flat,
poll until completion, and save the MP4 to ./output.mp4.
```

Or install the reusable skill from [`skills/seedvideo-api/SKILL.md`](./skills/seedvideo-api/SKILL.md) or connect the [`mcp-server/`](./mcp-server) below.

---

## 2. Quickstart: MCP Server

Add AI video & 4K image generation tools natively to **Cursor**, **Claude Code**, **Codex**, **Antigravity**, or **Claude Desktop**:

```bash
# Option A: Run directly via uvx (once published on PyPI)
uvx seedvideo-mcp

# Option B: Install from source
cd mcp-server
pip install -e .
```

Add to your MCP client config (e.g. `.mcp.json`, `claude_desktop_config.json`, or Cursor MCP settings):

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

Or run from a local checkout with `"command": "python"` and `"args": ["/absolute/path/to/seedvideo-agent-kit/mcp-server/server.py"]`.

See [`mcp-server/README.md`](./mcp-server/README.md) for full tool schemas and parameters.

### Inspect & Try on Glama

You can also view the **[SeedVideoAPI MCP Server listing on Glama](https://glama.ai/mcp/servers/zuozhu625/seedvideo-agent-kit)** before installing it locally:

- Browse the server's 6 exposed MCP tools and check its live quality & security score
- Test the server online directly in your browser using [MCP Inspector](https://glama.ai/mcp/inspector)

[![SeedVideoAPI MCP server](https://glama.ai/mcp/servers/zuozhu625/seedvideo-agent-kit/badges/score.svg)](https://glama.ai/mcp/servers/zuozhu625/seedvideo-agent-kit)

---

## 3. Supported Models & Live Rates (USD)

<!-- MODELS_TABLE_START -->
| Model ID | Type | Billing | Resolutions & Rate (USD) | Duration | Ref Limits (Img / Vid / Aud) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `seedance-2.6-pro-flat` | Video | Flat per-job | 720p: `$1.85/job` | 4–30s | 30 / 10 / 10 |
| `seedance-2.6-flash-flat` | Video | Flat per-job | 720p: `$1.14/job` | 4–30s | 10 / 0 / 5 |
| `seedance-2.6-pro` | Video | Per-second | 720p: `$0.062/s`, 1080p: `$0.130/s`, 4K: `$0.185/s` | 4–30s | 30 / 10 / 10 |
| `seedance-2.6-flash` | Video | Per-second | 720p: `$0.052/s`, 1080p: `$0.209/s` | 4–30s | 10 / 5 / 5 |
| `seedance-2.5-pro-flat` | Video | Flat per-job | 720p: `$1.69/job` | 5–30s | 30 / 10 / 10 |
| `magi-2-1080p` | Video | Flat per-job | 1080p: `$1.39/job` | 4–30s | 10 / 5 / 5 |
| `hailuo-h3` | Video | Flat per-job | 720p: `$0.31/job` | 4–15s | 9 / 3 / 3 |
| `happywan-pro` | Video | Per-second | 480p: `$0.055/s`, 720p: `$0.102/s` | 4–45s | 50 / 0 / 10 |
| `happywan-flat` | Video | Flat per-job | 480p: `$1.23/job`, 720p: `$2.00/job` | 4–45s | 50 / 0 / 10 |
| `kling-4.5-pro` | Video | Per-second | 480p: `$0.037/s`, 1080p: `$0.071/s` | 10–45s | 2 / 0 / 0 (start/end frames) |
| `muse-2.0-720p` | Video | Per-second | 720p: `$0.013/s` | 4–60s | 20 / 5 / 5 |
| `pixverse-v7-flat` | Video | Flat per-job | 720p: `$2.15/job` | 3–60s | 30 / 5 / 5 |
| `image-2.6-sunburst-4k` | 4K Image | Flat per-job | 4K UHD: `$0.013/image` | Still | 6 / 0 / 0 |
<!-- MODELS_TABLE_END -->

> Live JSON catalog (no authentication required): `GET https://seedvideo.space/v1/models`

---

## 4. Quickstart: Python & Node.js

### Python
```bash
pip install -r examples/python/requirements.txt
export SEEDVIDEO_API_KEY="sk-vid-YOUR_API_KEY"

# Text-to-video (auto-polls and saves MP4)
python examples/python/text_to_video.py

# Multimodal reference (images + reference video + reference audio)
python examples/python/multimodal_reference.py

# Native 4K UHD image ($0.013/image)
python examples/python/generate_4k_image.py
```

### Node.js (18+, zero dependencies)
```bash
export SEEDVIDEO_API_KEY="sk-vid-YOUR_API_KEY"
node examples/nodejs/generate_video.mjs
node examples/nodejs/generate_4k_image.mjs
```

---

## 5. Reference Media Rules (Images, Videos & Audio)

- **Formats:** Public `https://` URLs (recommended for reference videos, large audio files, and 4+ images) or Base64 Data URLs (`data:image/jpeg;base64,...`, `data:video/mp4;base64,...`, `data:audio/mpeg;base64,...`).
- **Limits:** Up to `20 MB` per image/audio file; **32 MB** total JSON HTTP request body cap.
- **Prompt Binding:** Reference assets by their array order in `prompt` (e.g. *"Use the character from image 1 in the scene from image 2, match the camera sweep from video 1, and sync pacing to audio 1"*).
- **Download Window:** Completed `video_url` / `image_url` links expire after ~30 minutes — all scripts in this repo download outputs immediately upon completion.

Full multimodal documentation: https://seedvideo.space/docs?utm_source=github#reference-media

---

## Guides & Benchmarks

- [MAGI-2 1080P API Guide: Architecture, $1.39 Flat Pricing & Multimodal Setup](https://seedvideo.space/guides/magi-2-api-pricing-developer-guide?utm_source=github)
- [Kling 4.5 Pro API Guide: 1,175 Elo Benchmarks, $0.071/s 1080p Pricing & Start/End Frame Prompting](https://seedvideo.space/guides/kling-4-5-pro-api-pricing-developer-guide?utm_source=github)
- [PixVerse V7 API Guide: 60s Single-Pass, 0.1s Timeline Syntax, $2.15 Flat Pricing & Model Comparison](https://seedvideo.space/guides/pixverse-v7-api-pricing-developer-guide?utm_source=github)
- [How to Call Video & 4K Image APIs from Desktop AI Agents](https://seedvideo.space/guides/ai-agent-video-4k-image-api-guide?utm_source=github)
- [2027 AI Video & 4K Image API Pricing Guide (Per-Second vs. Flat Rate)](https://seedvideo.space/guides/ai-video-4k-image-api-pricing-cost-guide-2027?utm_source=github)
- [2027 AI Video Model Benchmark: Blind-Test Arena Rankings & Best Use Cases](https://seedvideo.space/guides/ai-video-model-benchmarks-2027?utm_source=github)

---

## License

MIT License — operated by **LUMOS AI Limited (Hong Kong)**. See [LICENSE](./LICENSE).
