import os
import re
import random

files = {
    "Fish": r"d:\fishcart\fish.html",
    "Meat": r"d:\fishcart\meat.html",
    "Chicken": r"d:\fishcart\chicken.html",
    "Eggs": r"d:\fishcart\eggs.html"
}

# Category-specific mock data generation logic
def generate_attributes(category_name, title, price_str):
    price = float(re.sub(r'[^0-9.]', '', price_str)) if price_str else 0.0
    attrs = f'data-price="{price}" '
    
    if category_name == "Fish":
        origin = random.choice(["Atlantic", "Pacific", "Indian Ocean", "Local River"])
        fish_type = random.choice(["Saltwater", "Freshwater"])
        cut = random.choice(["Whole", "Fillet", "Steak", "Slices"])
        weight = random.choice(["500g", "1kg", "2kg+"])
        attrs += f'data-origin="{origin}" data-fish-type="{fish_type}" data-cut-type="{cut}" data-weight="{weight}"'
    elif category_name == "Meat":
        if "beef" in title.lower(): animal = "Beef"
        elif "mutton" in title.lower() or "lamb" in title.lower(): animal = "Lamb/Mutton"
        elif "boar" in title.lower() or "deer" in title.lower() or "rabbit" in title.lower(): animal = "Game"
        else: animal = "Beef"
        
        cut = random.choice(["Bone-in", "Boneless", "Mince", "Cubes"])
        quality = random.choice(["Premium", "Standard", "Organic"])
        weight = random.choice(["500g", "1kg", "2kg+"])
        attrs += f'data-animal-type="{animal}" data-cut-type="{cut}" data-quality="{quality}" data-weight="{weight}"'
    elif category_name == "Chicken":
        chicken_type = random.choice(["Broiler", "Free Range", "Organic"])
        prep = random.choice(["Whole", "Curry Cut", "Boneless", "Wings"])
        weight = random.choice(["500g", "1kg"])
        attrs += f'data-chicken-type="{chicken_type}" data-preparation="{prep}" data-weight="{weight}"'
    elif category_name == "Eggs":
        egg_type = random.choice(["Chicken", "Duck", "Quail"])
        method = random.choice(["Free Range", "Organic", "Standard"])
        pack = random.choice(["6 Pack", "12 Pack", "30 Pack"])
        nutrition = random.choice(["Omega-3 Enriched", "Standard"])
        attrs += f'data-egg-type="{egg_type}" data-production-method="{method}" data-pack-size="{pack}" data-nutrition="{nutrition}"'
        
    return attrs

total_updated = 0

for cat_name, path in files.items():
    if not os.path.exists(path): continue
    
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()
    
    # Inject data attributes into product cards
    pattern = r'(<div class="product-card">)(.*?)(<h4 class="product-title">(.*?)</h4>)(.*?)(<div class="product-price">(.*?)\s*<span class="unit">)'
    
    def repl(m):
        start_tag = m.group(1)
        between_1 = m.group(2)
        title_tag = m.group(3)
        title = m.group(4)
        between_2 = m.group(5)
        price_tag = m.group(6)
        price_str = m.group(7)
        
        attrs = generate_attributes(cat_name, title, price_str)
        # Modify the start tag
        new_start = f'<div class="product-card" {attrs}>'
        
        return new_start + between_1 + title_tag + between_2 + price_tag
        
    new_html = re.sub(pattern, repl, html, flags=re.DOTALL)
    
    # Clear the hardcoded filter sidebar HTML and add the empty container for JS to fill
    sidebar_pattern = r'(<aside class="filters-sidebar">).*?(</aside>)'
    empty_sidebar = r'\1\n  <div id="dynamic-filters-container"></div>\n\2'
    new_html = re.sub(sidebar_pattern, empty_sidebar, new_html, flags=re.DOTALL)
    
    # Ensure script is linked before </body>
    if 'filter_engine.js' not in new_html:
        new_html = new_html.replace('</body>', '  <script src="filter_engine.js"></script>\n</body>')
        
    # Ensure id on products-main for sort to grab it
    if 'id="products-main-grid"' not in new_html:
        new_html = new_html.replace('<div class="product-grid">', '<div class="product-grid" id="products-main-grid">')
        
    # Ensure showing-text has an id
    if 'id="showing-text-count"' not in new_html:
         new_html = new_html.replace('<span class="showing-text">', '<span class="showing-text" id="showing-text-count">')

    # Ensure sort select has an id
    if 'id="sort-select-dropdown"' not in new_html:
         new_html = new_html.replace('<select class="sort-select">', '<select class="sort-select" id="sort-select-dropdown">')
         
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_html)
        
    total_updated += 1

print(f"Injected structured data attributes and filter engine into {total_updated} category pages.")
