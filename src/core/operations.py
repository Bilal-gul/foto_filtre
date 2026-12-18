import numpy as np
from PIL import Image, ImageFilter


def load_image(path: str) -> np.ndarray:
    """Load an image and convert it to an RGB NumPy array."""

    with Image.open(path) as image:
        return np.array(image.convert("RGB"))


def save_image(image: np.ndarray, path: str) -> None:
    """Save a NumPy array as an image file."""

    Image.fromarray(image.astype(np.uint8)).save(path)


def grayscale(image: np.ndarray) -> np.ndarray:
    """Convert an RGB image to grayscale."""

    gray = (
        0.299 * image[:, :, 0]
        + 0.587 * image[:, :, 1]
        + 0.114 * image[:, :, 2]
    )

    gray = gray.astype(np.uint8)

    return np.stack([gray, gray, gray], axis=2)


def brightness(image: np.ndarray, amount: int) -> np.ndarray:
    """Adjust image brightness and prevent pixel overflow."""

    result = image.astype(np.int16) + amount

    return np.clip(result, 0, 255).astype(np.uint8)


def negative(image: np.ndarray) -> np.ndarray:
    """Invert all pixel values."""

    return (255 - image).astype(np.uint8)


def threshold(image: np.ndarray, level: int = 128) -> np.ndarray:
    """Convert an image to a binary black and white image."""

    gray = grayscale(image)[:, :, 0]

    binary = np.where(gray >= level, 255, 0).astype(np.uint8)

    return np.stack([binary, binary, binary], axis=2)


def sepia(image: np.ndarray) -> np.ndarray:
    """Apply a vintage sepia effect."""

    red = image[:, :, 0]
    green = image[:, :, 1]
    blue = image[:, :, 2]

    new_red = 0.393 * red + 0.769 * green + 0.189 * blue
    new_green = 0.349 * red + 0.686 * green + 0.168 * blue
    new_blue = 0.272 * red + 0.534 * green + 0.131 * blue

    result = np.stack([new_red, new_green, new_blue], axis=2)

    return np.clip(result, 0, 255).astype(np.uint8)


def rotate(image: np.ndarray) -> np.ndarray:
    """Rotate the image 90 degrees clockwise."""

    return np.rot90(image, k=-1).copy()


def mirror(image: np.ndarray) -> np.ndarray:
    """Flip the image horizontally."""

    return np.fliplr(image).copy()


def blur(image: np.ndarray, radius: float = 3) -> np.ndarray:
    """Apply Gaussian blur."""

    result = Image.fromarray(image).filter(
        ImageFilter.GaussianBlur(radius)
    )

    return np.array(result)


def edge_detection(image: np.ndarray) -> np.ndarray:
    """Detect edges using the Pillow FIND_EDGES filter."""

    result = (
        Image.fromarray(image)
        .convert("L")
        .filter(ImageFilter.FIND_EDGES)
    )

    edges = np.array(result).astype(np.uint8)

    return np.stack([edges, edges, edges], axis=2)


def sharpen(image: np.ndarray) -> np.ndarray:
    """Enhance image details and edges."""

    result = Image.fromarray(image).filter(
        ImageFilter.SHARPEN
    )

    return np.array(result)