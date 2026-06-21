import re
html = open(r'd:\fishcart\fish.html', 'r', encoding='utf-8').read()
pattern = r'<div class="product-card">.*?<img src="(.*?)".*?<h4 class="product-title">(.*?)</h4>.*?<div class="product-meta">(.*?)</div>.*?<div class="product-price">(.*?) <span class="unit"> / (.*?)</span></div>.*?<a href="(.*?)" class="view-details">'
matches = re.findall(pattern, html, flags=re.DOTALL)
print("Matches in fish.html:", len(matches))
if len(matches) > 0:
    print(matches[0])
