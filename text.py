from pypdf import PdfReader
from PIL import UnidentifiedImageError

reader = PdfReader("/user/tushar")

print(len(reader.pages))