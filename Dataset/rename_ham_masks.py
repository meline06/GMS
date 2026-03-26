# rename_ham_no_backup.py
import os
import glob

os.chdir('./ham10000')

renamed = 0
for old_path in glob.glob('masks/*_segmentation.png'):
    new_path = old_path.replace('_segmentation.png', '.png')
    
    # Vérif new_path n'existe PAS déjà
    if os.path.exists(new_path):
        print(f"⚠️  {os.path.basename(new_path)} existe déjà → skip")
        continue
    
    os.rename(old_path, new_path)
    renamed += 1
    print(f"✅ {os.path.basename(new_path)}")

print(f"\n🎉 {renamed} masques renommés !")
print("Vérif:", len(glob.glob('masks/*_segmentation.png')), "restants")