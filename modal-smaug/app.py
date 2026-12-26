import modal

app = modal.App("truthchain-smaug")

model_volume = modal.Volume.from_name(
    "truthchain-smaug-models"
)

MODEL_DIR = "/models/smaug"

@app.function(
    image=modal.Image.debian_slim(),
    volumes={"/models": model_volume},
)
def inspect_model():
    import os

    print("MODEL FILES:")

    for filename in os.listdir(MODEL_DIR):
        path = os.path.join(MODEL_DIR, filename)
        print(filename, os.path.getsize(path), "bytes")

    print("\nOFFICIAL INFERENCE CLIENT:")

    with open(
        os.path.join(MODEL_DIR, "smaug_image_detect_gguf.py"),
        "r"
    ) as file:
        print(file.read())

@app.local_entrypoint()
def main():
    inspect_model.remote()
