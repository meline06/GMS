# Dataset/bus_new_split.py 
import os, pickle, glob, random
os.chdir('./bus')
random.seed(42)
imgs = sorted([os.path.basename(f).replace('.png','') for f in glob.glob('images/*.png')])
print(f"Toutes images: {len(imgs)}")
n_test = len(imgs) // 5  # 20%
train_names = imgs[:-n_test]
test_names = imgs[-n_test:]
data = {
    'train': {'name_list': train_names},
    'test': {'name_list': test_names}
}
with open('bus_train_test_names.pkl', 'wb') as f:
    pickle.dump(data, f)
print(f"Nouveau: train={len(train_names)}, test={len(test_names)}")