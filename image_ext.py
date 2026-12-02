from pypdf import PdfReader
from PIL import Image
from pytesseract import pytesseract
from pathlib import Path


path = Path("/Users/tusharbhojwani/Desktop/python/user/Comprehensive Guide to Common Illnesses & Symptom Reference.pdf")

output_dir = Path("Output/images")

output_dir.mkdir(parents=True, exist_ok=True)

reader = PdfReader(path)

print(f"Total pages: {len(reader.pages)}")

print(f"Extracting images from {path} and saving to {output_dir}")


with open(path, "w" , encoding="utf-8") as file:
    for page in reader.pages:
        images = page.images
        text = pytesseract.image_to_string(images)
        print(text)
        file.write(text)
print(f"Images extracted and saved to {output_dir}")