// Zero-dependency Node.js 18+ native 4K UHD image example ($0.013/image)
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

const createRes = await fetch(`${BASE_URL}/v1/images/generations`, {
  method: "POST",
  headers,
  body: JSON.stringify({
    model: "image-2.6-sunburst-4k",
    prompt: "Editorial architectural photo of a concrete pavilion overlooking calm sea at blue hour, 4K",
    aspect_ratio: "16:9",
    images: [],
  }),
});
if (!createRes.ok) throw new Error(await createRes.text());
const { task_id } = await createRes.json();
console.log(`Submitted ${task_id} ($0.013)`);

while (true) {
  await new Promise((r) => setTimeout(r, 5000));
  const task = await (await fetch(`${BASE_URL}/v1/images/tasks/${task_id}`, { headers })).json();
  console.log(`  status=${task.status}`);
  if (task.status === "succeeded") {
    const png = await fetch(task.image_url);
    const buf = Buffer.from(await png.arrayBuffer());
    await writeFile("output_4k.png", buf);
    console.log(`Saved output_4k.png (${buf.length} bytes)`);
    break;
  }
  if (task.status === "failed") {
    throw new Error(`Failed (refunded=${task.refunded}): ${task.error_message}`);
  }
}
