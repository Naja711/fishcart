import re
import os

files = [
    r"d:\fishcart\fish.html",
    r"d:\fishcart\meat.html",
    r"d:\fishcart\chicken.html",
    r"d:\fishcart\eggs.html"
]

template_path = r"d:\fishcart\product_template.html"
with open(template_path, "r", encoding="utf-8") as f:
    template = f.read()

total_generated = 0

for file_path in files:
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()
    
    filename = os.path.basename(file_path).replace(".html", "")
    category_name = filename.capitalize()
    
    # We find all product cards.
    # We will also track replacements to update the original file's hrefs.
    pattern = r'<div class="product-card">.*?<img src="(.*?)".*?<h4 class="product-title">(.*?)</h4>.*?<div class="product-meta">(.*?)</div>.*?<div class="product-price">(.*?)\s*<span class="unit">\s*/\s*(.*?)</span></div>.*?<a href="(.*?)" class="view-details">'
    
    matches = re.findall(pattern, html, flags=re.DOTALL)
    
    new_html = html
    
    for match in matches:
        img_src = match[0]
        title = match[1]
        subtitle = match[2].strip()
        price = match[3].strip()
        unit = match[4].strip()
        old_link = match[5]
        
        # Create an ID from the title
        id_str = re.sub(r'[^a-zA-Z0-9]', '_', title.lower())
        id_str = re.sub(r'_+', '_', id_str).strip('_')
        details_filename = f"details_{id_str}.html"
        
        # --- Update the category HTML file to link to the new details page ---
        # Find the specific block to replace the href safely
        link_pattern = f'<a href="{old_link}" class="view-details">'
        new_link_html = f'<a href="{details_filename}" class="view-details">'
        new_html = new_html.replace(link_pattern, new_link_html, 1) # replace one by one
        
        # --- Populate template ---
        page_html = template
        page_html = page_html.replace("{{TITLE}}", title)
        page_html = page_html.replace("{{SUBTITLE}}", subtitle)
        page_html = page_html.replace("{{PRICE}}", price)
        page_html = page_html.replace("{{UNIT}}", unit)
        page_html = page_html.replace("{{IMAGE}}", img_src)
        page_html = page_html.replace("{{CATEGORY}}", category_name)
        page_html = page_html.replace("{{CATEGORY_URL}}", f"{filename}.html")
        
        page_html = page_html.replace("{{FISH_ACTIVE}}", "active" if category_name == "Fish" else "")
        page_html = page_html.replace("{{MEAT_ACTIVE}}", "active" if category_name == "Meat" else "")
        page_html = page_html.replace("{{CHICKEN_ACTIVE}}", "active" if category_name == "Chicken" else "")
        page_html = page_html.replace("{{EGGS_ACTIVE}}", "active" if category_name == "Eggs" else "")
        
        # Category-Specific Generic placeholders
        if category_name == "Fish":
            page_html = page_html.replace("{{ORIGIN_LABEL}}", "Catch From")
            page_html = page_html.replace("{{ORIGIN}}", "Wild-caught from deep ocean waters.")
            page_html = page_html.replace("{{BEST_FOR}}", "Curries, grilling, and frying.")
            page_html = page_html.replace("{{NUTRITION_PROTEIN}}", "22g Protein")
            page_html = page_html.replace("{{NUTRITION_FAT}}", "8g Fat (Omega-3s)")
            page_html = page_html.replace("{{NUTRITION_CALORIES}}", "150 kcal")
            page_html = page_html.replace("{{SPECIALITY}}", "Freshly caught and delivered on ice.")
            page_html = page_html.replace("{{FAMOUS_FOR}}", "Incredible taste and tender texture.")
            page_html = page_html.replace("{{ALLERGY}}", "Contains Fish.")
            page_html = page_html.replace("{{HOW_TO_COOK}}", "Cook thoroughly to 145°F.")
            page_html = page_html.replace("{{VIDEO1_URL}}", "https://www.youtube.com/embed/jZ_y-l84n0s")
            page_html = page_html.replace("{{VIDEO2_URL}}", "https://www.youtube.com/embed/e1XzUe4r30Y")
            page_html = page_html.replace("{{INSTRUCTIONS}}", "<li>Rinse fish thoroughly under cold water.</li><li>Pat dry with paper towels.</li><li>Season generously with salt, pepper, and lemon juice.</li><li>Sear in a hot pan with olive oil for 3-4 minutes per side until flaky.</li>")
        elif category_name == "Meat":
            page_html = page_html.replace("{{ORIGIN_LABEL}}", "Farm Origin")
            page_html = page_html.replace("{{ORIGIN}}", "Sourced from local premium ethical farms.")
            page_html = page_html.replace("{{BEST_FOR}}", "Steaks, slow roasting, and stews.")
            page_html = page_html.replace("{{NUTRITION_PROTEIN}}", "26g Protein")
            page_html = page_html.replace("{{NUTRITION_FAT}}", "15g Fat")
            page_html = page_html.replace("{{NUTRITION_CALORIES}}", "250 kcal")
            page_html = page_html.replace("{{SPECIALITY}}", "Aged perfectly for tenderness.")
            page_html = page_html.replace("{{FAMOUS_FOR}}", "Rich, deep flavor profile.")
            page_html = page_html.replace("{{ALLERGY}}", "No known allergens.")
            page_html = page_html.replace("{{HOW_TO_COOK}}", "Sear on high heat to lock in juices.")
            page_html = page_html.replace("{{VIDEO1_URL}}", "https://www.youtube.com/embed/AmC9SmCBUj4")
            page_html = page_html.replace("{{VIDEO2_URL}}", "https://www.youtube.com/embed/nsw0Px-Pho8")
            page_html = page_html.replace("{{INSTRUCTIONS}}", "<li>Let meat rest at room temperature for 30 minutes.</li><li>Season heavily with salt and coarse black pepper.</li><li>Heat cast-iron skillet until smoking.</li><li>Sear for 4-5 minutes per side for medium-rare.</li><li>Let rest for 5 minutes before slicing.</li>")
        elif category_name == "Chicken":
            page_html = page_html.replace("{{ORIGIN_LABEL}}", "Farm Source")
            page_html = page_html.replace("{{ORIGIN}}", "100% Free-range local poultry.")
            page_html = page_html.replace("{{BEST_FOR}}", "Baking, grilling, and curries.")
            page_html = page_html.replace("{{NUTRITION_PROTEIN}}", "31g Protein")
            page_html = page_html.replace("{{NUTRITION_FAT}}", "4g Fat")
            page_html = page_html.replace("{{NUTRITION_CALORIES}}", "165 kcal")
            page_html = page_html.replace("{{SPECIALITY}}", "No antibiotics, completely organic.")
            page_html = page_html.replace("{{FAMOUS_FOR}}", "Extremely lean and healthy.")
            page_html = page_html.replace("{{ALLERGY}}", "No known allergens.")
            page_html = page_html.replace("{{HOW_TO_COOK}}", "Cook thoroughly to 165°F.")
            page_html = page_html.replace("{{VIDEO1_URL}}", "https://www.youtube.com/embed/Z0oYjLItw70")
            page_html = page_html.replace("{{VIDEO2_URL}}", "https://www.youtube.com/embed/t8k71Qw-Ks8")
            page_html = page_html.replace("{{INSTRUCTIONS}}", "<li>Marinate chicken in yogurt, garlic, and spices for 2 hours.</li><li>Preheat oven or grill to 375°F (190°C).</li><li>Cook until internal temperature reaches 165°F (74°C).</li><li>Let rest for 3 minutes.</li>")
        else: # Eggs
            page_html = page_html.replace("{{ORIGIN_LABEL}}", "Farm Fresh Source")
            page_html = page_html.replace("{{ORIGIN}}", "Daily fresh from free-roaming hens.")
            page_html = page_html.replace("{{BEST_FOR}}", "Breakfast, baking, and boiling.")
            page_html = page_html.replace("{{NUTRITION_PROTEIN}}", "6g Protein")
            page_html = page_html.replace("{{NUTRITION_FAT}}", "5g Fat")
            page_html = page_html.replace("{{NUTRITION_CALORIES}}", "70 kcal")
            page_html = page_html.replace("{{SPECIALITY}}", "Rich, golden yolks.")
            page_html = page_html.replace("{{FAMOUS_FOR}}", "Unmatched freshness.")
            page_html = page_html.replace("{{ALLERGY}}", "Contains Egg.")
            page_html = page_html.replace("{{HOW_TO_COOK}}", "Boil, fry, or poach as desired.")
            page_html = page_html.replace("{{VIDEO1_URL}}", "https://www.youtube.com/embed/PUP7U5vTMM0")
            page_html = page_html.replace("{{VIDEO2_URL}}", "https://www.youtube.com/embed/qYXnZlqC3Hk")
            page_html = page_html.replace("{{INSTRUCTIONS}}", "<li>Bring a pot of water to a gentle boil.</li><li>Carefully lower eggs into water.</li><li>Boil for 6 minutes for soft boiled, 9 for hard boiled.</li><li>Transfer immediately to an ice bath for 5 minutes before peeling.</li>")
        
        # Save details page
        details_filepath = os.path.join(r"d:\fishcart", details_filename)
        with open(details_filepath, "w", encoding="utf-8") as out:
            out.write(page_html)
            
        total_generated += 1
        
    # Write the updated category HTML file back
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(new_html)

print(f"Regenerated {total_generated} pages and permanently updated category links.")
