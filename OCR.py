import pytesseract
from PIL import Image

#  Set the path of Tesseract OCR engine (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

try:
    # Load image (absolute path is safest)
    img = Image.open(r"C:\Users\syxdpeeran18\OneDrive\Desktop\Patterns cognitive Intern\task11\pic.png")

    #  Extract text from image
    text = pytesseract.image_to_string(img)

    #  Display extracted text
    print("========== EXTRACTED TEXT ==========")
    print(text)

except FileNotFoundError:
    print(" Image file not found. Check image path.")

except pytesseract.TesseractNotFoundError:
    print(" Tesseract OCR is not installed or path is incorrect.")

except Exception as e:
    print(" Unexpected error:", e)
