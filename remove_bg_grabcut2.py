import cv2
import numpy as np
import scipy.ndimage as ndimage

img = cv2.imread(r"d:\fishcart\fishh.jpg")
if img is None:
    print("Could not read fishh.jpg")
    exit(1)

h, w = img.shape[:2]

mask = np.zeros((h, w), np.uint8)
bgdModel = np.zeros((1,65), np.float64)
fgdModel = np.zeros((1,65), np.float64)

rect = (int(w*0.05), int(h*0.05), int(w*0.95), int(h*0.95))

cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

mask2 = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')
img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)

mask2_smooth = ndimage.gaussian_filter(mask2 * 255.0, sigma=2)
img_rgba[:,:,3] = np.clip(mask2_smooth, 0, 255).astype('uint8')

cv2.imwrite(r"d:\fishcart\assets\header_fish2_nobg.png", img_rgba)
print("Saved GrabCut background removed image for fishh.jpg")
