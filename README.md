# Mini Photo Filter

A desktop photo editor built with Python, Tkinter, NumPy and Pillow. Stack filters, adjust brightness and add a translucent signature before exporting a full-resolution image.

## Run

From the project root, with Python and Tkinter installed:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Editing a photo

1. Click **Aç** (Ctrl+O) and select a photo.
2. Rotate clockwise, mirror horizontally or apply grayscale, negative, threshold, sepia, Gaussian blur, edge detection or sharpening.
3. Drag **Parlaklık** between −100 and +100. The slider always starts from the latest edit. Applying a filter or a stamp keeps the current brightness and resets the slider to zero.
4. Enter a signature and click **Damga ekle** or press Enter. A blank entry uses “© Foto Filtre”.
5. Click **Kaydet** (Ctrl+S) to export a PNG, JPEG or BMP. Choose a new filename to preserve the original file. **Sıfırla** restores the photo opened at the start.

Only the preview is scaled to the window. All edits operate on the RGB image at its original resolution.

## Code

- `main.py` launches the editor.
- `src/core/operations.py` handles file operations and pixel transformations.
- `src/gui/app.py` manages the Tkinter window, controls and image state.
