import os
import re

# Remove the old dummy images if they exist
for i in range(1, 5):
    path = f"d:\\fishcart\\assets\\chicken_{i}.jpeg"
    if os.path.exists(path):
        os.remove(path)

chicken_file = r"d:\fishcart\chicken.html"

with open(chicken_file, "r", encoding="utf-8") as f:
    html = f.read()

# Replace the product grid
grid_match = re.search(r'(<div class="product-grid">)(.*?)(</div>\s*</div>\s*<!-- Right Sidebar)', html, flags=re.DOTALL)
if grid_match:
    grid_start = grid_match.group(1)
    grid_end = grid_match.group(3)
    
    items = [
        {"name": "Cock (Paovan kozhi)", "img": "chicken_full.jpg", "price": "12.50", "unit": "kg"},
        {"name": "Boneless Chicken", "img": "boneless_chicken.jpg", "price": "14.50", "unit": "kg"},
        {"name": "Chicken Parts (Heart, Liver, Gizzard)", "img": "chicken_liver.jpg", "price": "9.50", "unit": "kg"}
    ]
    
    new_grid = grid_start + "\\n"
    for item in items:
        new_grid += f'''          <div class="product-card">
            <div class="product-badge">Fresh</div>
            <div class="product-image">
              <img src="assets/{item['img']}" alt="{item['name']}">
              <button class="wishlist-btn" aria-label="Add to wishlist"><svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></button>
            </div>
            <div class="product-info">
              <h3 class="product-name">{item['name']}</h3>
              <p class="product-desc">Farm fresh {item['name'].lower()}, cleaned and packed.</p>
              <div class="product-bottom">
                <div class="product-price">£{item['price']}<span>/{item['unit']}</span></div>
                <button class="add-btn">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
                  Add
                </button>
              </div>
            </div>
          </div>\\n'''
    new_grid += "        " + grid_end
    
    html = html[:grid_match.start()] + new_grid + html[grid_match.end():]

# Also ensure we are using £ instead of ₹ in the tab-count or if we need to change currency symbols globally?
# The user might have £ for everything! Let's just fix it for chicken.html for now.

with open(chicken_file, "w", encoding="utf-8") as f:
    f.write(html)

print("chicken.html updated with 3 items and £ pricing!")
