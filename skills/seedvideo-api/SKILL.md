---
name: seedvideo-api
description: Generate AI videos (Seedance 2.6, Seedance 2.5, MAGI-2 1080P, Kling 4.5, Hailuo H3, PixVerse V7, HappyWan, Muse 2.0) and native 4K UHD images (Image 2.6 Sunburst 4K) via the SeedVideoAPI unified REST gateway (https://seedvideo.space). Use whenever the user asks to generate, animate, or batch-render AI videos or 4K images using their SeedVideoAPI key.
---

# SeedVideoAPI Agent Skill

Use this skill to call all 13 AI video and 4K image generation models at `https://seedvideo.space` with exact parameter validation, reference media handling, and automatic file download.

## 1. Authentication & Live Spec

- **Base URL:** `https://seedvideo.space`
- **Auth Header:** `Authorization: Bearer <SEEDVIDEO_API_KEY>` (prefix `sk-vid-...`, read from `SEEDVIDEO_API_KEY` env var or user-provided key — never log or commit keys).
- **Live Machine Spec:** Always fetch `GET https://seedvideo.space/docs.md` or `GET https://seedvideo.space/v1/models` if you need to double-check current pricing or limits.

## 2. Intent-to-Model Selection Rules

Pick the optimal model automatically from the user's plain-language request:

- **Native 4K static image / hero banner / thumbnail / video keyframe:**
  - `image-2.6-sunburst-4k` → `POST /v1/images/generations` (`$0.013`/image, omit `duration`, up to 6 reference images).
- **Ultra-low-cost smoke test (fits inside `$0.10` trial) or 4–60s budget draft:**
  - `muse-2.0-720p` (`$0.013/s`, 4s = `$0.052`, up to 60s, 20 img / 5 vid / 5 aud).
- **Low-cost 4–15s 720p HD clip (social / product animation):**
  - `hailuo-h3` (`$0.31` flat per job, 4–15s, 9 img / 3 vid / 3 aud).
- **Short 4–21s 720p fast clip with video/audio reference:**
  - `seedance-2.6-flash` (`$0.052/s` 720p, `$0.209/s` 1080p, 10 img / 5 vid / 5 aud).
- **22–30s vertical/widescreen clip at lowest cost (TikTok / Reels / Shorts):**
  - `seedance-2.6-flash-flat` (`$1.14` flat per job, 720p, 4–30s, 10 img / 0 vid / 5 aud).
- **16–30s Full HD `1080p` clip at one flat price (best value 1080p multimodal):**
  - `magi-2-1080p` (`$1.39` flat, 1080p, 4–30s, 10 img / 5 vid / 5 aud).
- **16–30s multi-reference cinema clip (up to 30 images, 10 videos, 10 audios):**
  - `seedance-2.6-pro-flat` (`$1.85` flat, 720p, 4–30s) or `seedance-2.5-pro-flat` (`$1.69` flat, 5–30s).
- **Short 4–15s `1080p` or `4K` cinema video:**
  - `seedance-2.6-pro` (`$0.062/s` 720p, `$0.130/s` 1080p, `$0.185/s` 4K, 30 img / 10 vid / 10 aud).
- **10–45s smooth `1080p` motion or start-to-end frame morph:**
  - `kling-4.5-pro` (`$0.071/s` 1080p, `$0.037/s` 480p, 10–45s, 0–2 images only; aspect ratio follows `images[0]`; no video/audio refs).
- **30–60s continuous long-form 720p with heavy multimodal references:**
  - `pixverse-v7-flat` (`$2.15` flat, 3–60s, 30 img / 5 vid / 5 aud).
- **Up to 50 reference images (4–45s):**
  - `happywan-pro` (per-second) or `happywan-flat` (`$1.23` 480p / `$2.00` 720p flat; no video refs).

## 3. Aspect Ratio Mapping

- TikTok / Reels / YouTube Shorts / vertical mobile ad → `"9:16"`
- YouTube landscape / website hero / desktop cinema → `"16:9"`
- Instagram feed / avatar / product square → `"1:1"`
- Editorial portrait → `"3:4"` | Classic slide → `"4:3"` | Ultrawide banner → `"21:9"`

## 4. Reference Media Rules

- **Images (`image_url` / `images[]`):** Public `https://` URLs or `data:image/jpeg;base64,...` (`png`/`webp`). If both `image_url` and `images[]` are passed, `image_url` becomes image 1.
- **Videos (`videos[]`) & Audios (`audios[]`):** Prefer public `https://` URLs (`.mp4`/`.mov`/`.mp3`/`.wav`). Keep total JSON HTTP body strictly under **32 MB** (avoid Base64 for videos >18 MB).
- **Never pass `videos[]` to models with `max_videos == 0`** (`seedance-2.6-flash-flat`, `happywan-pro`, `happywan-flat`, `kling-4.5-pro`) — HTTP `400` will be returned.
- **Prompt Binding:** Explicitly reference assets by index in `prompt` (e.g. `"Use the subject from image 1 in the setting from image 2, follow camera motion in video 1, and sync rhythm to audio 1"`).

## 5. Execution & Download Loop

1. *(Optional)* Check balance via `GET /v1/account/balance` before batch jobs and state estimated USD cost.
2. Submit async task:
   - Video: `POST /v1/videos/generations` → `202 Accepted` (`task_id`: `vid_...`)
   - 4K Image: `POST /v1/images/generations` → `202 Accepted` (`task_id`: `img_...`)
3. Poll every **5 seconds** (`GET /v1/videos/tasks/{task_id}` or `GET /v1/images/tasks/{task_id}`) while `status` is `"queued"` or `"processing"`.
4. Stop on `"succeeded"` or `"failed"`:
   - On `"succeeded"`: **download `video_url` / `image_url` to local disk immediately** (signed URLs expire in ~30 minutes) and report saved path + `actual_cost_usd`.
   - On `"failed"`: verify `refunded: true` (100% auto-refunded) and report `error_code` / `error_message`.
