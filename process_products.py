from PIL import Image
import os

images_map = {
    "salmon.jpg": "prod_1_salmon.jpg",
    "sea bass.jpg": "prod_2_seabass.jpg",
    "mackerel.jpg": "prod_3_mackerel.jpg",
    "cod fillet.jpg": "prod_4_cod.jpg",
    "tuna steak.jpg": "prod_5_tuna.jpg",
    "tilapia.jpg": "prod_6_tilapia.jpg",
    "king prawns.jpg": "prod_7_prawns.jpg",
    "trout.jpg": "prod_8_trout.jpg"
}

target_ratio = 16.0 / 10.0
target_w = 800
target_h = int(target_w / target_ratio)

os.makedirs("assets", exist_ok=True)

for src, dest in images_map.items():
    if not os.path.exists(src):
        print(f"Skipping {src}, not found.")
        continue
    
    img = Image.open(src).convert("RGB")
    w, h = img.size
    
    # Calculate crop box to match target_ratio
    img_ratio = w / float(h)
    
    if img_ratio > target_ratio:
        # Image is too wide, crop horizontally
        new_w = int(h * target_ratio)
        left = (w - new_w) // 2
        top = 0
        right = left + new_w
        bottom = h
    else:
        # Image is too tall, crop vertically
        new_h = int(w / target_ratio)
        top = (h - new_h) // 2
        left = 0
        bottom = top + new_h
        right = w
        
    img_cropped = img.crop((left, top, right, bottom))
    
    # Resize high quality
    img_resized = img_cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    dest_path = os.path.join("assets", dest)
    img_resized.save(dest_path, "JPEG", quality=92)
    print(f"Saved {dest_path}")

print("Image processing complete.")
