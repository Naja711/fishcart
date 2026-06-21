import re

with open(r"d:\fishcart\meat.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Title and headers
html = html.replace("<title>Fishcart - All Fish Items</title>", "<title>Fishcart - All Meat Items</title>")
html = html.replace("Home &nbsp; > &nbsp; Fish", "Home &nbsp; > &nbsp; Meat")
html = html.replace("<h1>All Fish Items</h1>", "<h1>All Meat Items</h1>")
html = html.replace("Explore our wide variety of fresh fish sourced daily", "Explore our wide variety of premium meats sourced daily")

# 2. Header image
html = html.replace("assets/header_fish_nobg.png?v=5", "assets/beef_chunks.jpg")
html = html.replace('alt="Fresh Fish Header"', 'alt="Fresh Meat Header"')

# 3. Top tabs
html = html.replace("<h4>All Fish</h4>", "<h4>All Meats</h4>")
html = html.replace("<h4>Grill Fishes</h4>", "<h4>BBQ & Grill</h4>")
html = html.replace("<h4>Curry Fishes</h4>", "<h4>Curry Cuts</h4>")

# 4. Filters sidebar
html = html.replace("Grill Fishes", "BBQ & Grill")
html = html.replace("Curry Fishes", "Curry Cuts")
html = html.replace("Steak Cuts", "Mince & Keema")
html = html.replace("Whole Fish", "Bone-in")
html = html.replace("Fillets", "Boneless")

html = html.replace("About Fish", "About Meat")
html = html.replace("Our fish is handpicked", "Our meat is handpicked")
html = html.replace("Fish is a great source", "Meat is a great source")

# Swap active sidebar item
html = html.replace('<li class="sidebar-item active">\n        <div class="sidebar-icon">🐟</div>\n        <div class="sidebar-text">Fish</div>\n      </li>', '<li class="sidebar-item">\n        <div class="sidebar-icon">🐟</div>\n        <div class="sidebar-text">Fish</div>\n      </li>')
html = html.replace('<li class="sidebar-item">\n        <div class="sidebar-icon">🥩</div>\n        <div class="sidebar-text">Meat</div>\n      </li>', '<li class="sidebar-item active">\n        <div class="sidebar-icon">🥩</div>\n        <div class="sidebar-text">Meat</div>\n      </li>')

# 5. Product Grid replacement
start_idx = html.find('<div class="product-grid">')
end_idx = html.find('</main>', start_idx)

if start_idx != -1 and end_idx != -1:
    grid_html = '<div class="product-grid">\n'
    products = [
        ("Beef Chunks", "beef_chunks.jpg", "United Kingdom • Cubes", "High in Iron", "£12.99 / kg"),
        ("Boar Meat (Boneless)", "boar_meat_bonless.jpg", "Scotland • Boneless", "Lean Protein", "£18.50 / kg"),
        ("Boar Meat (Bone-in)", "boar_meat_with_bone.jpg", "Scotland • Bone-in", "Rich Flavor", "£15.99 / kg"),
        ("Buffalo", "buffalo.jpg", "Local • Fresh", "High Protein", "£11.50 / kg"),
        ("Deer Meat (Venison)", "deer_meat.jpg", "New Zealand • Premium", "Low Fat", "£24.99 / kg"),
        ("Lamb", "lamb.jpg", "Wales • Tender", "Rich in B12", "£14.99 / kg"),
        ("Rabbit", "rabbit.jpg", "Local • Whole", "Lean Meat", "£9.99 / kg"),
        ("Mutton Liver, Heart & Kidney", "mutton_liver_heart_kidney.jpg", "United Kingdom • Offal", "Nutrient Dense", "£6.50 / kg"),
        ("Mutton Leg", "mutton_leg.jpg", "United Kingdom • Bone-in", "Great for Roasts", "£16.50 / kg")
    ]
    
    for i, (title, img, meta, badge, price) in enumerate(products):
        badge_class = "badge-blue" if i % 2 == 0 else "badge-light-blue"
        grid_html += f'''            <div class="product-card">
              <button class="btn-wishlist"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></button>
              <div class="product-img-container">
                <img src="assets/{img}" alt="{title}">
              </div>
              <div class="product-info">
                <h4 class="product-title">{title}</h4>
                <div class="product-meta">{meta}</div>
                <div class="product-badge {badge_class}">{badge}</div>
                <div class="product-footer">
                  <div class="product-price">{price.split()[0]} <span class="unit"> {price.split(' ', 1)[1]}</span></div>
                  <a href="#" class="view-details">View Details →</a>
                </div>
              </div>
            </div>\n'''
    
    grid_html += '          </div>\n        '
    html = html[:start_idx] + grid_html + html[end_idx:]

with open(r"d:\fishcart\meat.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Successfully generated meat.html")
