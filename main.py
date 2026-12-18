from pathlib import Path
from src.core import operations as F


def main():
    image = F.load_image("examples/moon.png")

    Path("output").mkdir(exist_ok=True)

    filters = {
        "grayscale": F.grayscale(image),
        "brightness": F.brightness(image, 70),
        "darkness": F.brightness(image, -70),
        "negative": F.negative(image),
        "threshold": F.threshold(image),
        "sepia": F.sepia(image),
        "rotate": F.rotate(image),
        "mirror": F.mirror(image),
        "blur": F.blur(image),
        "edge_detection": F.edge_detection(image),
        "sharpen": F.sharpen(image),
    }

    for name, result in filters.items():
        F.save_image(result, f"output/{name}.png")
        print(f"{name} filter applied successfully.")


if __name__ == "__main__":
    main()