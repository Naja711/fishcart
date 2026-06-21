import os

homepage_path = r"d:\fishcart\index.html"

html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Fishcart - Daily Fresh Partner</title>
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
      font-size: 14px; /* Hard minimum 14px */
      overflow: hidden; /* STRICT SINGLE SCREEN REQUIREMENT */
      height: 100vh;
      width: 100vw;
    }

    a { text-decoration: none; color: inherit; }
    h2, h3, h4, p { margin: 0; }

    /* --- LAYOUT WRAPPER --- */
    .app-layout {
      display: flex;
      height: 100vh;
      width: 100vw;
    }

    /* --- SIDEBAR --- */
    .sidebar { width: 240px; background: white; border-right: 1px solid var(--border-color); display: flex; flex-direction: column; flex-shrink: 0; box-shadow: 2px 0 10px rgba(0,0,0,0.02); z-index: 10; }
    .sidebar-logo { padding: 20px 16px; display: flex; align-items: center; gap: 10px; }
    .sidebar-logo svg { width: 34px; height: 34px; flex-shrink: 0; }
    .sidebar-logo-text { display: flex; flex-direction: column; }
    .sidebar-logo .logo-title { font-weight: 800; font-size: 1.25rem; color: var(--primary-blue); line-height: 1.1; }
    .sidebar-logo .logo-subtitle { font-size: 0.8rem; color: var(--text-light); font-weight: 500; }
    
    .sidebar-nav { padding: 0 12px; display: flex; flex-direction: column; gap: 4px; }
    .nav-item { display: flex; align-items: center; gap: 12px; padding: 10px 12px; border-radius: 8px; font-weight: 600; font-size: 0.95rem; color: var(--text-main); transition: all 0.2s; }
    .nav-item svg { width: 20px; height: 20px; flex-shrink: 0; color: var(--primary-blue); transition: all 0.2s; }
    .nav-emoji { font-size: 1.2rem; line-height: 1; display: inline-flex; align-items: center; justify-content: center; width: 20px; height: 20px; flex-shrink: 0; }
    .nav-item:hover { background: #F0F5FF; color: var(--primary-blue); }
    .nav-item.active { background: var(--primary-blue); color: white; box-shadow: 0 4px 12px rgba(0,87,255,0.2); }
    .nav-item.active svg { color: white; }
    /* In active state, make emojis pop more or leave them alone since they are colored */
    
    .sidebar-cta { margin: auto 12px 16px 12px; padding: 16px; background: linear-gradient(180deg, #F4F8FF 0%, #E6F0FF 100%); border: 1px solid #D1E4FF; border-radius: 12px; text-align: center; position: relative; overflow: hidden; box-shadow: 0 4px 12px rgba(0,87,255,0.05); }
    .cta-bg-art { position: absolute; bottom: 0; left: 0; right: 0; height: 60px; background-image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 50"><path fill="%23cce0ff" opacity="0.4" d="M0 50c15-10 30-5 50-15s30 0 50-10v25H0z"/></svg>'); background-size: cover; z-index: 0; pointer-events: none; }
    .sidebar-cta > * { position: relative; z-index: 1; }
    .cta-header { display: flex; align-items: center; justify-content: center; gap: 6px; margin-bottom: 6px; }
    .cta-header svg { width: 18px; height: 18px; color: var(--primary-blue); }
    .sidebar-cta h4 { color: var(--primary-blue); font-size: 0.95rem; font-weight: 800; }
    .sidebar-cta p { font-size: 0.75rem; color: var(--text-light); margin-bottom: 12px; line-height: 1.3; font-weight: 500; }
    .cta-qr-box { width: 110px; height: 110px; background: white; border: 2px solid var(--primary-blue); border-radius: 8px; margin: 0 auto 14px; display: flex; align-items: center; justify-content: center; position: relative; box-shadow: 0 4px 10px rgba(0,0,0,0.05); }
    .cta-qr-box img { width: 90%; height: 90%; object-fit: contain; }
    .btn-join { background: var(--primary-blue); color: white; border: none; padding: 10px; border-radius: 8px; font-weight: 700; font-size: 0.95rem; cursor: pointer; width: 100%; display: flex; justify-content: center; align-items: center; gap: 6px; transition: 0.2s; box-shadow: 0 4px 10px rgba(0,87,255,0.2); }
    .btn-join:hover { background: #0046CC; transform: translateY(-1px); }

    /* --- MAIN DASHBOARD WRAPPER --- */
    .main-wrapper {
      flex: 1;
      padding: 12px 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      overflow: hidden;
    }

    /* Common Card Module Header */
    .module-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    }
    .module-title { font-size: 1rem; font-weight: 800; color: var(--text-main); }
    .btn-view-all { font-size: 0.8rem; font-weight: 600; color: var(--primary-blue); background: var(--light-blue); padding: 4px 10px; border-radius: 4px; }

    /* --- ROW 1: HERO & COOKING (Height: ~36%) --- */
    .row-1 {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      flex: 0 0 35%;
    }
    
    /* Hero Left */
    .hero-split { display: grid; grid-template-columns: 1fr 1.2fr; gap: 12px; height: 100%; }
    .hero-banner { background-color: #000; border-radius: 12px; color: white; padding: 24px 16px; display: flex; flex-direction: column; justify-content: center; position: relative; overflow: hidden; }
    .hero-banner::after { content: ''; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(0, 87, 255, 0.9) 0%, rgba(0, 62, 204, 0.2) 100%); z-index: 1; pointer-events: none; }
    .hero-banner h1 { font-size: 2.2rem; font-weight: 800; line-height: 1.1; margin-bottom: 8px; z-index: 2; position: relative; }
    .hero-banner p { font-size: 0.95rem; opacity: 0.9; z-index: 2; line-height: 1.3; position: relative; }
    .hero-banner img { position: absolute; right: 0; top: 0; height: 100%; width: 100%; object-fit: cover; opacity: 0.85; pointer-events: none; z-index: 0; }
    
    .cat-grid { display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 10px; }
    .cat-card { border-radius: 8px; padding: 12px; display: flex; align-items: center; justify-content: space-between; transition: transform 0.2s, box-shadow 0.2s; color: white; border: none; overflow: hidden; position: relative; }
    .cat-card:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(0,0,0,0.15); }
    .cat-info h3 { font-size: 1.05rem; font-weight: 800; margin-bottom: 2px; position: relative; z-index: 2; text-shadow: 0 1px 2px rgba(0,0,0,0.2); }
    .cat-info p { font-size: 0.75rem; opacity: 0.9; position: relative; z-index: 2; }
    .cat-card img { height: 60px; object-fit: contain; position: relative; z-index: 2; filter: drop-shadow(0 4px 6px rgba(0,0,0,0.2)); }
    
    /* Category Colors */
    .bg-fish { background: linear-gradient(135deg, #0057FF 0%, #0099FF 100%); }
    .bg-meat { background: linear-gradient(135deg, #FF4B4B 0%, #FF7676 100%); }
    .bg-chicken { background: linear-gradient(135deg, #FF9900 0%, #FFC107 100%); }
    .bg-eggs { background: linear-gradient(135deg, #10B981 0%, #34D399 100%); }

    /* Cooking Right */
    .cooking-module { display: flex; flex-direction: column; height: 100%; }
    .cooking-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; flex: 1; }
    .cook-card { position: relative; border-radius: 8px; overflow: hidden; cursor: pointer; }
    .cook-card img { width: 100%; height: 100%; object-fit: cover; }
    .cook-overlay { position: absolute; inset: 0; background: linear-gradient(to top, rgba(0,0,0,0.8) 0%, rgba(0,0,0,0.2) 100%); display: flex; flex-direction: column; justify-content: flex-end; padding: 12px; color: white; }
    .cook-overlay h4 { font-size: 0.95rem; font-weight: 700; margin-bottom: 4px; }
    .play-btn { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 36px; height: 36px; background: rgba(255,255,255,0.2); backdrop-filter: blur(4px); border-radius: 50%; display: flex; align-items: center; justify-content: center; }
    .play-btn svg { width: 16px; height: 16px; fill: white; margin-left: 2px; }

    /* --- ROW 2: PRODUCT SHOWCASE & BENEFITS (Height: ~36%) --- */
    .row-2 {
      display: grid;
      grid-template-columns: 1.5fr 1fr;
      gap: 16px;
      flex: 0 0 35%;
    }

    /* Product Showcase */
    .showcase-module { display: flex; flex-direction: column; height: 100%; }
    .showcase-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; flex: 1; }
    .prod-card { display: flex; flex-direction: column; overflow: hidden; border-radius: 8px; border: 1px solid var(--border-color); background: white; transition: 0.2s; position: relative; color: inherit; text-decoration: none; }
    .prod-card-img-wrapper { height: 65%; overflow: hidden; position: relative; }
    .prod-card-img-wrapper img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.4s ease; }
    .prod-card:hover .prod-card-img-wrapper img { transform: scale(1.08); }
    .prod-card:hover { transform: translateY(-4px); box-shadow: 0 8px 16px rgba(0,0,0,0.1); border-color: var(--primary-blue); }
    .prod-card-content { padding: 12px; display: flex; align-items: center; justify-content: space-between; flex: 1; background: white; z-index: 2; }
    .prod-card h4 { font-size: 0.9rem; font-weight: 800; margin: 0; color: var(--text-main); transition: 0.2s; }
    .prod-card:hover h4 { color: var(--primary-blue); }
    .prod-card-arrow { color: var(--primary-blue); opacity: 0; transform: translateX(-10px); transition: 0.2s; display: flex; align-items: center; font-weight: bold; }
    .prod-card:hover .prod-card-arrow { opacity: 1; transform: translateX(0); }

    /* Benefits & Nutrition */
    .benefits-module { display: flex; flex-direction: column; height: 100%; }
    .ben-content { background: #EAF2FF; border: 1px solid #D1E4FF; border-radius: 8px; display: flex; align-items: stretch; flex: 1; overflow: hidden; }
    .ben-image { flex: 0 0 45%; background: #F3F4F6; position: relative; }
    .ben-image img { width: 100%; height: 100%; object-fit: cover; }
    .ben-stats { flex: 1; padding: 16px; display: flex; flex-direction: column; justify-content: center; gap: 12px; }
    .stat-row { display: flex; align-items: center; gap: 10px; background: white; padding: 8px; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); }
    .stat-icon { width: 32px; height: 32px; background: #D1FAE5; color: #059669; border-radius: 8px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
    .stat-icon svg { width: 18px; height: 18px; }
    .stat-text h4 { font-size: 0.9rem; font-weight: 700; color: var(--text-main); }
    .stat-text p { font-size: 0.75rem; color: var(--text-light); }

    /* --- ROW 3: TRUST, FOOTER & TESTIMONIALS (Height: ~28%) --- */
    .row-3 {
      display: grid;
      grid-template-columns: 1.5fr 1fr;
      gap: 16px;
      flex: 1;
    }

    /* Trust & Footer Col */
    .trust-footer-col { display: flex; flex-direction: column; gap: 12px; }
    
    .trust-grid { display: flex; gap: 8px; }
    .trust-card { flex: 1; border-radius: 6px; padding: 12px 8px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 6px; color: white; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
    .trust-card svg { width: 26px; height: 26px; stroke-width: 2.5; }
    .trust-card h4 { font-size: 0.8rem; font-weight: 700; line-height: 1.2; text-shadow: 0 1px 2px rgba(0,0,0,0.1); }

    .bg-t-fresh { background: linear-gradient(135deg, #0057FF 0%, #003ECC 100%); }
    .bg-t-daily { background: linear-gradient(135deg, #0099FF 0%, #0077CC 100%); }
    .bg-t-hygiene { background: linear-gradient(135deg, #10B981 0%, #059669 100%); }
    .bg-t-source { background: linear-gradient(135deg, #84CC16 0%, #65A30D 100%); }
    .bg-t-join { background: linear-gradient(135deg, #8B5CF6 0%, #6D28D9 100%); }

    .footer-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; flex: 1; }
    .foot-card { background: var(--bg-color); border: 1px solid var(--border-color); border-radius: 6px; padding: 10px; }
    .foot-card h4 { font-size: 0.85rem; color: var(--primary-blue); margin-bottom: 4px; }
    .foot-card p { font-size: 0.75rem; line-height: 1.3; color: var(--text-light); }
    .foot-card.qr { display: flex; align-items: center; justify-content: space-between; background: white; border-color: var(--primary-blue); }
    .qr-box { width: 45px; height: 45px; background: var(--primary-blue); color: white; display: flex; align-items: center; justify-content: center; font-size: 0.6rem; font-weight: bold; border-radius: 4px; }

    /* Testimonials */
    .testi-module { display: flex; flex-direction: column; height: 100%; }
    .testi-grid { display: flex; flex-direction: column; gap: 10px; flex: 1; }
    .testi-card { background: #F0F5FF; border: 1px solid #D1E4FF; border-radius: 8px; padding: 14px; display: flex; flex-direction: column; gap: 8px; }
    .stars { color: #F59E0B; font-size: 1rem; letter-spacing: 2px; }
    .testi-card p { font-size: 0.85rem; font-style: italic; color: #1E3A8A; line-height: 1.5; font-weight: 500; }
    .testi-footer { display: flex; align-items: center; gap: 10px; margin-top: auto; }
    .testi-avatar { width: 32px; height: 32px; border-radius: 50%; background: #93C5FD; display: flex; align-items: center; justify-content: center; font-weight: bold; color: white; font-size: 0.8rem; }
    .testi-author { font-size: 0.85rem; font-weight: 800; color: var(--primary-blue); }

  </style>
</head>
<body>
  <div class="app-layout">
    
    <!-- SIDEBAR -->
    <aside class="sidebar">
      <div class="sidebar-logo">
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="var(--primary-blue)" stroke="none"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 14.5c-2.49 0-4.5-2.01-4.5-4.5S9.51 7.5 12 7.5s4.5 2.01 4.5 4.5-2.01 4.5-4.5 4.5zm0-7c-1.38 0-2.5 1.12-2.5 2.5s1.12 2.5 2.5 2.5 2.5-1.12 2.5-2.5-1.12-2.5-2.5-2.5z"/></svg>
        <div class="sidebar-logo-text"><span class="logo-title">FISHCART</span><span class="logo-subtitle">Daily Fresh Partner</span></div>
      </div>
      <nav class="sidebar-nav">
        <a href="index.html" class="nav-item active"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><polyline points="9 22 9 12 15 12 15 22"></polyline></svg>Home</a>
        <a href="fish.html" class="nav-item"><span class="nav-emoji">🐟</span>Fish</a>
        <a href="meat.html" class="nav-item"><span class="nav-emoji">🥩</span>Meat</a>
        <a href="chicken.html" class="nav-item"><span class="nav-emoji">🍗</span>Chicken</a>
        <a href="eggs.html" class="nav-item"><span class="nav-emoji">🥚</span>Eggs</a>
        <hr style="border: 0; border-top: 1px solid var(--border-color); margin: 8px 0;">
        <a href="how_to_cook.html" class="nav-item"><span class="nav-emoji">👨‍🍳</span>How to Cook</a>
        <a href="benefits.html" class="nav-item"><span class="nav-emoji">💚</span>Benefits</a>
        <a href="our_stories.html" class="nav-item"><span class="nav-emoji">📖</span>Our Stories</a>
        <a href="about_us.html" class="nav-item"><span class="nav-emoji">👥</span>About Us</a>
        <a href="#" class="nav-item"><span class="nav-emoji">📞</span>Contact Us</a>
      </nav>
      <div class="sidebar-cta">
        <div class="cta-bg-art"></div>
        <div class="cta-header">
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" stroke="none"><path d="M12 12c2.21 0 4-1.79 4-4s-1.79-4-4-4-4 1.79-4 4 1.79 4 4 4zm0 2c-2.67 0-8 1.34-8 4v2h16v-2c0-2.66-5.33-4-8-4z"/></svg>
          <h4>Join Our Community</h4>
        </div>
        <p>Be a part of our journey for healthy and delicious living.</p>
        <div class="cta-qr-box">
          <!-- We can use a real looking QR code svg or a mock -->
          <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect x="10" y="10" width="30" height="30" fill="none" stroke="#000" stroke-width="4"/><rect x="18" y="18" width="14" height="14" fill="#000"/><rect x="60" y="10" width="30" height="30" fill="none" stroke="#000" stroke-width="4"/><rect x="68" y="18" width="14" height="14" fill="#000"/><rect x="10" y="60" width="30" height="30" fill="none" stroke="#000" stroke-width="4"/><rect x="18" y="68" width="14" height="14" fill="#000"/><path d="M60 60h10v10H60zm15 0h15v10H75zm-15 15h10v15H60zm20 5h10v10H80z" fill="#000"/><circle cx="50" cy="50" r="12" fill="white" stroke="#25D366" stroke-width="3"/><path d="M47 45h6v4h-6zM48 52h4v2h-4z" fill="#25D366"/></svg>
        </div>
        <button class="btn-join">Join Us <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg></button>
      </div>
    </aside>

    <!-- MAIN WRAPPER -->
    <main class="main-wrapper">
      
      <!-- ROW 1: Hero & Cooking -->
      <div class="row-1">
        <div class="hero-split">
          <div class="hero-banner">
            <h1>Fresh Fish.<br>Healthy Life.</h1>
            <p>Handpicked daily for freshness you can trust.</p>
            <img src="https://images.unsplash.com/photo-1580476262798-bddd9f4b7369?auto=format&fit=crop&q=80&w=1000" alt="Fresh Seafood Selection">
          </div>
          <div class="cat-grid">
            <a href="fish.html" class="cat-card bg-fish">
              <div class="cat-info"><h3>Fish</h3><p>100+ Items</p></div>
              <img src="assets/cat_fish.png" alt="Fish">
            </a>
            <a href="meat.html" class="cat-card bg-meat">
              <div class="cat-info"><h3>Meat</h3><p>50+ Items</p></div>
              <img src="assets/cat_meat.png" alt="Meat">
            </a>
            <a href="chicken.html" class="cat-card bg-chicken">
              <div class="cat-info"><h3>Chicken</h3><p>30+ Items</p></div>
              <img src="assets/cat_chicken.png" alt="Chicken">
            </a>
            <a href="eggs.html" class="cat-card bg-eggs">
              <div class="cat-info"><h3>Eggs</h3><p>Farm Fresh</p></div>
              <img src="assets/cat_eggs.png" alt="Eggs">
            </a>
          </div>
        </div>
        
        <div class="cooking-module">
          <div class="module-header">
            <span class="module-title">Cooking Inspiration</span>
            <a href="#" class="btn-view-all">View All Recipes</a>
          </div>
          <div class="cooking-grid">
            <div class="cook-card">
              <img src="https://images.unsplash.com/photo-1599084993091-1cb5c0721cc6?auto=format&fit=crop&q=80&w=400&h=300" alt="Fish Curry">
              <div class="cook-overlay"><h4>Spicy Fish Curry</h4></div>
              <div class="play-btn"><svg viewBox="0 0 24 24"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg></div>
            </div>
            <div class="cook-card">
              <img src="https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&q=80&w=400&h=300" alt="Grilled Fish">
              <div class="cook-overlay"><h4>Lemon Grilled Salmon</h4></div>
              <div class="play-btn"><svg viewBox="0 0 24 24"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg></div>
            </div>
            <div class="cook-card">
              <img src="https://images.unsplash.com/photo-1615141982883-c7ad0e69fd62?auto=format&fit=crop&q=80&w=400&h=300" alt="Fish Fry">
              <div class="cook-overlay"><h4>Crispy Fish Fry</h4></div>
              <div class="play-btn"><svg viewBox="0 0 24 24"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg></div>
            </div>
          </div>
        </div>
      </div>

      <!-- ROW 2: Product Showcase & Benefits -->
      <div class="row-2">
        <div class="showcase-module">
          <div class="module-header">
            <span class="module-title">Product Showcase</span>
          </div>
          <div class="showcase-grid">
            <a href="fish.html" class="prod-card">
              <div class="prod-card-img-wrapper"><img src="assets/fish_showcase.png" alt="All Fish"></div>
              <div class="prod-card-content"><h4>All Fish</h4><div class="prod-card-arrow">→</div></div>
            </a>
            <a href="meat.html" class="prod-card">
              <div class="prod-card-img-wrapper"><img src="assets/meat_showcase.png" alt="All Meat"></div>
              <div class="prod-card-content"><h4>All Meat</h4><div class="prod-card-arrow">→</div></div>
            </a>
            <a href="chicken.html" class="prod-card">
              <div class="prod-card-img-wrapper"><img src="assets/chicken_showcase.png" alt="Chicken"></div>
              <div class="prod-card-content"><h4>Chicken</h4><div class="prod-card-arrow">→</div></div>
            </a>
            <a href="eggs.html" class="prod-card">
              <div class="prod-card-img-wrapper"><img src="assets/eggs_showcase.png" alt="Eggs"></div>
              <div class="prod-card-content"><h4>Eggs</h4><div class="prod-card-arrow">→</div></div>
            </a>
          </div>
        </div>

        <div class="benefits-module">
          <div class="module-header"><span class="module-title">Benefits & Nutrition</span></div>
          <div class="ben-content">
            <div class="ben-image"><img src="https://images.unsplash.com/photo-1580476262798-bddd9f4b7369?auto=format&fit=crop&q=80&w=800" alt="Premium Salmon Nutrition"></div>
            <div class="ben-stats">
              <div class="stat-row">
                <div class="stat-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 8h1a4 4 0 0 1 0 8h-1"></path><path d="M2 8h16v9a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4V8z"></path></svg></div>
                <div class="stat-text"><h4>High Protein</h4><p>Builds strong muscles.</p></div>
              </div>
              <div class="stat-row">
                <div class="stat-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg></div>
                <div class="stat-text"><h4>Rich in Vitamins</h4><p>Essential daily nutrients.</p></div>
              </div>
              <div class="stat-row">
                <div class="stat-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg></div>
                <div class="stat-text"><h4>Heart Health</h4><p>Packed with Omega-3s.</p></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- ROW 3: Trust, Footer & Testimonials -->
      <div class="row-3">
        <div class="trust-footer-col">
          <div class="trust-grid">
            <div class="trust-card bg-t-fresh"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg><h4>Freshness<br>Trust</h4></div>
            <div class="trust-card bg-t-daily"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><rect x="1" y="3" width="15" height="13" rx="2" ry="2"></rect><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"></polygon></svg><h4>Daily<br>Selection</h4></div>
            <div class="trust-card bg-t-hygiene"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="12" cy="8" r="7"></circle><path d="M8.21 13.89 7 23l5-3 5 3-1.21-9.12"></path></svg><h4>Hygienic<br>& Safe</h4></div>
            <div class="trust-card bg-t-source"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg><h4>Sourced<br>Responsibly</h4></div>
            <div class="trust-card bg-t-join"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg><h4>Join<br>Community</h4></div>
          </div>
          
          <div class="footer-grid">
            <div class="foot-card"><h4>About Us</h4><p>Delivering the absolute best quality directly from source to your table daily.</p></div>
            <div class="foot-card"><h4>Contact</h4><p>1-800-FISHCART<br>support@fishcart.com<br>123 Harbor Blvd</p></div>
            <div class="foot-card qr">
              <div><h4>Order App</h4><p>Scan to download</p></div>
              <div class="qr-box">QR</div>
            </div>
          </div>
        </div>

        <div class="testi-module">
          <div class="module-header"><span class="module-title">Customer Testimonials</span></div>
          <div class="testi-grid">
            <div class="testi-card">
              <div class="stars">★★★★★</div>
              <p>"The freshest fish I've ever bought. Excellent packaging and incredible hygiene standards!"</p>
              <div class="testi-footer">
                <div class="testi-avatar">S</div>
                <div class="testi-author">Sarah M.</div>
              </div>
            </div>
            <div class="testi-card">
              <div class="stars">★★★★★</div>
              <p>"I love how clean the chicken cuts are. Makes my daily meal prep so much easier."</p>
              <div class="testi-footer">
                <div class="testi-avatar" style="background:#F59E0B;">D</div>
                <div class="testi-author">David K.</div>
              </div>
            </div>
          </div>
        </div>
      </div>

    </main>
  </div>
</body>
</html>
'''

with open(homepage_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Homepage redesigned to reference layout successfully.")
