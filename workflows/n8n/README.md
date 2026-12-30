# n8n Workflow Template for SeedVideoAPI

Import [`seedvideo-video-workflow.json`](./seedvideo-video-workflow.json) directly into n8n to automate AI video generation:

1. In n8n, open **Workflows → Import from File** and select `seedvideo-video-workflow.json`.
2. In the **Submit Video Task** and **Poll Task Status** HTTP Request nodes, replace `sk-vid-YOUR_API_KEY` with your SeedVideoAPI key from https://seedvideo.space/dashboard?utm_source=github.
3. Click **Execute Workflow** — n8n submits the job, waits 5 seconds in a loop until `status === "succeeded"`, and downloads the finished MP4 binary ready for S3, Google Drive, Telegram, or YouTube upload.
