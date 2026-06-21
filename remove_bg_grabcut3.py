import cv2
import numpy as np
import scipy.ndimage as ndimage

img = cv2.imread(r"d:\fishcart\fish2.jpg")
if img is None:
    print("Could not load fish2.jpg")
    exit(1)

h, w = img.shape[:2]

mask = np.zeros((h, w), np.uint8)
bgdModel = np.zeros((1,65), np.float64)
fgdModel = np.zeros((1,65), np.float64)

# Define the region of interest
rect = (int(w*0.02), int(h*0.02), int(w*0.96), int(h*0.96))

cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

mask2 = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')
img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)

# Smooth the edge of the cutout slightly
mask2_smooth = ndimage.gaussian_filter(mask2 * 255.0, sigma=1.5)
img_rgba[:,:,3] = np.clip(mask2_smooth, 0, 255).astype('uint8')

cv2.imwrite(r"d:\fishcart\assets\header_fish3_nobg.png", img_rgba)
print("Saved GrabCut background removed image for fish2.jpg")
