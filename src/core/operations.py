import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

def load_image(path: str) -> np.ndarray:
    with Image.open(path) as photo:
        return np.array(photo.convert("RGB"))


def save_image(image: np.ndarray, path: str) -> None:
    Image.fromarray(image.astype(np.uint8)).save(path)


def grayscale(image: np.ndarray) -> np.ndarray:
    gray = (0.299 * image[:, :, 0] + 0.587 * image[:, :, 1]
            + 0.114 * image[:, :, 2]).astype(np.uint8)
    return np.stack([gray, gray, gray], axis=2)


def brightness(image: np.ndarray, amount: int) -> np.ndarray:
    result = image.astype(np.int16) + amount
    return np.clip(result, 0, 255).astype(np.uint8)


def negative(image: np.ndarray) -> np.ndarray:
    return 255 - image


def threshold(image: np.ndarray, level: int = 128) -> np.ndarray:
    gray = grayscale(image)[:, :, 0]
    binary = np.where(gray >= level, 255, 0).astype(np.uint8)
    return np.stack([binary, binary, binary], axis=2)


def sepia(image: np.ndarray) -> np.ndarray:
    red, green, blue = image[:, :, 0], image[:, :, 1], image[:, :, 2]
    new_red = 0.393 * red + 0.769 * green + 0.189 * blue
    new_green = 0.349 * red + 0.686 * green + 0.168 * blue
    new_blue = 0.272 * red + 0.534 * green + 0.131 * blue
    result = np.stack([new_red, new_green, new_blue], axis=2)
    return np.clip(result, 0, 255).astype(np.uint8)


def rotate(image: np.ndarray) -> np.ndarray:
    return np.rot90(image, k=-1).copy()


def mirror(image: np.ndarray) -> np.ndarray:
    return np.fliplr(image).copy()


def blur(image: np.ndarray, radius: float = 3) -> np.ndarray:
    return np.array(Image.fromarray(image).filter(ImageFilter.GaussianBlur(radius)))


def edge_detection(image: np.ndarray) -> np.ndarray:
    photo = Image.fromarray(image).convert("L").filter(ImageFilter.FIND_EDGES)
    return np.array(photo.convert("RGB"))


def sharpen(image: np.ndarray) -> np.ndarray:
    return np.array(Image.fromarray(image).filter(ImageFilter.SHARPEN))


def stamp(image: np.ndarray, text: str = "© Foto Filtre") -> np.ndarray:
    """Place a translucent signature in the lower right corner."""
    photo = Image.fromarray(image).convert("RGBA")
    width, height = photo.size
    layer = Image.new("RGBA", photo.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    size = max(14, width // 16)
    for name in ("arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            font = ImageFont.truetype(name, size)
            break
        except OSError:
            continue
    else:
        font = ImageFont.load_default()

    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    padding = size // 3
    label = Image.new("RGBA", (right-left+2*padding, bottom-top+2*padding),
                      (0, 0, 0, 110))
    ImageDraw.Draw(label).text((padding-left, padding-top), text,
                               fill=(255, 255, 255, 235), font=font)
    margin = min(6, width // 20, height // 20)
    label.thumbnail((width-2*margin, height-2*margin), getattr(Image, "Resampling", Image).LANCZOS)
    layer.paste(label, (width-label.width-margin, height-label.height-margin))
    return np.array(Image.alpha_composite(photo, layer).convert("RGB"))
