import os

template_path = r"d:\fishcart\product_template.html"

with open(template_path, "r", encoding="utf-8") as f:
    html = f.read()

# Fix CSS to prevent squishing
html = html.replace('.details-hero {\n      position: relative;\n      height: 400px;', '.details-hero {\n      position: relative;\n      height: 400px;\n      flex-shrink: 0;')
html = html.replace('.details-gallery {\n      display: flex;', '.details-gallery {\n      display: flex;\n      flex-shrink: 0;')

with open(template_path, "w", encoding="utf-8") as f:
    f.write(html)

print("Fixed flex-shrink in template!")
