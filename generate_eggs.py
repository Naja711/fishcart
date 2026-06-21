import os
import re

chicken_file = r"d:\fishcart\chicken.html"
eggs_file = r"d:\fishcart\eggs.html"

with open(chicken_file, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Update text from Chicken to Eggs
html = html.replace("All Chicken Items", "All Egg Items")
html = html.replace("Home</a> &gt; <span>Chicken</span>", "Home</a> &gt; <span>Eggs</span>")
html = html.replace("premium chicken", "premium eggs")
html = html.replace("best chicken for your needs", "best eggs for your needs")
html = html.replace("All Chicken", "All Eggs")
html = html.replace('alt="Fresh Chicken Header"', 'alt="Fresh Eggs Header"')

# Let's use assets/cat_eggs.png for the header image
html = html.replace('assets/cat_chicken.png', 'assets/cat_eggs.png')

# 2. Update sidebar active state
# In chicken.html, Chicken is active, Eggs is not.
html = html.replace(
    '''<a href="chicken.html" class="nav-item active">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s-2.5-3-2.5-8c0-5 3-9 3-9a3 3 0 0 0-6 0c0 0 3 4 3 9 0 5-2.5 8-2.5 8"></path></svg>
          Chicken
        </a>''',
    '''<a href="chicken.html" class="nav-item">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s-2.5-3-2.5-8c0-5 3-9 3-9a3 3 0 0 0-6 0c0 0 3 4 3 9 0 5-2.5 8-2.5 8"></path></svg>
          Chicken
        </a>'''
)

html = html.replace(
    '''<a href="#" class="nav-item">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="6"></circle></svg>
          Eggs
        </a>''',
    '''<a href="eggs.html" class="nav-item active">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="6"></circle></svg>
          Eggs
        </a>'''
)

# 3. Replace the product grid
match = re.search(r'(<div class="product-grid">)(.*?)(</main>)', html, flags=re.DOTALL)
if match:
    grid_start = match.group(1)
    grid_end = match.group(3)
    
    items = [
        {"name": "Quail Egg (12 Nos/Box)", "img": "quail_egg.jpg", "price": "6.40", "unit": "box", "meta": "Farm Fresh • 12 Nos", "badge": "High Protein"},
        {"name": "Duck Egg (20 Nos/Tray)", "img": "duck_egg.jpg", "price": "12.99", "unit": "tray", "meta": "Farm Fresh • 20 Nos", "badge": "Rich Flavor"},
        {"name": "Chicken Egg (12 Nos/Box)", "img": "chicken_egg.jpg", "price": "5.50", "unit": "box", "meta": "Farm Fresh • 12 Nos", "badge": "Daily Essential"}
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

html = html.replace("Showing 1-3 of 3 items", "Showing 1-3 of 3 items")

with open(eggs_file, "w", encoding="utf-8") as f:
    f.write(html)

print("eggs.html successfully generated with the egg items!")
