
import asyncio
import time
import uuid
from io import BytesIO

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

from PIL import Image, UnidentifiedImageError

from ai_service import (
    AIServiceError,
    generate_try_on,
    get_ai_service_url,
)


app = FastAPI(
    title="VirtuFit API",
    description="Virtual Try-On Backend with Automatic Garment Detection",
    version="2.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

ALLOWED_CONTENT_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
}

MAX_IMAGE_SIZE = 15 * 1024 * 1024
MAX_ACTIVE_JOBS = 3
MAX_STORED_JOBS = 30

STEPS = 40
SEED = 42

jobs = {}


def validate_image(image_bytes: bytes, field_name: str) -> None:
    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail=f"{field_name} must not be empty.",
        )

    if len(image_bytes) > MAX_IMAGE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"{field_name} exceeds the 15 MB limit.",
        )

    try:
        with Image.open(BytesIO(image_bytes)) as image:
            if image.format not in {"JPEG", "PNG", "WEBP"}:
                raise HTTPException(
                    status_code=400,
                    detail=f"{field_name} must be JPEG, PNG, or WebP.",
                )

            image.verify()

    except HTTPException:
        raise

    except (UnidentifiedImageError, OSError, ValueError):
        raise HTTPException(
            status_code=400,
            detail=f"{field_name} is not a valid image.",
        )


def validate_upload(upload: UploadFile, field_name: str) -> None:
    if upload.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"{field_name} must be JPEG, PNG, or WebP.",
        )


def cleanup_old_jobs():
    finished_jobs = [
        job_id
        for job_id, job in jobs.items()
        if job["status"] in ("completed", "failed")
    ]

    while len(jobs) >= MAX_STORED_JOBS and finished_jobs:
        old_job_id = finished_jobs.pop(0)
        jobs.pop(old_job_id, None)


async def process_job(
    job_id: str,
    person_bytes: bytes,
    person_filename: str,
    person_content_type: str,
    clothing_bytes: bytes,
    clothing_filename: str,
    clothing_content_type: str,
):
    jobs[job_id]["status"] = "processing"

    try:
        result_bytes, result_content_type = await generate_try_on(
            person_image=person_bytes,
            person_filename=person_filename,
            person_content_type=person_content_type,
            clothing_image=clothing_bytes,
            clothing_filename=clothing_filename,
            clothing_content_type=clothing_content_type,
            category="auto",
            steps=STEPS,
            seed=SEED,
        )

        jobs[job_id]["result"] = result_bytes
        jobs[job_id]["content_type"] = result_content_type
        jobs[job_id]["status"] = "completed"

    except AIServiceError as exc:
        jobs[job_id]["error"] = str(exc)
        jobs[job_id]["status"] = "failed"

    except Exception as exc:
        jobs[job_id]["error"] = str(exc)
        jobs[job_id]["status"] = "failed"


@app.get("/")
def home():
    return {
        "message": "VirtuFit API is running",
        "status": "success",
        "version": "2.1.0",
        "ai_engine": "CLOAK / Leffa",
        "garment_detection": "automatic",
        "processing": "background jobs",
    }


@app.get("/health")
def health_check():
    try:
        get_ai_service_url()
        ai_configured = True
    except AIServiceError:
        ai_configured = False

    return {
        "status": "healthy",
        "service": "VirtuFit API",
        "version": "2.1.0",
        "ai_service_configured": ai_configured,
        "garment_detection": "automatic",
        "steps": STEPS,
        "seed": SEED,
    }


@app.post("/api/v1/try-on", status_code=202)
async def try_on(
    person_image: UploadFile = File(...),
    clothing_image: UploadFile = File(...),
):
    validate_upload(person_image, "Person image")
    validate_upload(clothing_image, "Clothing image")

    person_bytes = await person_image.read(MAX_IMAGE_SIZE + 1)
    clothing_bytes = await clothing_image.read(MAX_IMAGE_SIZE + 1)

    validate_image(person_bytes, "Person image")
    validate_image(clothing_bytes, "Clothing image")

    active_jobs = sum(
        1
        for job in jobs.values()
        if job["status"] in ("queued", "processing")
    )

    if active_jobs >= MAX_ACTIVE_JOBS:
        raise HTTPException(
            status_code=429,
            detail="Too many active try-on requests. Please try again later.",
        )

    cleanup_old_jobs()

    if len(jobs) >= MAX_STORED_JOBS:
        raise HTTPException(
            status_code=503,
            detail="The job storage is full. Please try again later.",
        )

    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "status": "queued",
        "created_at": time.time(),
        "result": None,
        "content_type": None,
        "error": None,
    }

    asyncio.create_task(
        process_job(
            job_id=job_id,
            person_bytes=person_bytes,
            person_filename=person_image.filename or "person.jpg",
            person_content_type=person_image.content_type,
            clothing_bytes=clothing_bytes,
            clothing_filename=clothing_image.filename or "clothing.jpg",
            clothing_content_type=clothing_image.content_type,
        )
    )

    return {
        "job_id": job_id,
        "status": "queued",
        "status_url": f"/api/v1/jobs/{job_id}",
        "result_url": f"/api/v1/jobs/{job_id}/result",
    }


@app.get("/api/v1/jobs/{job_id}")
def get_job_status(job_id: str):
    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found or expired.",
        )

    return {
        "job_id": job_id,
        "status": job["status"],
        "error": job["error"],
    }


@app.get("/api/v1/jobs/{job_id}/result")
def get_job_result(job_id: str):
    job = jobs.get(job_id)

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found or expired.",
        )

    if job["status"] == "failed":
        raise HTTPException(
            status_code=500,
            detail=job["error"] or "Try-on generation failed.",
        )

    if job["status"] != "completed":
        raise HTTPException(
            status_code=409,
            detail=f"Job is still {job['status']}.",
        )

    return Response(
        content=job["result"],
        media_type=job["content_type"],
        headers={
            "Content-Disposition": 'inline; filename="virtufit-result.png"',
            "Cache-Control": "no-store",
        },
    )


@app.get("/api/v1/health")
def api_health_check():
    return health_check()
