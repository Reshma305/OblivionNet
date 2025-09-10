import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import os

class OCRProcessor:
    def extract_text(self, filepath):
        text = ""
        ext = os.path.splitext(filepath)[-1].lower()

        if ext == ".pdf":
            images = convert_from_path(filepath)
            for img in images:
                text += pytesseract.image_to_string(img) + "\n"
        else:
            text = pytesseract.image_to_string(Image.open(filepath))

        return text.strip()
