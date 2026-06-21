import os
import re

template_path = r"d:\fishcart\product_template.html"

with open(template_path, "r", encoding="utf-8") as f:
    html = f.read()

# 1. Add ID to the main hero image
html = html.replace('<img src="{{IMAGE}}" alt="{{TITLE}}">', '<img id="main-hero-img" src="{{IMAGE}}" alt="{{TITLE}}">')

# 2. Add Gallery CSS
gallery_css = '''
    .details-gallery {
      display: flex;
      gap: 15px;
      margin-bottom: 30px;
      overflow-x: auto;
      padding-bottom: 10px;
    }
    
    .gallery-img {
      width: 120px;
      height: 80px;
      object-fit: cover;
      border-radius: 8px;
      cursor: pointer;
      opacity: 0.6;
      border: 2px solid transparent;
      transition: all 0.2s ease;
    }
    
    .gallery-img:hover {
      opacity: 0.9;
      transform: translateY(-2px);
    }
    
    .gallery-img.active {
      opacity: 1;
      border-color: #0047b3;
      box-shadow: 0 4px 10px rgba(0,71,179,0.3);
    }
'''
html = html.replace("</style>", gallery_css + "\n  </style>")

# 3. Add Gallery HTML right after the HERO SECTION
gallery_html = '''
      <!-- IMAGE GALLERY -->
      <div class="details-gallery">
        <img src="{{IMAGE}}" alt="{{TITLE}} view 1" class="gallery-img active" onclick="changeHeroImage(this.src, this)">
        <img src="{{IMAGE}}" alt="{{TITLE}} view 2" class="gallery-img" onclick="changeHeroImage(this.src, this)">
        <img src="{{IMAGE}}" alt="{{TITLE}} view 3" class="gallery-img" onclick="changeHeroImage(this.src, this)">
        <img src="{{IMAGE}}" alt="{{TITLE}} view 4" class="gallery-img" onclick="changeHeroImage(this.src, this)">
      </div>
'''
html = html.replace('</div>\n      \n      <!-- DETAILS CONTENT -->', '</div>\n      ' + gallery_html + '\n      <!-- DETAILS CONTENT -->')

# 4. Add JS function before </body>
js_script = '''
  <script>
    function changeHeroImage(src, element) {
      document.getElementById('main-hero-img').src = src;
      document.querySelectorAll('.gallery-img').forEach(img => img.classList.remove('active'));
      element.classList.add('active');
    }
  </script>
'''
html = html.replace("</body>", js_script + "\n</body>")

with open(template_path, "w", encoding="utf-8") as f:
    f.write(html)

print("Template updated with gallery!")
