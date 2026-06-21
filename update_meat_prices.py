import re

meat_file = r"d:\fishcart\meat.html"

with open(meat_file, "r", encoding="utf-8") as f:
    html = f.read()

# Replace prices for Meat items based on the new price list
replacements = [
    (r'<h4 class="product-title">Beef Chunks</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Beef Chunks</h4>\n                <div class="product-meta">United Kingdom • Cubes</div>\n                <div class="product-badge badge-blue">High in Iron</div>\n                <div class="product-footer">\n                  <div class="product-price">£12.50 <span'),
    (r'<h4 class="product-title">Boar Meat \(Boneless\)</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Boar Meat (Boneless)</h4>\n                <div class="product-meta">Scotland • Boneless</div>\n                <div class="product-badge badge-light-blue">Lean Protein</div>\n                <div class="product-footer">\n                  <div class="product-price">£9.80 <span'),
    (r'<h4 class="product-title">Boar Meat \(Bone-in\)</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Boar Meat (Bone-in)</h4>\n                <div class="product-meta">Scotland • Bone-in</div>\n                <div class="product-badge badge-blue">Rich Flavor</div>\n                <div class="product-footer">\n                  <div class="product-price">£9.20 <span'),
    (r'<h4 class="product-title">Buffalo</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Buffalo</h4>\n                <div class="product-meta">Local • Fresh</div>\n                <div class="product-badge badge-light-blue">High Protein</div>\n                <div class="product-footer">\n                  <div class="product-price">£16.80 <span'),
    (r'<h4 class="product-title">Deer Meat \(Venison\)</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Deer Meat (Venison)</h4>\n                <div class="product-meta">New Zealand • Premium</div>\n                <div class="product-badge badge-blue">Low Fat</div>\n                <div class="product-footer">\n                  <div class="product-price">£13.75 <span'),
    (r'<h4 class="product-title">Lamb</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Lamb</h4>\n                <div class="product-meta">Wales • Tender</div>\n                <div class="product-badge badge-light-blue">Rich in B12</div>\n                <div class="product-footer">\n                  <div class="product-price">£12.70 <span'),
    (r'<h4 class="product-title">Rabbit</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Rabbit</h4>\n                <div class="product-meta">Local • Whole</div>\n                <div class="product-badge badge-blue">Lean Meat</div>\n                <div class="product-footer">\n                  <div class="product-price">£12.50 <span'),
    (r'<h4 class="product-title">Mutton Liver, Heart & Kidney</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Mutton Liver, Heart & Kidney</h4>\n                <div class="product-meta">United Kingdom • Offal</div>\n                <div class="product-badge badge-light-blue">Nutrient Dense</div>\n                <div class="product-footer">\n                  <div class="product-price">£6.40 <span'),
    (r'<h4 class="product-title">Mutton Leg</h4>\s*<div class="product-meta">.*?<div class="product-price">.*?<span', r'<h4 class="product-title">Mutton Leg</h4>\n                <div class="product-meta">United Kingdom • Bone-in</div>\n                <div class="product-badge badge-blue">Great for Roasts</div>\n                <div class="product-footer">\n                  <div class="product-price">£12.30 <span')
]

for pattern, replacement in replacements:
    html = re.sub(pattern, replacement, html, flags=re.DOTALL)

with open(meat_file, "w", encoding="utf-8") as f:
    f.write(html)

print("Meat prices updated successfully!")
