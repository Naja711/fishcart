from PIL import Image, ImageEnhance
import numpy as np
import os

def process_image(img_path, output_path):
    # 1. Open original image
    img = Image.open(img_path).convert("RGBA")
    
    # Enhance sharpness
    enhancer = ImageEnhance.Sharpness(img)
    img = enhancer.enhance(1.8)
    
    w, h = img.size
    
    # 2. First pass: fade the original image edges so it blends into the blue background
    pixels = np.array(img)
    fade_inner = int(w * 0.15)
    
    for x in range(fade_inner):
        alpha = int((x / fade_inner) * 255)
        pixels[:, x, 3] = np.minimum(pixels[:, x, 3], alpha)
    for x in range(w - fade_inner, w):
        alpha = int(((w - x) / fade_inner) * 255)
        pixels[:, x, 3] = np.minimum(pixels[:, x, 3], alpha)
    for y in range(fade_inner):
        alpha = int((y / fade_inner) * 255)
        pixels[y, :, 3] = np.minimum(pixels[y, :, 3], alpha)
    for y in range(h - fade_inner, h):
        alpha = int(((h - y) / fade_inner) * 255)
        pixels[y, :, 3] = np.minimum(pixels[y, :, 3], alpha)
        
    img_faded = Image.fromarray(pixels)
    
    # 3. Create a blueish background image (#e8f2ff)
    blue_bg = Image.new("RGBA", (w, h), (232, 242, 255, 255))
    
    # 4. Paste the faded fish onto the blue background
    blue_bg.paste(img_faded, (0, 0), img_faded)
    
    # 5. Now fade the edges of the blue background to transparent so it blends into the webpage
    final_pixels = np.array(blue_bg)
    fade_outer_x = int(w * 0.25)
    fade_outer_y = int(h * 0.25)
    
    for x in range(fade_outer_x):
        alpha = int((x / fade_outer_x) * 255)
        final_pixels[:, x, 3] = np.minimum(final_pixels[:, x, 3], alpha)
    for x in range(w - fade_outer_x, w):
        alpha = int(((w - x) / fade_outer_x) * 255)
        final_pixels[:, x, 3] = np.minimum(final_pixels[:, x, 3], alpha)
    for y in range(fade_outer_y):
        alpha = int((y / fade_outer_y) * 255)
        final_pixels[y, :, 3] = np.minimum(final_pixels[y, :, 3], alpha)
    for y in range(h - fade_outer_y, h):
        alpha = int(((h - y) / fade_outer_y) * 255)
        final_pixels[y, :, 3] = np.minimum(final_pixels[y, :, 3], alpha)
        
    # Smooth corners radially
    for y in range(h):
        for x in range(w):
            dx = min(x, w - x) / fade_outer_x if min(x, w - x) < fade_outer_x else 1.0
            dy = min(y, h - y) / fade_outer_y if min(y, h - y) < fade_outer_y else 1.0
            if dx < 1.0 and dy < 1.0:
                dist = np.sqrt((1 - dx)**2 + (1 - dy)**2)
                alpha_factor = max(0, 1 - dist)
                final_pixels[y, x, 3] = int(final_pixels[y, x, 3] * alpha_factor)

    result_img = Image.fromarray(final_pixels)
    result_img.save(output_path, format="PNG")
    print(f"Saved blue-blended image to {output_path}")

if __name__ == "__main__":
    input_file = r"d:\fishcart\fish.jpg"
    output_file = r"d:\fishcart\assets\header_fish.png"
    if os.path.exists(input_file):
        process_image(input_file, output_file)
    else:
        print(f"Error: {input_file} not found.")
