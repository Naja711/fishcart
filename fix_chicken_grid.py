import re

chicken_file = r"d:\fishcart\chicken.html"

with open(chicken_file, "r", encoding="utf-8") as f:
    html = f.read()

# Replace everything inside <div class="product-grid">...</div>
# We can find the start of product-grid, and the end just before </main>
match = re.search(r'(<div class="product-grid">)(.*?)(</main>)', html, flags=re.DOTALL)
if match:
    grid_start = match.group(1)
    grid_end = match.group(3)
    
    items = [
        {"name": "Cock (Paovan kozhi)", "img": "chicken_full.jpg", "price": "12.50", "unit": "kg", "meta": "United Kingdom • Whole", "badge": "Farm Fresh"},
        {"name": "Boneless Chicken", "img": "boneless_chicken.jpg", "price": "14.50", "unit": "kg", "meta": "United Kingdom • Boneless", "badge": "High Protein"},
        {"name": "Chicken Parts (Heart, Liver, Gizzard)", "img": "chicken_liver.jpg", "price": "9.50", "unit": "kg", "meta": "United Kingdom • Offal", "badge": "Nutrient Dense"}
    ]
    
    new_grid = grid_start + "\\n"
    for item in items:
        new_grid += f'''            <div class="product-card">
              <button class="btn-wishlist"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></button>
              <div class="product-img-container">
                <img src="assets/{item['img']}" alt="{item['name']}">
              </div>
              <div class="product-info">
                <h4 class="product-title">{item['name']}</h4>
                <div class="product-meta">{item['meta']}</div>
                <div class="product-badge badge-blue">{item['badge']}</div>
                <div class="product-footer">
                  <div class="product-price">£{item['price']} <span class="unit"> / {item['unit']}</span></div>
                  <a href="#" class="view-details">View Details →</a>
                </div>
              </div>
            </div>\\n'''
    new_grid += "          </div>\n        " + grid_end
    
    html = html[:match.start()] + new_grid + html[match.end():]

# Ensure the "Showing 1-12 of 120+ items" is updated to "Showing 1-3 of 3 items"
html = html.replace("Showing 1-12 of 120+ items", "Showing 1-3 of 3 items")

with open(chicken_file, "w", encoding="utf-8") as f:
    f.write(html)

print("chicken.html successfully updated with the correct chicken items.")
