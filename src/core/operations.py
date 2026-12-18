import numpy as np
from PIL import Image


def load_image(path: str) -> np.ndarray:
    """Load an image and convert it to an RGB NumPy array."""

    with Image.open(path) as image:
        return np.array(image.convert("RGB"))


def save_image(image: np.ndarray, path: str) -> None:
    """Save a NumPy array as an image file."""

    Image.fromarray(image.astype(np.uint8)).save(path)