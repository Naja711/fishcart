import os

homepage_path = r"d:\fishcart\index.html"

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Fishcart - Shop Display</title>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --primary-blue: #0057FF;
      --light-blue: #EAF2FF;
      --border-color: #E5E7EB;
      --text-main: #1F2937;
      --text-light: #6B7280;
      --bg-color: #F8FAFC;
    }

    * { box-sizing: border-box; }

    body {
      background-color: var(--bg-color);
      font-family: 'Inter', sans-serif;
      color: var(--text-main);
      margin: 0;
      /* Densely packed base font size for TV scaling (~80%) */
      font-size: 13px;
      overflow: hidden; /* STRICT SINGLE SCREEN REQUIREMENT */
      height: 100vh;
      width: 100vw;
    }

    /* Remove default link styling */
    a { text-decoration: none; color: inherit; }

    /* Main Dashboard Layout */
    .tv-dashboard {
      display: flex;
      flex-direction: column;
      height: 100%;
      padding: 12px;
      gap: 12px;
    }

    /* Common Card Style */
    .dash-card {
      background: white;
      border: 1px solid var(--border-color);
      border-radius: 8px;
      padding: 12px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.03);
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .card-title {
      font-size: 0.9rem;
      font-weight: 700;
      color: var(--primary-blue);
      margin: 0 0 8px 0;
      display: flex;
      align-items: center;
      gap: 6px;
    }

    /* --- ROW 1: TOP AREA (Hero & Categories) --- */
    .row-top {
      display: grid;
      grid-template-columns: 3fr 4.5fr;
      gap: 12px;
      flex: 3; /* Allocate vertical space proportional to content */
    }

    /* Hero Banner */
    .hero-banner {
      background: linear-gradient(135deg, var(--primary-blue) 0%, #003ECC 100%);
      color: white;
      padding: 24px;
      display: flex;
      flex-direction: column;
      justify-content: center;
      position: relative;
    }
    .hero-banner h1 { font-size: 2.2rem; margin: 0 0 8px 0; font-weight: 800; line-height: 1.1; letter-spacing: -1px; }
    .hero-banner p { font-size: 0.9rem; margin: 0; opacity: 0.9; }
    .hero-banner .logo { position: absolute; top: 12px; right: 12px; font-weight: 800; font-size: 1rem; color: rgba(255,255,255,0.8); }

    /* Category Grid */
    .cat-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 12px;
    }
    .cat-card {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 16px;
      background: white;
      border: 1px solid var(--border-color);
      border-radius: 8px;
      transition: transform 0.2s;
    }
    .cat-card img { width: 80%; max-height: 100px; object-fit: contain; margin-bottom: 12px; }
    .cat-card h3 { font-size: 1.2rem; margin: 0 0 4px 0; font-weight: 800; }
    .cat-card p { font-size: 0.75rem; color: var(--text-light); margin: 0; }

    /* --- ROW 2: MIDDLE AREA (Videos, Benefits, Testimonials) --- */
    .row-middle {
      display: grid;
      grid-template-columns: 2fr 1.5fr 1.5fr;
      gap: 12px;
      flex: 3;
    }

    /* Videos */
    .video-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      flex: 1;
    }
    .video-item {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .video-iframe-container {
      position: relative;
      width: 100%;
      padding-bottom: 56.25%; /* 16:9 */
      border-radius: 6px;
      overflow: hidden;
      background: black;
    }
    .video-iframe-container iframe { position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: 0; }
    .video-item p { margin: 0; font-size: 0.8rem; font-weight: 600; text-align: center; }

    /* Benefits */
    .benefits-list { display: flex; flex-direction: column; gap: 10px; flex: 1; justify-content: center; }
    .benefit-item { display: flex; align-items: flex-start; gap: 8px; }
    .benefit-item svg { width: 16px; height: 16px; color: #10B981; flex-shrink: 0; margin-top: 2px; }
    .benefit-text h4 { margin: 0 0 2px 0; font-size: 0.85rem; color: var(--text-main); }
    .benefit-text p { margin: 0; font-size: 0.75rem; color: var(--text-light); line-height: 1.3; }

    /* Testimonials */
    .testimonial-list { display: flex; flex-direction: column; gap: 8px; flex: 1; overflow: hidden; }
    .testi-card { background: #F3F4F6; padding: 10px; border-radius: 6px; }
    .testi-card .stars { color: #F59E0B; font-size: 0.8rem; margin-bottom: 4px; }
    .testi-card p { margin: 0 0 6px 0; font-size: 0.75rem; font-style: italic; color: var(--text-main); line-height: 1.3; }
    .testi-card span { font-size: 0.7rem; font-weight: 700; color: var(--primary-blue); }

    /* --- ROW 3: LOWER AREA (Trust Strip) --- */
    .row-trust {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      flex: 1;
    }
    .trust-item {
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      background: white;
      border: 1px solid var(--border-color);
      border-radius: 8px;
    }
    .trust-item svg { width: 24px; height: 24px; color: var(--primary-blue); }
    .trust-item div { display: flex; flex-direction: column; }
    .trust-item span.t-title { font-weight: 800; font-size: 0.95rem; line-height: 1; }
    .trust-item span.t-desc { font-size: 0.7rem; color: var(--text-light); }

    /* --- ROW 4: BOTTOM AREA (Info & QR) --- */
    .row-bottom {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr 1fr;
      gap: 12px;
      flex: 2;
    }
    .info-card { font-size: 0.75rem; line-height: 1.4; color: var(--text-light); }
    .info-card p { margin: 0; }
    
    .qr-card {
      display: flex;
      align-items: center;
      justify-content: space-between;
      background: var(--light-blue);
      border-color: var(--primary-blue);
    }
    .qr-text { display: flex; flex-direction: column; gap: 4px; }
    .qr-text h4 { margin: 0; color: var(--primary-blue); font-size: 1rem; font-weight: 800; }
    .qr-text p { margin: 0; font-size: 0.75rem; color: var(--text-main); font-weight: 500; }
    .qr-placeholder { width: 60px; height: 60px; background: white; border: 2px solid var(--primary-blue); border-radius: 4px; display: flex; align-items: center; justify-content: center; font-size: 0.6rem; font-weight: bold; color: var(--primary-blue); }

  </style>
</head>
<body>
  <div class="tv-dashboard">
    
    <!-- ROW 1: TOP AREA -->
    <div class="row-top">
      <div class="dash-card hero-banner">
        <div class="logo">FISHCART TV</div>
        <h1>Fresh Fish.<br>Healthy Life.</h1>
        <p>Scan the QR below to order instantly from your phone. Handpicked daily for freshness you can trust.</p>
      </div>
      <div class="cat-grid">
        <a href="fish.html" class="cat-card">
          <img src="assets/cat_fish.png" alt="Fish">
          <h3>Fish</h3>
          <p>100+ Items</p>
        </a>
        <a href="meat.html" class="cat-card">
          <img src="assets/cat_meat.png" alt="Meat">
          <h3>Meat</h3>
          <p>50+ Items</p>
        </a>
        <a href="chicken.html" class="cat-card">
          <img src="assets/cat_chicken.png" alt="Chicken">
          <h3>Chicken</h3>
          <p>30+ Items</p>
        </a>
        <a href="eggs.html" class="cat-card">
          <img src="assets/cat_eggs.png" alt="Eggs">
          <h3>Eggs</h3>
          <p>Farm Fresh</p>
        </a>
      </div>
    </div>

    <!-- ROW 2: MIDDLE AREA -->
    <div class="row-middle">
      <div class="dash-card">
        <h2 class="card-title"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg> Featured Recipes</h2>
        <div class="video-grid">
          <div class="video-item">
            <div class="video-iframe-container"><iframe src="https://www.youtube.com/embed/jZ_y-l84n0s" allowfullscreen></iframe></div>
            <p>Perfect Grilled Salmon</p>
          </div>
          <div class="video-item">
            <div class="video-iframe-container"><iframe src="https://www.youtube.com/embed/AmC9SmCBUj4" allowfullscreen></iframe></div>
            <p>Ultimate Steak Guide</p>
          </div>
        </div>
      </div>

      <div class="dash-card">
        <h2 class="card-title"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg> Why Choose Us?</h2>
        <div class="benefits-list">
          <div class="benefit-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"></polyline></svg>
            <div class="benefit-text"><h4>Zero Preservatives</h4><p>We absolutely never use harmful chemicals.</p></div>
          </div>
          <div class="benefit-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"></polyline></svg>
            <div class="benefit-text"><h4>Direct from Source</h4><p>Partnering with local farmers and fishermen.</p></div>
          </div>
          <div class="benefit-item">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"></polyline></svg>
            <div class="benefit-text"><h4>Temperature Controlled</h4><p>Maintained at 0-4°C from source to shop.</p></div>
          </div>
        </div>
      </div>

      <div class="dash-card">
        <h2 class="card-title"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg> What Customers Say</h2>
        <div class="testimonial-list">
          <div class="testi-card">
            <div class="stars">★★★★★</div>
            <p>"The freshest fish I've ever bought. Excellent packaging and hygiene standards!"</p>
            <span>- Sarah M.</span>
          </div>
          <div class="testi-card">
            <div class="stars">★★★★★</div>
            <p>"I love how clean the chicken cuts are. Makes cooking so much easier."</p>
            <span>- David K.</span>
          </div>
          <div class="testi-card">
            <div class="stars">★★★★☆</div>
            <p>"Great quality meat, perfectly tender."</p>
            <span>- Aisha R.</span>
          </div>
        </div>
      </div>
    </div>

    <!-- ROW 3: LOWER AREA -->
    <div class="row-trust">
      <div class="trust-item">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
        <div><span class="t-title">100%</span><span class="t-desc">Fresh Never Frozen</span></div>
      </div>
      <div class="trust-item">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="7"></circle><path d="M8.21 13.89 7 23l5-3 5 3-1.21-9.12"></path></svg>
        <div><span class="t-title">Hygienic</span><span class="t-desc">Clean & Safe</span></div>
      </div>
      <div class="trust-item">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="1" y="3" width="15" height="13" rx="2" ry="2"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"></polygon></svg>
        <div><span class="t-title">Daily</span><span class="t-desc">Morning Delivery</span></div>
      </div>
      <div class="trust-item">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        <div><span class="t-title">Best</span><span class="t-desc">Premium Quality</span></div>
      </div>
    </div>

    <!-- ROW 4: BOTTOM AREA -->
    <div class="row-bottom">
      <div class="dash-card info-card">
        <h2 class="card-title">About Fishcart</h2>
        <p>Fishcart is your daily fresh partner. We bridge the gap between traditional freshness and modern convenience. Every product is sourced directly, handled meticulously, and displayed purely for your culinary delight.</p>
      </div>
      <div class="dash-card info-card">
        <h2 class="card-title">Our Stories</h2>
        <p>From the harbor to your home, we track every single catch. We support local fishing communities and ethical farming practices to bring you sustainable, incredible food.</p>
      </div>
      <div class="dash-card info-card">
        <h2 class="card-title">Contact Information</h2>
        <p><strong>Support:</strong> 1-800-FISHCART<br><strong>Email:</strong> fresh@fishcart.com<br><strong>Location:</strong> 123 Harbor Blvd, Marina District</p>
      </div>
      <div class="dash-card qr-card">
        <div class="qr-text">
          <h4>Order Now</h4>
          <p>Scan to browse<br>and buy on mobile</p>
        </div>
        <div class="qr-placeholder">SCAN<br>QR</div>
      </div>
    </div>

  </div>
</body>
</html>
'''

with open(homepage_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Shop TV dashboard built successfully.")
