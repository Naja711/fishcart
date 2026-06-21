import cv2
import numpy as np

img = cv2.imread(r"d:\fishcart\fish.jpg")
h, w = img.shape[:2]

mask = np.zeros((h, w), np.uint8)

bgdModel = np.zeros((1,65), np.float64)
fgdModel = np.zeros((1,65), np.float64)

# Define the region of interest (the fish). Leave a small border which is definitively background.
rect = (int(w*0.05), int(h*0.05), int(w*0.9), int(h*0.9))

# Run GrabCut algorithm
cv2.grabCut(img, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)

mask2 = np.where((mask==2)|(mask==0), 0, 1).astype('uint8')

# Apply the mask to the image
img_rgba = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)

# Create a smooth feathering for the cutout edge
import scipy.ndimage as ndimage
mask2_smooth = ndimage.gaussian_filter(mask2 * 255.0, sigma=2)
img_rgba[:,:,3] = np.clip(mask2_smooth, 0, 255).astype('uint8')

cv2.imwrite(r"d:\fishcart\assets\header_fish_nobg.png", img_rgba)
print("Saved GrabCut background removed image")
