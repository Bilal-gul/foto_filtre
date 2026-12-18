import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox

from PIL import Image, ImageTk

from src.core import operations as F


BG = "#101010"
PANEL = "#191919"
BUTTON = "#2b2b2b"
TEXT = "#f5f5f5"
MUTED = "#b6b6b6"
BLACK = "#080808"
FONT = ("Segoe UI", 10)


class PhotoFilterApp:
    def __init__(self, root):
        self.root = root
        root.title("Mini Foto Filtre")
        root.configure(bg=BG)
        root.geometry(f"{min(1120, root.winfo_screenwidth()-50)}x"
                      f"{min(740, root.winfo_screenheight()-100)}")
        root.minsize(720, 560)
        self.original = None
        self.image = None
        self.base = None
        self.tk_image = None
        self.controls = []

        header = tk.Frame(root, bg=BG)
        header.pack(fill="x", padx=18, pady=14)
        tk.Label(header, text="Mini Foto Filtre", font=("Segoe UI", 15, "bold"),
                 bg=BG, fg=TEXT).pack(side="left")
        self._button(header, "Kaydet", self.save_image, primary=True).pack(side="right")
        self._button(header, "Aç", self.open_image, needs_image=False).pack(
            side="right", padx=8)

        footer = tk.Frame(root, bg=BG)
        footer.pack(side="bottom", fill="x", padx=18, pady=10)
        self.dimensions = tk.Label(footer, bg=BG, fg=MUTED, font=FONT)
        self.dimensions.pack(side="right")
        self.status = tk.Label(footer, text="Bir fotoğraf seçin.", bg=BG,
                               fg=MUTED, font=FONT, anchor="w", width=1)
        self.status.pack(fill="x", expand=True)

        body = tk.Frame(root, bg=BG)
        body.pack(fill="both", expand=True, padx=18)
        sidebar = tk.Frame(body, bg=PANEL)
        sidebar.pack(side="right", fill="y", padx=(14, 0))
        canvas = tk.Canvas(sidebar, bg=PANEL, width=260, height=1, highlightthickness=0)
        scroll = tk.Scrollbar(sidebar, command=canvas.yview)
        canvas.config(yscrollcommand=scroll.set)
        canvas.pack(side="left", fill="y")
        self.frame = tk.Frame(canvas, bg=PANEL, padx=14, pady=10)
        canvas.create_window(0, 0, window=self.frame, anchor="nw")

        def fit_tools(event):
            width = self.frame.winfo_reqwidth()
            height = self.frame.winfo_reqheight()
            canvas.config(width=width, scrollregion=(0, 0, width, height))
            if height > canvas.winfo_height():
                scroll.pack(side="right", fill="y")
            else:
                scroll.pack_forget()
                canvas.yview_moveto(0)

        self.frame.bind("<Configure>", fit_tools)
        canvas.bind("<Configure>", fit_tools)
        preview = tk.Frame(body, bg=BLACK)
        preview.pack(fill="both", expand=True)
        self.image_label = tk.Label(preview, bg=BLACK, fg=MUTED,
                                    font=FONT, text="Fotoğraf aç  ·  Ctrl+O")
        self.image_label.place(relwidth=1, relheight=1)
        self.image_label.bind("<Configure>", lambda event: self.show())
        self.image_label.bind("<Button-1>", lambda event: self.open_image()
                              if self.image is None else None)

        self._heading("Dönüşüm")
        self._button_bar([("↻ Döndür", lambda: self.apply(F.rotate)),
                          ("⇄ Aynala", lambda: self.apply(F.mirror))])
        self._heading("Filtreler")
        self._button_bar([("Gri", lambda: self.apply(F.grayscale)),
                          ("Negatif", lambda: self.apply(F.negative))])
        self._button_bar([("Sepya", lambda: self.apply(F.sepia)),
                          ("Eşikle", lambda: self.apply(F.threshold))])
        self._button_bar([("Bulanık", lambda: self.apply(F.blur)),
                          ("Kenar", lambda: self.apply(F.edge_detection))])
        self._button_bar([("Keskinleştir", lambda: self.apply(F.sharpen)),
                          ("Sıfırla", self.reset)])

        self._heading("Parlaklık")
        self._button_bar([("Karart −", lambda: self.apply(lambda d: F.brightness(d, -40))),
                          ("Parlak +", lambda: self.apply(lambda d: F.brightness(d, 40)))])
        self.slider = tk.Scale(self.frame, from_=-100, to=100, orient="horizontal",
                               command=self.adjust_brightness, bg=PANEL, fg=TEXT,
                               troughcolor=BLACK, activebackground=MUTED, bd=0,
                               highlightthickness=0, sliderlength=20, font=FONT)
        self.slider.pack(fill="x", pady=4)
        self.controls.append(self.slider)

        self._heading("Damga")
        self.stamp_text = tk.Entry(self.frame, bg=BLACK, fg=TEXT, insertbackground=TEXT,
                                   font=FONT, relief="flat", highlightthickness=1,
                                   highlightbackground=BUTTON, highlightcolor=MUTED)
        self.stamp_text.pack(fill="x", ipady=6, padx=2, pady=(0, 6))
        self.stamp_text.bind("<Return>", lambda event: self.add_stamp())
        self._button(self.frame, "Damga ekle", self.add_stamp).pack(fill="x", padx=2)
        for control in self.controls:
            control.config(state="disabled")
        root.bind("<Control-o>", lambda event: self.open_image())
        root.bind("<Control-s>", lambda event: self.save_image())

    def _heading(self, text):
        tk.Label(self.frame, text=text, bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(8, 4))

    def _button(self, parent, text, command, primary=False, needs_image=True):
        button = tk.Button(parent, text=text, command=command, width=12, font=FONT,
                           bg=TEXT if primary else BUTTON, fg=BLACK if primary else TEXT,
                           activebackground="#454545", activeforeground=TEXT,
                           disabledforeground="#858585", relief="flat", bd=0,
                           cursor="hand2", pady=5, highlightthickness=0)
        if needs_image:
            self.controls.append(button)
        return button

    def _button_bar(self, buttons):
        row = tk.Frame(self.frame, bg=PANEL)
        row.pack(fill="x", pady=2)
        for text, command in buttons:
            self._button(row, text, command).pack(side="left", padx=2, expand=True, fill="x")

    def show(self):
        if self.image is None:
            return
        width = self.image_label.winfo_width()
        height = self.image_label.winfo_height()
        if min(width, height) < 2:
            return
        # Resize only the preview. Keep full-resolution pixels for export.
        photo = Image.fromarray(self.image)
        self.dimensions.config(text=f"{photo.width} × {photo.height} px")
        photo.thumbnail((width, height))
        self.tk_image = ImageTk.PhotoImage(photo)
        self.image_label.config(image=self.tk_image, text="")

    def _set_base(self, image):
        self.image = image
        self.base = image.copy()
        self.slider.set(0)
        self.show()

    def apply(self, fn):
        if self.image is None:
            return
        self._set_base(fn(self.image))
        self.status.config(text="Filtre uygulandı.")

    def adjust_brightness(self, value):
        if self.base is None:
            return
        # Always use the last committed edit, so slider movement never accumulates.
        amount = int(value)
        self.image = F.brightness(self.base, amount)
        self.show()
        self.status.config(text=f"Parlaklık  {amount:+d}")

    def add_stamp(self):
        if self.image is None:
            return
        text = self.stamp_text.get().strip() or "© Foto Filtre"
        if len(text) > 80:
            messagebox.showwarning("Damga", "En fazla 80 karakter girin.")
            return
        self._set_base(F.stamp(self.image, text))
        self.status.config(text=f"Damga eklendi · {text}")

    def open_image(self):
        path = filedialog.askopenfilename(
            title="Fotoğraf aç",
            filetypes=[("Görüntüler", "*.png *.jpg *.jpeg *.bmp *.webp"),
                       ("Tüm dosyalar", "*.*")])
        if not path:
            return
        try:
            self.original = F.load_image(path)
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            messagebox.showerror("Fotoğraf açılamadı", str(error))
            return
        for control in self.controls:
            control.config(state="normal")
        self._set_base(self.original.copy())
        self.status.config(text=Path(path).name)

    def reset(self):
        if self.original is None:
            return
        self._set_base(self.original.copy())
        self.status.config(text="Orijinal fotoğraf geri yüklendi.")

    def save_image(self):
        if self.image is None:
            return
        path = filedialog.asksaveasfilename(
            title="Fotoğraf kaydet", defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("BMP", "*.bmp")])
        if not path:
            return
        try:
            F.save_image(self.image, path)
        except (OSError, ValueError) as error:
            messagebox.showerror("Kaydedilemedi", str(error))
            return
        self.status.config(text=f"Kaydedildi · {Path(path).name}")


def run():
    root = tk.Tk()
    app = PhotoFilterApp(root)
    root.mainloop()
