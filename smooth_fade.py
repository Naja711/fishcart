from PIL import Image
import numpy as np

img = Image.open(r"d:\fishcart\fishh.jpg").convert("RGBA")
data = np.array(img).astype(np.float32)

h, w = data.shape[:2]

Y, X = np.ogrid[:h, :w]
cy, cx = h / 2, w / 2

# We want a very smooth ellipse that perfectly fades out the corners and edges
dist = np.sqrt(((X - cx) / (w/2))**2 + ((Y - cy) / (h/2))**2)

# Fade out smoothly:
# distance 0 to 0.5 is perfectly opaque
# distance 0.5 to 0.95 smoothly fades to transparent
alpha = np.clip((0.95 - dist) / 0.45, 0, 1) * 255

data[:,:,3] = alpha
img_out = Image.fromarray(data.astype(np.uint8))
img_out.save(r"d:\fishcart\assets\header_fish2_nobg.png")
print("Saved soft-faded fish image")
