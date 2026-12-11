# VirtuFit deployment guide

This guide deploys the existing React application to Vercel, the optional Express transfer service to Render, and the configured AI service to a GPU host. The project currently has an important AI hosting prerequisite: `backend/main.py` delegates generation to a separately hosted job API through `VIRTUFIT_AI_URL`. The repository does not contain a deployable VITON implementation. The notebook contains CLOAK/Leffa experiments, but those experiments are not wired into the FastAPI application. The GPU worker must therefore be supplied and must preserve the request/status/result contract described below before real generations can run.

## 1. Prepare GitHub

From the repository root, inspect the changes and commit them:

```sh
git status
git add Front-end/Virtufit backend/main.py backend/ai_service.py
git commit -m "Prepare VirtuFit for production deployment"
git push origin main
```

Pushing is your step; no changes have been pushed. Check that `.env`, model weights, generated images, and personal photos are not staged. The root `.gitignore` excludes environment files and common checkpoint formats. Never add private API keys to `VITE_*` variables because Vite embeds those values in browser code.

## 2. Deploy the frontend on Vercel

1. In Vercel, choose **Add New → Project** and import the GitHub repository.
2. Set **Root Directory** to `Front-end/Virtufit`.
3. Use these settings:

   - Framework Preset: **Vite**
   - Install Command: `npm install`
   - Build Command: `npm run build`
   - Output Directory: `dist`

4. Add `VITE_API_URL` with the public FastAPI API base URL, for example `https://your-api.example.com`. Use the origin only; do not append `/api/v1`.
5. For QR photo transfer between different devices, add `VITE_TRANSFER_API_URL` with the Render service origin, for example `https://your-transfer.example.com`. If you do not deploy Express, only same-browser transfer fallbacks work; cross-device relay is unavailable.
6. Deploy. Open the Vercel URL, refresh the page, and confirm that the home page, studio, inventory, and saved looks load.

`vercel.json` sends application routes to `index.html`. Vite serves generated assets from `dist`.

## 3. Deploy Express on Render (phone transfer feature)

The Express server is needed for phone-to-computer photo transfer across devices. The browser's local storage and BroadcastChannel alternatives still work in one browser without Render.

1. Create a **Web Service** in Render and connect the same GitHub repository.
2. Set **Root Directory** to `Front-end/Virtufit`.
3. Set **Build Command** to `npm install && npm run build` and **Start Command** to `npm start`.
4. Add environment variable `FRONTEND_ORIGIN` with the exact Vercel origin, such as `https://your-app.vercel.app` (no trailing slash). Add any Vercel preview origins you intend to use as comma-separated values.
5. Render sets `PORT`; the server binds to that port on `0.0.0.0`. Check `https://your-service.onrender.com/health` for a JSON healthy response.
6. Set the Vercel variable `VITE_TRANSFER_API_URL` to the Render service origin, then redeploy Vercel.

The transfer `Map` is short-lived (15 minutes), in-memory, and single-instance. That is acceptable for an MVP: transfers are small and intentionally temporary. A server restart loses pending transfers, and multiple instances do not share them. If that becomes a reliability requirement, use Redis with TTL or private object storage and an expiring key; do not make uploaded personal photos publicly readable. `/virtufit.zip` is retained, but the archive is not present in this repository (and ZIP files are ignored), so it returns 404 until you deliberately provide the file to the server.

The current account screen is browser-only: its sign-in form and Google button do not authenticate with a server. The AI upload API is also public. Before opening this service to unrestricted users or paying for GPU traffic, add server-side authentication and rate limits (and keep the GPU worker private or require a server-only credential). CORS controls which websites can read responses; it does not stop direct API calls.

## 4. Host the AI service on a GPU

The current Python API is a job/status/result adapter. It accepts and validates the two images, creates its own job ID, then calls the GPU worker configured by `VIRTUFIT_AI_URL`. The worker endpoint must accept `POST /try-on` with multipart fields `person_image`, `clothing_image`, and `category`; return JSON containing a non-empty `job_id`; expose `GET /jobs/{job_id}` with `status` values `queued`, `running`, `completed`, or `failed`; and expose `GET /jobs/{job_id}/result` returning image bytes. This is the upstream contract implemented by `backend/ai_service.py`.

