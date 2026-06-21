import pytesseract
from PIL import Image
import sys

try:
    text = pytesseract.image_to_string(Image.open(r"d:\fishcart\meat price.jpeg"))
    print("OCR Result:")
    print(text)
except Exception as e:
    print("OCR failed:", e)
