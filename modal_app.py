
import io
import subprocess
import sys
from pathlib import Path

import modal

app = modal.App("virtufit")

volume = modal.Volume.from_name("virtufit-models")

MODEL_ROOT = "/models/cloak"
LEFFA_ROOT = f"{MODEL_ROOT}/third_party/Leffa"

image = (
    modal.Image.from_registry(
        "nvidia/cuda:13.0.0-devel-ubuntu24.04",
        add_python="3.13",
    )
    .apt_install(
        "git",
        "build-essential",
        "ninja-build",
        "libgl1",
        "libglib2.0-0",
        "libsm6",
        "libxext6",
        "libxrender1",
    )
    .pip_install(
        "torch==2.11.0",
        "torchvision==0.26.0",
        extra_options="--index-url https://download.pytorch.org/whl/cu130",
    )
    .pip_install(
        "diffusers==0.42.1",
        "gradio==6.30.0",
        "huggingface_hub>=1.0",
        "accelerate>=1.0",
        "onnxruntime>=1.18",
        "fvcore>=0.1.5",
        "iopath>=0.1.10",
        "pycocotools>=2.0",
        "omegaconf>=2.3",
        "einops>=0.8",
        "cloudpickle>=3.0",
        "av>=12",
        "matplotlib>=3.8",
        "opencv-python-headless>=4.9",
        "scikit-image>=0.22",
        "numpy",
        "pillow",
        "fastapi",
        "python-multipart",
        "uvicorn",
        "ninja",
        "packaging",
        "wheel",
    )
    .env({
        "CLOAK_MODELS": "dc",
        "CLOAK_LEFFA_DIR": LEFFA_ROOT,
        "CLOAK_CKPT_DIR": f"{MODEL_ROOT}/ckpts",
        "PYTHONPATH": MODEL_ROOT,
        "TORCH_CUDA_ARCH_LIST": "7.5",
    })
)

def install_local_extensions():
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pip",
            "install",
            "-e",
            f"{LEFFA_ROOT}/detectron2",
        ],
        check=True,
    )

    subprocess.run(
        [
            sys.executable,
            "-m",
            "pip",
            "install",
            "-e",
            f"{LEFFA_ROOT}/densepose",
        ],
        check=True,
    )

image = image.run_function(
    install_local_extensions,
    volumes={"/models": volume},
    gpu="T4",
    timeout=3600,
)

@app.function(
    image=image,
    gpu="T4",
    volumes={"/models": volume},
    timeout=900,
    scaledown_window=300,
)
@modal.asgi_app()
def api():
    import os
    import torch
    from fastapi import FastAPI, UploadFile, File, Form, HTTPException
    from fastapi.responses import Response
    from PIL import Image

    sys.path.insert(0, MODEL_ROOT)

    from cloak.engine import TryOnEngine

    web = FastAPI()
    engine = TryOnEngine()

    @web.get("/health")
    def health():
        return {
            "status": "online",
            "gpu": torch.cuda.get_device_name(0),
            "engine": "TryOnEngine",
            "models": os.environ.get("CLOAK_MODELS"),
        }

    @web.post("/try-on")
    async def try_on(
        person: UploadFile = File(...),
        garment: UploadFile = File(...),
        garment_type: str = Form("upper_body"),
        steps: int = Form(30),
        seed: int = Form(42),
    ):
        if garment_type not in ("upper_body", "lower_body", "dresses"):
            raise HTTPException(400, "Invalid garment_type")

        try:
            person_image = Image.open(
                io.BytesIO(await person.read())
            ).convert("RGB")

            garment_image = Image.open(
                io.BytesIO(await garment.read())
            ).convert("RGB")

            result, logs = engine.dress_outfit(
                person_image,
                top=garment_image if garment_type == "upper_body" else None,
                bottom=garment_image if garment_type == "lower_body" else None,
                dress=garment_image if garment_type == "dresses" else None,
                steps=steps,
                seed=seed,
            )

            output = io.BytesIO()
            result.save(output, format="PNG")

            return Response(
                content=output.getvalue(),
                media_type="image/png",
            )

        except Exception as exc:
            raise HTTPException(500, str(exc))

    return web
