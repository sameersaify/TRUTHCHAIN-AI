
import modal

app = modal.App("truthchain-smaug-test")

volume = modal.Volume.from_name("truthchain-smaug-models")

image = (
    modal.Image.from_registry(
        "ghcr.io/ggml-org/llama.cpp:server",
        add_python="3.12",
    )
    .entrypoint([])
    .uv_pip_install("requests")
)

MODEL_DIR = "/models/smaug"
PORT = 8080


@app.function(
    image=image,
    volumes={"/models": volume},
    cpu=4,
    memory=8192,
    timeout=1200,
)
def test_server():
    import os
    import subprocess
    import time
    import requests

    volume.reload()

    model = os.path.join(
        MODEL_DIR,
        "Smaug-AI-Image-Detector-Q8_0.gguf"
    )

    mmproj = os.path.join(
        MODEL_DIR,
        "mmproj-Smaug-AI-Image-Detector-Q8_0.gguf"
    )

    head = os.path.join(MODEL_DIR, "head.json")

    for path in [model, mmproj, head]:
        if not os.path.isfile(path):
            raise FileNotFoundError(path)

    print("Smaug model files verified.")

    command = [
        "/app/llama-server",
        "-m", model,
        "--mmproj", mmproj,
        "--embeddings",
        "--pooling", "mean",
        "--image-max-tokens", "140",
        "--host", "127.0.0.1",
        "--port", str(PORT),
    ]

    process = subprocess.Popen(command)

    try:
        for attempt in range(600):
            if process.poll() is not None:
                raise RuntimeError(
                    f"llama-server exited: {process.returncode}"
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
            raise TimeoutError("Smaug server did not become ready.")

        print("Smaug llama-server is READY.")

        response = requests.get(
            f"http://127.0.0.1:{PORT}/props",
            timeout=30,
        )

        response.raise_for_status()

        print("Server properties:")
        print(response.json())

        print("SM AUG ENGINE TEST PASSED.")

    finally:
        process.terminate()
        try:
            process.wait(timeout=15)
        except subprocess.TimeoutExpired:
            process.kill()


@app.local_entrypoint()
def main():
    test_server.remote()
