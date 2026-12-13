
import asyncio
import os
import httpx


class AIServiceError(Exception):
    """Raised when the AI service cannot process a try-on request."""


def get_ai_service_url() -> str:
    url = os.getenv("VIRTUFIT_AI_URL", "").strip()

    if not url:
        raise AIServiceError(
            "AI service URL is not configured. Set VIRTUFIT_AI_URL."
        )

    if not url.startswith(("http://", "https://")):
        raise AIServiceError(
            "VIRTUFIT_AI_URL must start with http:// or https://."
        )

    return url.rstrip("/")


async def generate_try_on(
    person_image: bytes,
    person_filename: str,
    person_content_type: str,
    clothing_image: bytes,
    clothing_filename: str,
    clothing_content_type: str,
    category: str = "auto",
    steps: int = 40,
    seed: int = 42,
    neck: float = 0.28,
) -> tuple[bytes, str]:

    url = get_ai_service_url()
    base_url = url.removesuffix("/try-on")

    files = {
        "person_image": (
            person_filename,
            person_image,
            person_content_type,
        ),
        "clothing_image": (
            clothing_filename,
            clothing_image,
            clothing_content_type,
        ),
    }

    timeout = httpx.Timeout(
        connect=30.0,
        read=120.0,
        write=120.0,
        pool=30.0,
    )

    max_wait_seconds = 900
    poll_interval = 3

    try:
        async with httpx.AsyncClient(
            timeout=timeout,
            follow_redirects=True,
        ) as client:

            response = await client.post(
                url,
                files=files,
            )

            if response.is_error:
                raise AIServiceError(
                    f"Remote AI service returned HTTP "
                    f"{response.status_code}: {response.text[:500]}"
                )

            try:
                job_data = response.json()
                job_id = job_data["job_id"]
            except (ValueError, KeyError, TypeError) as exc:
                raise AIServiceError(
                    "The AI service returned an invalid job response."
                ) from exc

            if not isinstance(job_id, str) or not job_id.strip():
                raise AIServiceError("Invalid job ID.")

            status_url = f"{base_url}/jobs/{job_id}"
            result_url = f"{base_url}/result"

            start_time = asyncio.get_running_loop().time()

            while True:
                elapsed = (
                    asyncio.get_running_loop().time() - start_time
                )

                if elapsed >= max_wait_seconds:
                    raise AIServiceError(
                        "Try-on generation exceeded the 15-minute limit."
                    )

                await asyncio.sleep(poll_interval)

                status_response = await client.get(status_url)

                if status_response.is_error:
                    raise AIServiceError(
                        f"Could not check AI job status. "
                        f"HTTP {status_response.status_code}: "
                        f"{status_response.text[:300]}"
                    )

                try:
                    status_data = status_response.json()
                except ValueError as exc:
                    raise AIServiceError(
                        "Invalid AI job status response."
                    ) from exc

                status = status_data.get("status")

                if status in ("queued", "processing", "running"):
                    continue

                if status == "failed":
                    raise AIServiceError(
                        "Try-on generation failed: "
                        f"{status_data.get('error') or 'Unknown model error.'}"
                    )

                if status == "completed":
                    image_response = await client.get(
                        result_url,
                        params={"job_id": job_id},
                    )

                    if image_response.is_error:
                        raise AIServiceError(
                            f"Could not download generated image. "
                            f"HTTP {image_response.status_code}: "
                            f"{image_response.text[:300]}"
                        )

                    content_type = (
                        image_response.headers.get("content-type", "")
                        .split(";")[0]
                        .strip()
                        .lower()
                    )

                    if not content_type.startswith("image/"):
                        raise AIServiceError(
                            f"Invalid result content type: {content_type}"
                        )

                    if not image_response.content:
                        raise AIServiceError(
                            "The AI service returned an empty image."
                        )

                    return image_response.content, content_type

                raise AIServiceError(
                    f"Unexpected AI job status: {status!r}"
                )

    except httpx.TimeoutException as exc:
        raise AIServiceError(
            "A request to the AI service timed out."
        ) from exc

    except httpx.RequestError as exc:
        raise AIServiceError(
            "Could not connect to the AI service. "
            "Check the ngrok URL and Kaggle runtime."
        ) from exc
