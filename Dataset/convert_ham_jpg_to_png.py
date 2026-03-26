# convert_ham_jpg_to_png.py
import os
import glob
from PIL import Image

os.chdir('./ham10000')

# Convertit TOUS images/*.jpg → images/*.png
converted = 0
for jpg_path in glob.glob('images/*.jpg'):
    name = os.path.basename(jpg_path)
    png_path = jpg_path.replace('.jpg', '.png')
    
    # Ouvre JPG → Sauve PNG (même nom)
    img = Image.open(jpg_path).convert('RGB')
    img.save(png_path)
    
    # Supprime JPG original
    os.remove(jpg_path)
    converted += 1
    print(f" {name} → {os.path.basename(png_path)}")

print(f"\n {converted} JPG → PNG convertis !")
print("Vérif:", len(glob.glob('images/*.png')), "PNG")