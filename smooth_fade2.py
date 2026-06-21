from PIL import Image, ImageEnhance
import numpy as np
import scipy.ndimage as ndimage

img = Image.open(r"d:\fishcart\fishh.jpg").convert("RGBA")

# Increase sharpness to improve quality
enhancer = ImageEnhance.Sharpness(img)
img = enhancer.enhance(1.8)

data = np.array(img).astype(np.float32)
h, w = data.shape[:2]

# Create a mask that is fully opaque in the center and transparent at the edges
mask = np.zeros((h, w), dtype=np.float32)
# Leave a border of 30 pixels
border_y = int(h * 0.08)
border_x = int(w * 0.08)
mask[border_y:h-border_y, border_x:w-border_x] = 255.0

# Aggressively blur the mask to create a very smooth feather
mask_blurred = ndimage.gaussian_filter(mask, sigma=25)

data[:,:,3] = np.clip(mask_blurred, 0, 255)
img_out = Image.fromarray(data.astype(np.uint8))
img_out.save(r"d:\fishcart\assets\header_fish2_nobg.png")
print("Saved high-quality edge-faded fish image")
