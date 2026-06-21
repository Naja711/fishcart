import os

dummy_pages = [
    ("how_to_cook.html", "How to Cook Guide"),
    ("benefits.html", "Health Benefits"),
    ("our_stories.html", "Our Stories"),
    ("about_us.html", "About Fishcart")
]

base_html = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Fishcart - {{TITLE}}</title>
  <style>
    body { font-family: sans-serif; padding: 40px; text-align: center; }
    h1 { color: #0057FF; }
    a { color: #0057FF; text-decoration: none; font-weight: bold; }
  </style>
</head>
<body>
  <h1>{{TITLE}}</h1>
  <p>This is a placeholder page for future CMS integration.</p>
  <a href="index.html">← Back to Home</a>
</body>
</html>
'''

for filename, title in dummy_pages:
    filepath = os.path.join(r"d:\fishcart", filename)
    html = base_html.replace("{{TITLE}}", title)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(html)

print("Created placeholder pages for navigation.")
