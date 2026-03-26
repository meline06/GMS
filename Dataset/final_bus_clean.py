# final_bus_clean.py
import os, glob, shutil
from PIL import Image

os.chdir('./bus')

# 1. Liste TOUS -r restants
r_images = sorted([f for f in glob.glob('images/*-r.png') if '-r.png' in f])
print(f"Trouvé {len(r_images)} images -r")

# 2. Renumérote 000001.png → 0000{len}.png
for i, old_img in enumerate(r_images, 1):
    num_str = f"{i:06d}"  # 000001, 000002...
    new_img = f'images/{num_str}.png'
    new_mask = f'masks/{num_str}.png'
    
    # Skip si existe
    if os.path.exists(new_img): 
        print(f"{num_str}.png existe")
        continue
    
    # Convertit
    Image.open(old_img).save(new_img)
    
    # Mask correspondant (même base)
    base_name = os.path.basename(old_img).split('-')[0]
    old_mask = glob.glob(f'masks/*{base_name}*.png')
    if old_mask:
        Image.open(old_mask[0]).save(new_mask)
        os.remove(old_mask[0])
    
    os.remove(old_img)
    print(f"✅ {os.path.basename(old_img)} → {num_str}.png")

print(f"\n {len(r_images)} images → 000001.png séquentiel !")
print("Total:", len(glob.glob('images/*.png')))