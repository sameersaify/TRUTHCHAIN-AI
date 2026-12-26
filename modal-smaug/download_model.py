
import modal

app = modal.App("truthchain-smaug")

model_volume = modal.Volume.from_name(
    "truthchain-smaug-models",
    create_if_missing=True
)

MODEL_DIR = "/models/smaug"

@app.function(
    image=modal.Image.debian_slim().pip_install(
        "huggingface_hub"
    ),
    volumes={"/models": model_volume},
    timeout=1800,
)
def download_smaug():
    from huggingface_hub import hf_hub_download
    import os

    os.makedirs(MODEL_DIR, exist_ok=True)

    repo = "abacusai/Smaug-AI-Image-Detector-GGUF"

    files = [
        "Smaug-AI-Image-Detector-Q8_0.gguf",
        "mmproj-Smaug-AI-Image-Detector-Q8_0.gguf",
        "head.json",
        "smaug_image_detect_gguf.py",
    ]

    for filename in files:
        print(f"Downloading {filename}...")

        hf_hub_download(
            repo_id=repo,
            filename=filename,
            local_dir=MODEL_DIR,
        )

        print(f"Downloaded: {filename}")

    model_volume.commit()

    print("All Smaug files downloaded successfully!")

@app.local_entrypoint()
def main():
    download_smaug.remote()
