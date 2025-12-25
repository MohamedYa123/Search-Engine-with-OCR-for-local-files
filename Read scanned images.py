import pytesseract
import easyocr

from PIL import Image
from pdf2image import convert_from_path
from PIL import Image

# Convert PDF to images
#images = convert_from_path("document.pdf", dpi=300)

# Save or process images
#for i, image in enumerate(images):
#    image.save(f"page_{i+1}.png", "PNG")
#image = Image.open("Capture.PNG")
reader = easyocr.Reader(['ar', 'en'])  
# Extract Arabic, English, and numbers
text = reader.readtext("Capture.PNG", detail=0)
#text = pytesseract.image_to_string(image, lang="ara+eng")
with open("File.txt","w") as f:
    f.writelines(text)
print(text)