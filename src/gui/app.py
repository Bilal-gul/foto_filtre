import tkinter as tk
from tkinter import filedialog

import numpy as np
from PIL import Image, ImageTk

from src.core import operations as F


class PhotoFilterApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Mini Foto Filtre")
        self.root.configure(bg="#1b2430")

        self.original = None
        self.image = None
        self.tk_image = None

        self.frame = tk.Frame(
            root,
            bg="#1b2430"
        )
        self.frame.pack(padx=10, pady=10)

        self.image_label = tk.Label(
            self.frame,
            bg="#101820",
            fg="white",
            text="Bir fotoğraf açın",
            width=45,
            height=15
        )
        self.image_label.pack(pady=10)

        self._button_bar([
            ("Aç", self.open_image),
            ("Sıfırla", self.reset),
            ("↻ Döndür", lambda: self.apply(F.rotate)),
            ("⇄ Aynala", lambda: self.apply(F.mirror)),
            ("Kaydet", self.save_image)
        ])

        self._button_bar([
            ("Gri", lambda: self.apply(F.grayscale)),
            ("Parlak +", lambda: self.apply(
                lambda image: F.brightness(image, 40)
            )),
            ("Karart -", lambda: self.apply(
                lambda image: F.brightness(image, -40)
            )),
            ("Negatif", lambda: self.apply(F.negative))
        ])

        self._button_bar([
            ("Eşikle", lambda: self.apply(F.threshold)),
            ("Sepya", lambda: self.apply(F.sepia)),
            ("Bulanık", lambda: self.apply(F.blur)),
            ("Kenar", lambda: self.apply(F.edge_detection)),
            ("Keskinleştir", lambda: self.apply(F.sharpen))
        ])

        self.status = tk.Label(
            self.frame,
            text="Bir fotoğraf açın.",
            bg="#1b2430",
            fg="#a8c7e8",
            anchor="w"
        )
        self.status.pack(fill="x", pady=10)

    def _button_bar(self, buttons):
        """Create a horizontal row of buttons."""

        bar = tk.Frame(self.frame, bg="#1b2430")
        bar.pack(pady=3)

        for text, command in buttons:
            button = tk.Button(
                bar,
                text=text,
                command=command,
                width=11,
                height=2,
                bg="#273444",
                fg="white",
                activebackground="#3a506b",
                activeforeground="white",
                relief="flat",
                cursor="hand2"
            )

            button.pack(side="left", padx=3)

    def show(self) -> None:
        """Display the current image in the window."""

        photo = Image.fromarray(
            self.image.astype(np.uint8)
        )

        photo.thumbnail((800, 500))

        self.tk_image = ImageTk.PhotoImage(photo)

        self.image_label.config(
            image=self.tk_image,
            width=photo.width,
            height=photo.height
        )

    def apply(self, fn) -> None:
        """Apply the selected filter to the current image."""

        if self.image is None:
            return

        self.image = fn(self.image)

        self.show()

        self.status.config(
            text="Filtre uygulandı."
        )

    def open_image(self) -> None:
        """Open an image using the file dialog."""

        path = filedialog.askopenfilename(
            title="Fotoğraf Aç",
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp"),
                ("All Files", "*.*")
            ]
        )

        if not path:
            return

        self.original = F.load_image(path)
        self.image = self.original.copy()

        self.show()

        height, width = self.image.shape[:2]

        self.status.config(
            text=f"Fotoğraf açıldı: {width}x{height} piksel"
        )

    def reset(self) -> None:
        """Restore the original image."""

        if self.original is None:
            return

        self.image = self.original.copy()

        self.show()

        self.status.config(
            text="Fotoğraf sıfırlandı."
        )

    def save_image(self) -> None:
        """Save the current image."""

        if self.image is None:
            return

        path = filedialog.asksaveasfilename(
            title="Fotoğraf Kaydet",
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg"),
                ("BMP", "*.bmp")
            ]
        )

        if not path:
            return

        F.save_image(self.image, path)

        self.status.config(
            text="Fotoğraf kaydedildi."
        )


def run():
    root = tk.Tk()
    app = PhotoFilterApp(root)
    root.mainloop()