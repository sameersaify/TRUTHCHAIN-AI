"""Smaug AI image detection through the Modal inference API."""

import io
import math

import httpx
from PIL import Image, ImageOps

from config import settings


MODEL_NAME = "Smaug-AI-Image-Detector-GGUF"
MODEL_VERSION = "gguf-q8_0"

PREPROCESSING_VERSION = (
    "Official Smaug GGUF client: "
    "EXIF-orient, RGB, 3 crops"
)


def analyze_image(data: bytes, file_hash_hex: str) -> dict:
    """Send image bytes to the remote Smaug inference service."""

    if settings.detector_mode != "real":
        raise RuntimeError(
            "Real detector requested, but DETECTOR_MODE is not real."
        )

    api_url = settings.smaug_api_url
    api_key = settings.smaug_api_key

    if not api_url or not api_key:
        raise RuntimeError(
            "Smaug API configuration is missing. "
            "Set SMAUG_API_URL and SMAUG_API_KEY."
        )

    # Validate and normalize the uploaded image before sending it.
    try:
        with Image.open(io.BytesIO(data)) as img:
            image = ImageOps.exif_transpose(img).convert("RGB")

            output = io.BytesIO()
            image.save(output, format="PNG")
            image_bytes = output.getvalue()

    except Exception as exc:
        raise ValueError("Invalid image supplied for Smaug detection.") from exc

    try:
        response = httpx.post(
            api_url,
            headers={
                "Authorization": f"Bearer {api_key}",
            },
            files={
                "file": ("image.png", image_bytes, "image/png"),
            },
            data={
                "crops": "3",
            },
            timeout=httpx.Timeout(
                900.0,
                connect=30.0,
            ),
        )

        response.raise_for_status()
        result = response.json()

    except httpx.TimeoutException as exc:
        raise RuntimeError(
            "Smaug inference service timed out."
        ) from exc

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Smaug API returned HTTP {exc.response.status_code}."
        ) from exc

    except (httpx.RequestError, ValueError) as exc:
        raise RuntimeError(
            "Could not communicate with the Smaug inference service."
        ) from exc

    if not isinstance(result, dict) or result.get("success") is not True:
        raise RuntimeError("Smaug inference was unsuccessful.")

    try:
        raw_score = float(result["ai_probability"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(
            "Smaug returned an invalid response."
        ) from exc

    if not math.isfinite(raw_score) or not 0 <= raw_score <= 1:
        raise ValueError(
            "Smaug returned an invalid AI probability."
        )

    return {
        "is_demo": False,
        "model": {
            "name": MODEL_NAME,
            "version": MODEL_VERSION,
            "preprocessing_version": PREPROCESSING_VERSION,
        },
        "raw_score": round(raw_score, 6),
        "calibrated": None,
        "calibration_version": "not_independently_calibrated",
        "raw_output": [],
    }