**Suggested provider: RunPod GPU Pod.** A Pod suits the existing long-running HTTP worker contract and lets you attach persistent storage for large checkpoints. The notebook records model artifacts measured in multiple gigabytes and a successful experiment on Tesla T4 GPUs; start with a GPU with at least 16 GB VRAM and persistent disk sized for all checkpoints plus cache, then raise that after measuring the actual chosen model. This is an estimate from the notebook experiment, not a verified requirement for an integrated VITON service. RunPod documents GPU Pods and public HTTP services in its [FastAPI GPU deployment guide](https://www.runpod.io/articles/guides/deploy-fastapi-applications-gpu-cloud) and [GPU Pod networking guide](https://docs.runpod.io/pods/configuration/expose-ports). Modal is another option when you have adapted the worker for its serverless execution model; its [server documentation](https://modal.com/docs/guide/servers) describes HTTP services and GPU-backed containers.

Steps once a compatible worker is available:

1. Create a GPU Pod and attach persistent storage for checkpoints and downloaded model code.
2. Install that worker's pinned Python dependencies and model weights on the attached volume. Do not put multi-gigabyte weights in Git.
3. Start the worker on `0.0.0.0` and the provider's exposed HTTP port. Configure its endpoints and health check according to its own implementation.
4. Confirm its three job routes work from outside the Pod. Enable authentication between the public API and the worker if the host supports it; keep worker credentials server-side.
5. Deploy `backend/` as the public FastAPI API on a Python host that can reach the GPU worker (a GPU Pod can host both services if you package them together). Install `backend/requirements.txt` and start it with:

   ```sh
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```

   Set the service working directory to `backend`.

6. Set FastAPI environment variables:

   - `VIRTUFIT_AI_URL`: full worker submission URL ending in `/try-on`.
   - `CORS_ALLOWED_ORIGINS`: exact Vercel origin(s), comma-separated, e.g. `https://your-app.vercel.app,http://localhost:5173`.
   - `PORT`: assigned automatically by most hosts.

7. Check `https://your-api.example.com/api/v1/health` and `https://your-api.example.com/health`. Set Vercel's `VITE_API_URL` to `https://your-api.example.com`, then redeploy the frontend.

Do not deploy the current API and expect it to run VITON by itself: it imports no PyTorch model and has no model weights. The checked-in notebook's CLOAK/Leffa experiment is a separate model path, not the requested VITON backend. Integrating that experiment would change the AI methodology, so it has not been substituted for VITON.

## 5. Test the complete deployed workflow

1. Open the Vercel app and the studio.
2. Upload a person photo and a clothing photo (JPEG, PNG, or WebP, each at most 15 MB).
3. Select **Try on with AI**. The browser sends multipart form data to `POST /api/v1/try-on` without setting the multipart Content-Type itself.
4. The API returns `job_id`; the page checks `GET /api/v1/jobs/{job_id}` every two seconds.
5. When status is `completed`, the page fetches `GET /api/v1/jobs/{job_id}/result` as an image blob and displays it. Failed jobs display an error and the button becomes available to retry.
6. To check phone transfers, open the QR link on a different device and send a photo. Confirm that `VITE_TRANSFER_API_URL` and Render's `FRONTEND_ORIGIN` match the deployed domains.

## Local development

Frontend with Express and Vite middleware:

```sh
cd Front-end/Virtufit
npm install
npm run dev
```

Open `http://localhost:3000`. To run the frontend alone using Vite, run `npm run dev:frontend` (port 5173); add `VITE_API_URL=http://localhost:8000` to `.env` first if calling the local FastAPI API.

Run the production Express build locally:

```sh
npm run build
npm start
```

Run the FastAPI adapter from the repository root in another terminal:

```sh
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Set `VITE_API_URL=http://localhost:8000` in `.env` when running the Vite app. The API will report generation as failed until a compatible worker is set in `VIRTUFIT_AI_URL`.

## Troubleshooting

- **CORS error:** set `CORS_ALLOWED_ORIGINS` on FastAPI and `FRONTEND_ORIGIN` on Express to the exact browser origin, including `https://` and excluding a trailing slash. Redeploy after changing host variables.
- **404 on an API route:** verify `VITE_API_URL` is only the backend origin, that the required API service is running, and that the path is exactly `/api/v1/...`.
- **500/502/503 response:** inspect FastAPI and worker logs. 503 usually means the worker URL is missing, unreachable, or timed out; 502 usually means the worker returned an error or an invalid result.
- **Image upload rejected:** use JPEG, PNG, or WebP, keep each image at or below 15 MB, and make sure its bytes match the file format.
- **Polling does not finish:** inspect the worker's job status. Its API must use one of the documented statuses and eventually return `completed` or `failed`. The browser stops after 15 minutes.
- **Result image missing:** confirm the worker result route returns non-empty image bytes with an `image/*` Content-Type, and check the API logs for its result-fetch error.
- **Invalid backend URL:** set `VITE_API_URL` to the API origin (no path), rebuild/redeploy, and check for accidental spaces or a stale Vercel deployment.
- **Vercel build failure:** confirm the root directory is `Front-end/Virtufit`, Node is 22.12 or newer, and the output directory is `dist`.
- **Render startup failure:** check the root directory, `npm install && npm run build`, `npm start`, Node version, and Render logs. The server reads the assigned `PORT`.
- **GPU out-of-memory:** use a larger VRAM GPU, reduce inference batch/resolution/steps only if supported by the selected model, and make sure only one generation uses the GPU at a time.
- **Model load failure:** check worker logs, checkpoint paths, persistent-volume mounts, available disk, model code revision, and pinned Python/PyTorch/CUDA compatibility.

## What must still be supplied

- A real GPU worker implementing the upstream try-on job API and the intended VITON methodology (or an explicit decision to integrate the notebook's different model).
- Hosting accounts and deployment environment variables listed above.
- The optional `virtufit.zip` file if the download route is expected to return an archive.
