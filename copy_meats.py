import os
import shutil

src_dir = r"d:\fishcart"
dst_dir = r"d:\fishcart\assets"

images = [
    "beef chunks.jpg",
    "boar meat bonless.jpg",
    "boar meat with bone.jpg",
    "buffalo.jpg",
    "deer meat.jpg",
    "lamb.jpg",
    "rabbit.jpg",
    "mutton liver heart kidney.jpg",
    "mutton leg.jpg"
]

for img in images:
    src_path = os.path.join(src_dir, img)
    new_name = img.replace(" ", "_")
    dst_path = os.path.join(dst_dir, new_name)
    if os.path.exists(src_path):
        shutil.copy2(src_path, dst_path)
        print(f"Copied {img} to {new_name}")
    else:
        print(f"Missing {img}")
