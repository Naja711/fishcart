import os
import re

meat_file = r"d:\fishcart\meat.html"
chicken_file = r"d:\fishcart\chicken.html"

with open(meat_file, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Replace titles and breadcrumbs
html = html.replace("All Meat Items", "All Chicken Items")
html = html.replace("Home</a> &gt; <span>Meat</span>", "Home</a> &gt; <span>Chicken</span>")
html = html.replace("premium meats", "premium chicken")
html = html.replace("best meat for your needs", "best chicken for your needs")
html = html.replace("All Meat", "All Chicken")
html = html.replace('alt="Fresh Meat Header"', 'alt="Fresh Chicken Header"')

# Change header image to chicken
# Let's use assets/cat_chicken.png or chicken.jpg from the directory.
html = html.replace('assets/header_meeaat_nobg.png?v=2', 'assets/cat_chicken.png')

# 2. Add Chicken to the sidebar navigation.
sidebar_item_meat = """        <a href="meat.html" class="nav-item active">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v4l3 3"></path></svg>
          Meat
        </a>"""

sidebar_item_chicken = """        <a href="chicken.html" class="nav-item active">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s-2.5-3-2.5-8c0-5 3-9 3-9a3 3 0 0 0-6 0c0 0 3 4 3 9 0 5-2.5 8-2.5 8"></path></svg>
          Chicken
        </a>"""

# In chicken.html, Meat is no longer active, Chicken is active.
html = html.replace('href="meat.html" class="nav-item active"', 'href="meat.html" class="nav-item"')

# Insert chicken after meat in the sidebar
html = html.replace(
    """        <a href="meat.html" class="nav-item">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v4l3 3"></path></svg>
          Meat
        </a>""",
    """        <a href="meat.html" class="nav-item">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><path d="M12 8v4l3 3"></path></svg>
          Meat
        </a>
""" + sidebar_item_chicken
)

# 3. Replace the product grid
grid_match = re.search(r'(<div class="product-grid">)(.*?)(</div>\s*</div>\s*<!-- Right Sidebar)', html, flags=re.DOTALL)
if grid_match:
    grid_start = grid_match.group(1)
    grid_end = grid_match.group(3)
    
    items = [
        {"name": "Chicken", "img": "chicken_1.jpeg", "price": "180", "unit": "kg"},
        {"name": "Cock (Male)", "img": "chicken_2.jpeg", "price": "220", "unit": "kg"},
        {"name": "Boneless", "img": "chicken_3.jpeg", "price": "250", "unit": "kg"},
        {"name": "Chicken Liver & Kidney", "img": "chicken_4.jpeg", "price": "140", "unit": "kg"}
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
                <div class="product-price">₹{item['price']}<span>/{item['unit']}</span></div>
                <button class="add-btn">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
                  Add
                </button>
              </div>
            </div>
          </div>\\n'''
    new_grid += "        " + grid_end
    
    html = html[:grid_match.start()] + new_grid + html[grid_match.end():]

with open(chicken_file, "w", encoding="utf-8") as f:
    f.write(html)

print("chicken.html generated successfully!")
