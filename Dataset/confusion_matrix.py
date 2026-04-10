import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import glob
import os
from tqdm import tqdm
from sklearn.metrics import confusion_matrix

# Ta couleur
MY_RED = '#6b0e2a'
pred_dir = '../ckpt/valid_glas/predicted_masks/'   # <-- à adapter selon le dataset 
gt_dir = './Dataset/glas/masks/'               # <-- à adapter selon le dataset
pred_files = sorted(glob.glob(pred_dir + '*.png'))
print(f"📁 {len(pred_files)} images")

all_gt, all_pred = [], []
name_list, dsc_list = [], []

for pred_path in tqdm(pred_files, desc="Calcul CM"):
    base = os.path.basename(pred_path).replace('.png', '')
    gt_path = gt_dir + base + '.png'
    
    if os.path.exists(gt_path):
        seg_true = cv2.imread(gt_path, 0).astype(np.float32) / 255.0
        h_gt, w_gt = seg_true.shape
        
        seg_pred = cv2.imread(pred_path, 0).astype(np.float32) / 255.0
        seg_pred = cv2.resize(seg_pred, (w_gt, h_gt), interpolation=cv2.INTER_NEAREST)
        
        y_true = (seg_true >= 0.5).astype(int).reshape(-1)
        y_pre = (seg_pred >= 0.5).astype(int).reshape(-1)
        
        all_gt.extend(y_true)
        all_pred.extend(y_pre)
        
        cm_img = confusion_matrix(y_true, y_pre)
        TP = cm_img[1,1]; FP = cm_img[0,1]; FN = cm_img[1,0]
        dsc = 2 * TP / (2 * TP + FP + FN) if (2 * TP + FP + FN) > 0 else 0
        
        name_list.append(base)
        dsc_list.append(dsc)

# CM globale
all_gt = np.array(all_gt)
all_pred = np.array(all_pred)
cm_global = confusion_matrix(all_gt, all_pred)

TPg = cm_global[1,1]; FPg = cm_global[0,1]; FNg = cm_global[1,0]
dsc_global = 2 * TPg / (2 * TPg + FPg + FNg)
dsc_mean = np.mean(dsc_list)

print(f"\n BUSI:")
print(f"   DSC global:  {dsc_global:.3f}")
print(f"   DSC moyen:   {dsc_mean:.3f}")
print(f"   Images: {len(name_list)}")

# ============================================
# GRAPHIQUES avec #6b0e2a
# ============================================
plt.style.use('default')
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. CM globale (dégradé → ta couleur)
sns.heatmap(cm_global, annot=True, fmt='d', cmap='Reds',  # Reds au lieu de Blues
            xticklabels=['BG', 'Tumor'], yticklabels=['GT BG', 'GT Tumor'], ax=axes[0,0])
axes[0,0].set_title(f'GMS glas - Confusion Matrix\nDSC {dsc_global:.1%}', 
                    color=MY_RED, fontweight='bold', fontsize=14)

# 2. Distribution DSC
axes[0,1].hist(dsc_list, bins=30, alpha=0.8, color=MY_RED, edgecolor='darkred', linewidth=1.2)
axes[0,1].axvline(dsc_mean, color=MY_RED, ls='--', lw=3, 
                  label=f'Moyenne: {dsc_mean:.3f}')
axes[0,1].legend(frameon=True, fancybox=True, shadow=True)
axes[0,1].set_title('Distribution DSC par image', color=MY_RED, fontweight='bold')

# 3. DSC vs IoU
scatter = axes[1,0].scatter(range(len(dsc_list)), dsc_list, c=MY_RED, alpha=0.7, s=40, 
                            edgecolors='darkred', linewidth=0.5)
axes[1,0].set_xlabel('Images'); axes[1,0].set_ylabel('DSC')
axes[1,0].set_title('DSC par image', color=MY_RED, fontweight='bold')
axes[1,0].grid(True, alpha=0.3)

# 4. Top 20 DSC (barres ta couleur)
top20 = sorted(zip(name_list, dsc_list), key=lambda x: x[1], reverse=True)[:20]
names, scores = zip(*top20)
bars = axes[1,1].bar(range(20), scores, color=MY_RED, alpha=0.9, 
                     edgecolor='darkred', linewidth=1)
axes[1,1].set_title('Top 20 DSC', color=MY_RED, fontweight='bold')
axes[1,1].set_ylabel('DSC')

# Valeurs sur barres
for bar, score in zip(bars, scores):
    axes[1,1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                   f'{score:.3f}', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('busi_analysis.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()


print(f" DSC global: {dsc_global:.1%} | DSC moyen: {dsc_mean:.1%}")