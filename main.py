from pathlib import Path
from src.core.operations import load_image, save_image


def main():
    image = load_image("examples/moon.png")

    print("Image loaded successfully.")
    print("Image shape:", image.shape)
    print("Data type:", image.dtype)
    print("First pixel:", image[0, 0])

    Path("output").mkdir(exist_ok=True)

    save_image(image, "output/test.png")

    print("Image saved successfully.")


if __name__ == "__main__":
    main()