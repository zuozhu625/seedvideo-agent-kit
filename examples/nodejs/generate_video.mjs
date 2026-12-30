// Zero-dependency Node.js 18+ video generation example for SeedVideoAPI
import { writeFile } from "node:fs/promises";

const BASE_URL = (process.env.SEEDVIDEO_BASE_URL || "https://seedvideo.space").replace(/\/$/, "");
const API_KEY = (process.env.SEEDVIDEO_API_KEY || "").trim();
if (!API_KEY) {
  console.error("Set SEEDVIDEO_API_KEY=sk-vid-... first");
  process.exit(1);
}

const headers = {
  Authorization: `Bearer ${API_KEY}`,
  "Content-Type": "application/json",
};

const createRes = await fetch(`${BASE_URL}/v1/videos/generations`, {
  method: "POST",
  headers,
  body: JSON.stringify({
    model: "seedance-2.6-flash",
    prompt: "Slow dolly shot through a lantern-lit Kyoto alley after rain, subtle reflections, 35mm cinema",
    resolution: "720p",
    duration: 5,
    aspect_ratio: "16:9",
  }),
});
if (!createRes.ok) throw new Error(await createRes.text());
const { task_id, estimated_cost_usd } = await createRes.json();
console.log(`Submitted ${task_id} (estimated $${estimated_cost_usd})`);

while (true) {
  await new Promise((r) => setTimeout(r, 5000));
  const pollRes = await fetch(`${BASE_URL}/v1/videos/tasks/${task_id}`, { headers });
  const task = await pollRes.json();
  console.log(`  status=${task.status}`);
  if (task.status === "succeeded") {
    const mp4 = await fetch(task.video_url);
    const buf = Buffer.from(await mp4.arrayBuffer());
    await writeFile("output_video.mp4", buf);
    console.log(`Saved output_video.mp4 (${buf.length} bytes, cost $${task.actual_cost_usd})`);
    break;
  }
  if (task.status === "failed") {
    throw new Error(`Failed (refunded=${task.refunded}): ${task.error_message}`);
  }
}
