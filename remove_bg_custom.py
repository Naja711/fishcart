import numpy as np
from PIL import Image

def remove_white_bg(img_path, out_path):
    img = Image.open(img_path).convert("RGBA")
    data = np.array(img)
    
    h, w = data.shape[:2]
    
    r, g, b, a = data[:,:,0], data[:,:,1], data[:,:,2], data[:,:,3]
    avg = (r.astype(int) + g.astype(int) + b.astype(int)) / 3
    
    # Create luma alpha: makes bright ice transparent
    luma_alpha = np.clip(255 - (avg - 190) * (255 / (240 - 190)), 0, 255)
    
    # Create center mask to protect the fish body from becoming transparent
    Y, X = np.ogrid[:h, :w]
    cy, cx = h / 2, w / 2
    # Ellipse distance
    dist = ((X - cx) / (w * 0.40))**2 + ((Y - cy) / (h * 0.40))**2
    
    center_alpha = np.clip((1 - dist) * 4, 0, 1) * 255
    
    # Combine: center is opaque, edges rely on luma_alpha
    final_alpha = np.maximum(center_alpha, luma_alpha)
    
    # Force extreme edges to be transparent
    corner_mask = np.clip((1.2 - dist) * 4, 0, 1)
    final_alpha = (final_alpha * corner_mask).astype(np.uint8)
    
    data[:,:,3] = final_alpha
    
    img_out = Image.fromarray(data)
    img_out.save(out_path)
    print(f"Saved custom background removed image to {out_path}")

remove_white_bg(r"d:\fishcart\fish.jpg", r"d:\fishcart\assets\header_fish_nobg.png")
