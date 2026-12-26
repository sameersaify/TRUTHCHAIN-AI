
import modal
from fastapi import Request
app = modal.App("truthchain-smaug-api")

volume = modal.Volume.from_name("truthchain-smaug-models")
api_secret = modal.Secret.from_name("truthchain-smaug-api")

image = (
    modal.Image.from_registry(
        "ghcr.io/ggml-org/llama.cpp:server",
        add_python="3.12",
    )
    .entrypoint([])
    .uv_pip_install(
        "requests",
        "pillow",
        "fastapi",
        "python-multipart",
    )
)

MODEL_DIR = "/models/smaug"
PORT = 8080

@app.cls(
    image=image,
    secrets=[api_secret],
    volumes={"/models": volume},
    cpu=4,
    memory=8192,
    max_containers=1,
    scaledown_window=60,
    timeout=900,
    startup_timeout=900,
)
class SmaugAPI:

    @modal.enter()
    def startup(self):
        import os
        import sys
        import time
        import subprocess
        import requests

        volume.reload()

        sys.path.insert(0, MODEL_DIR)

        from smaug_image_detect_gguf import SmaugImageDetectGGUF

        model = os.path.join(
            MODEL_DIR,
            "Smaug-AI-Image-Detector-Q8_0.gguf",
        )

        mmproj = os.path.join(
            MODEL_DIR,
            "mmproj-Smaug-AI-Image-Detector-Q8_0.gguf",
        )

        head = os.path.join(MODEL_DIR, "head.json")

        for path in [model, mmproj, head]:
            if not os.path.isfile(path):
                raise FileNotFoundError(path)

        command = [
            "/app/llama-server",
            "-m", model,
            "--mmproj", mmproj,
            "--embeddings",
            "--pooling", "mean",
            "--image-max-tokens", "140",
            "--host", "127.0.0.1",
            "--port", str(PORT),
            "--parallel", "1",
            "--ctx-size", "4096",
        ]

        self.process = subprocess.Popen(command)

        for _ in range(600):
            if self.process.poll() is not None:
                raise RuntimeError(
                    "llama-server exited during startup"
                )

            try:
                response = requests.get(
                    f"http://127.0.0.1:{PORT}/health",
                    timeout=5,
                )

                if response.status_code == 200:
                    break

            except requests.RequestException:
                pass

            time.sleep(2)

        else:
            raise TimeoutError("Smaug server startup timed out")

        self.detector = SmaugImageDetectGGUF(
            f"http://127.0.0.1:{PORT}",
            head=head,
        )

        print("Official Smaug detector initialized.")

    @modal.fastapi_endpoint(method="GET")
    def health(self):
        return {
            "status": "ok",
            "service": "truthchain-smaug",
            "detector": "Smaug-AI-Image-Detector-GGUF",
        }

    @modal.fastapi_endpoint(method="POST")
    async def detect(self, request: Request):
        import os
        import io
        import hmac
        from PIL import Image
        from fastapi.responses import JSONResponse

        expected_key = os.environ.get("TRUTHCHAIN_API_KEY", "")

        supplied_key = request.headers.get(
            "authorization", ""
        )

        if not expected_key or not hmac.compare_digest(
            supplied_key,
            f"Bearer {expected_key}",
        ):
            return JSONResponse(
                {"error": "Unauthorized"},
                status_code=401,
            )

        try:
            form = await request.form()
            upload = form.get("file")

            if upload is None or not hasattr(upload, "read"):
                return JSONResponse(
                    {"error": "Upload an image using the file field"},
                    status_code=400,
                )

            data = await upload.read(12 * 1024 * 1024 + 1)

            if len(data) > 12 * 1024 * 1024:
                return JSONResponse(
                    {"error": "Maximum image size is 12 MB"},
                    status_code=413,
                )

            if not data:
                return JSONResponse(
                    {"error": "Empty image"},
                    status_code=400,
                )

            try:
                image = Image.open(io.BytesIO(data))
                image.verify()
                image = Image.open(io.BytesIO(data)).convert("RGB")
            except Exception:
                return JSONResponse(
                    {"error": "Invalid or unsupported image"},
                    status_code=400,
                )

            crops = int(form.get("crops", 3))

            if crops not in (1, 3):
                return JSONResponse(
                    {"error": "crops must be 1 or 3"},
                    status_code=400,
                )

            probability = float(
                self.detector(image, crops=crops)
            )

            return {
                "success": True,
                "detector": "Smaug-AI-Image-Detector-GGUF",
                "ai_probability": round(probability, 6),
                "ai_percentage": round(probability * 100, 2),
                "crops": crops,
            }

        except Exception as exc:
            print(f"Detection error: {exc}")
            return JSONResponse(
                {"error": "Image detection failed"},
                status_code=500,
            )

    @modal.exit()
    def shutdown(self):
        if hasattr(self, "process"):
            self.process.terminate()
