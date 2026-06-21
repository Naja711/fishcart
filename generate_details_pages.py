import os

data = {
  "salmon": {
    "title": "Salmon",
    "subtitle": "Norway • Fillet",
    "price": "£16.00",
    "unit": "kg",
    "image": "assets/salmon.jpg",
    "origin": "Farm-raised in the cold, clear fjords of Norway, ensuring premium quality and taste.",
    "best_for": "Grilling, baking, pan-searing, and sushi.",
    "nutrition_protein": "20g",
    "nutrition_fat": "13g",
    "nutrition_calories": "208 kcal",
    "nutrition_extra_label": "Omega-3",
    "nutrition_extra_val": "High",
    "speciality": "Rich in Omega-3 fatty acids, excellent for heart health and brain function.",
    "famous_for": "Its vibrant orange color and buttery, melt-in-your-mouth texture.",
    "allergy": "Contains Fish. Free from shellfish, dairy, and gluten.",
    "how_to_cook": "Pan-sear skin-side down for 4 minutes until crispy, flip and cook for 2 more minutes. Serve with a squeeze of fresh lemon and dill."
  },
  "tuna_steak": {
    "title": "Tuna Steak",
    "subtitle": "Pacific • Thick Cut",
    "price": "£22.50",
    "unit": "kg",
    "image": "assets/tuna_steak.jpg",
    "origin": "Wild-caught from the deep waters of the Pacific Ocean.",
    "best_for": "Searing, grilling, and sashimi.",
    "nutrition_protein": "24g",
    "nutrition_fat": "1g",
    "nutrition_calories": "109 kcal",
    "nutrition_extra_label": "Omega-3",
    "nutrition_extra_val": "Moderate",
    "speciality": "Extremely lean protein source, perfect for fitness enthusiasts.",
    "famous_for": "Its dense, meaty texture that closely resembles a premium beef steak.",
    "allergy": "Contains Fish. Free from shellfish, dairy, and gluten.",
    "how_to_cook": "Season heavily with salt and pepper. Sear in a screaming hot pan with sesame oil for exactly 1 minute per side. The center should remain raw."
  },
  "beef_chunks": {
    "title": "Beef Chunks",
    "subtitle": "United Kingdom • Cubes",
    "price": "£12.50",
    "unit": "kg",
    "image": "assets/beef_chunks.jpg",
    "origin": "Sourced locally from grass-fed cattle in the United Kingdom.",
    "best_for": "Slow cooking, stews, curries, and braising.",
    "nutrition_protein": "26g",
    "nutrition_fat": "15g",
    "nutrition_calories": "250 kcal",
    "nutrition_extra_label": "Iron",
    "nutrition_extra_val": "High",
    "speciality": "Rich in Iron and Vitamin B12, crucial for red blood cell formation.",
    "famous_for": "Breaking down into incredibly tender, flavorful bites when slow-cooked.",
    "allergy": "100% Beef. No known allergens.",
    "how_to_cook": "Brown the chunks on high heat first, then slow-cook in a rich broth with carrots and potatoes on low heat for 3-4 hours until fork-tender."
  },
  "cock_paovan_kozhi": {
    "title": "Cock (Paovan kozhi)",
    "subtitle": "United Kingdom • Whole",
    "price": "£12.50",
    "unit": "kg",
    "image": "assets/chicken_full.jpg",
    "origin": "Free-range farms in the UK, raised with natural feed.",
    "best_for": "Traditional curries, roasting, and rich broths.",
    "nutrition_protein": "27g",
    "nutrition_fat": "14g",
    "nutrition_calories": "239 kcal",
    "nutrition_extra_label": "Calcium",
    "nutrition_extra_val": "Moderate",
    "speciality": "A firmer texture and a much deeper, richer flavor profile compared to regular broiler chicken.",
    "famous_for": "Being the absolute best choice for authentic, slow-simmered traditional country chicken curries.",
    "allergy": "100% Chicken. No known allergens.",
    "how_to_cook": "Cut into pieces and slow-cook in a traditional Indian or Sri Lankan curry base for 45-60 minutes to tenderize the meat and release its deep flavor."
  },
  "duck_egg": {
    "title": "Duck Egg (20 Nos/Tray)",
    "subtitle": "Farm Fresh • 20 Nos",
    "price": "£12.99",
    "unit": "tray",
    "image": "assets/duck_egg.jpg",
    "origin": "Sourced from free-roaming ducks on local UK farms.",
    "best_for": "Baking, frying, and rich custards.",
    "nutrition_protein": "9g",
    "nutrition_fat": "9.6g",
    "nutrition_calories": "130 kcal",
    "nutrition_extra_label": "Cholesterol",
    "nutrition_extra_val": "High",
    "speciality": "Larger yolks and thicker whites than chicken eggs, providing a richer, creamier taste.",
    "famous_for": "Being the secret ingredient for bakers to achieve fluffier cakes and richer pastries.",
    "allergy": "Contains Egg. Not suitable for egg allergy sufferers.",
    "how_to_cook": "Fry sunny-side up in a little butter on medium heat until the thick white is set but the large yolk remains perfectly runny."
  }
}

template_path = r"d:\fishcart\product_template.html"
with open(template_path, "r", encoding="utf-8") as f:
    template = f.read()

for id, p in data.items():
    html = template
    html = html.replace("{{TITLE}}", p["title"])
    html = html.replace("{{SUBTITLE}}", p["subtitle"])
    html = html.replace("{{PRICE}}", p["price"])
    html = html.replace("{{UNIT}}", p["unit"])
    html = html.replace("{{IMAGE}}", p["image"])
    html = html.replace("{{ORIGIN}}", p["origin"])
    html = html.replace("{{BEST_FOR}}", p["best_for"])
    html = html.replace("{{NUTRITION_PROTEIN}}", p["nutrition_protein"])
    html = html.replace("{{NUTRITION_FAT}}", p["nutrition_fat"])
    html = html.replace("{{NUTRITION_CALORIES}}", p["nutrition_calories"])
    html = html.replace("{{NUTRITION_EXTRA_LABEL}}", p["nutrition_extra_label"])
    html = html.replace("{{NUTRITION_EXTRA_VAL}}", p["nutrition_extra_val"])
    html = html.replace("{{SPECIALITY}}", p["speciality"])
    html = html.replace("{{FAMOUS_FOR}}", p["famous_for"])
    html = html.replace("{{ALLERGY}}", p["allergy"])
    html = html.replace("{{HOW_TO_COOK}}", p["how_to_cook"])
    
    file_name = f"d:\\fishcart\\details_{id}.html"
    with open(file_name, "w", encoding="utf-8") as out:
        out.write(html)
        print(f"Generated {file_name}")
