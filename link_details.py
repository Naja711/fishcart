import re

files_to_update = {
    r"d:\fishcart\fish.html": [
        (r'<h4 class="product-title">Salmon</h4>(.*?)<a href="#" class="view-details">View Details →</a>', r'<h4 class="product-title">Salmon</h4>\1<a href="details_salmon.html" class="view-details">View Details →</a>'),
        (r'<h4 class="product-title">Tuna Steak</h4>(.*?)<a href="#" class="view-details">View Details →</a>', r'<h4 class="product-title">Tuna Steak</h4>\1<a href="details_tuna_steak.html" class="view-details">View Details →</a>')
    ],
    r"d:\fishcart\meat.html": [
        (r'<h4 class="product-title">Beef Chunks</h4>(.*?)<a href="#" class="view-details">View Details →</a>', r'<h4 class="product-title">Beef Chunks</h4>\1<a href="details_beef_chunks.html" class="view-details">View Details →</a>')
    ],
    r"d:\fishcart\chicken.html": [
        (r'<h4 class="product-title">Cock \(Paovan kozhi\)</h4>(.*?)<a href="#" class="view-details">View Details →</a>', r'<h4 class="product-title">Cock (Paovan kozhi)</h4>\1<a href="details_cock_paovan_kozhi.html" class="view-details">View Details →</a>')
    ],
    r"d:\fishcart\eggs.html": [
        (r'<h4 class="product-title">Duck Egg \(20 Nos/Tray\)</h4>(.*?)<a href="#" class="view-details">View Details →</a>', r'<h4 class="product-title">Duck Egg (20 Nos/Tray)</h4>\1<a href="details_duck_egg.html" class="view-details">View Details →</a>')
    ]
}

for file_path, replacements in files_to_update.items():
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()
    
    for pattern, replacement in replacements:
        html = re.sub(pattern, replacement, html, flags=re.DOTALL)
        
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)

print("Links updated!")
