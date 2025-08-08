from PIL import Image
import os


def optimize_image(path: str):
    try:
        img = Image.open(path)
        img = img.convert("RGB")
        img.save(path, optimize=True, quality=80)
    except Exception as e:
        print(f"Optimization failed for {path}: {e}")
