import json
from pathlib import Path

DATA_FILE = Path(r"D:\NAC\wev\assets\data\gallery.json")
GALLERY_HTML = Path(r"D:\NAC\wev\gallery.html")

with open(DATA_FILE, "r") as f:
    catalog = json.load(f)

print(f"Loaded {len(catalog)} photos from catalog.")

items_html = []
for idx, item in enumerate(catalog):
    cat = item.get("category", "kashmir")
    path = item["path"]
    tag = item.get("tag", "Group Photo")
    trip = item.get("trip", "Expedition")
    filename = item["filename"]
    
    delay = (idx % 4 + 1) * 100
    
    html = f'''        <!-- {trip} Photo {idx+1} -->
        <div class="gallery-item slide-up delay-{delay}" data-category="{cat}">
          <img src="{path}" alt="{trip} {tag}" loading="lazy" onerror="this.src='assets/images/events/kashmir/kashmir_group.jpeg';">
          <div class="gallery-overlay">
            <i class="fa-solid fa-magnifying-glass-plus"></i>
            <span>{trip} - {tag}</span>
          </div>
        </div>'''
    items_html.append(html)

all_grid_items = "\n\n".join(items_html)

full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Photo Gallery | Nature and Adventure Club IIT Jammu</title>
  <meta name="description" content="Explore {len(catalog)} high-resolution authentic photos from our expeditions to Kashmir, Devi Pindi, Bir Billing, Triund Peak, Bhaderwah Snow Trek, and Patnitop.">
  <link rel="stylesheet" href="css/style.css">
  <link rel="stylesheet" href="css/animations.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body>
  <div class="page-transition"></div>

  <!-- Navigation Header -->
  <nav class="navbar">
    <div class="container">
      <a href="index.html" class="logo">
        <img src="assets/images/logo.png" alt="NAC IIT Jammu Logo" class="logo-img" onerror="this.style.display='none'; this.nextElementSibling.style.display='flex';">
        <div class="logo-icon" style="display:none;"><i class="fa-solid fa-mountain-sun"></i></div>
        <span>Nature & Adventure Club <span style="color: var(--saffron); font-size: 0.9rem; font-weight: 500;">| IIT Jammu</span></span>
      </a>
      
      <button class="mobile-menu-btn" aria-label="Toggle Menu">
        <i class="fa-solid fa-bars"></i>
      </button>

      <ul class="nav-links">
        <li><a href="index.html">Home</a></li>
        <li><a href="about.html">About Us</a></li>
        <li><a href="events.html">Events</a></li>
        <li><a href="gallery.html" class="active">Gallery</a></li>
        <li><a href="team.html">Team</a></li>
        <li><a href="achievements.html">Achievements</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </div>
  </nav>

  <!-- Page Header -->
  <header class="page-header slide-in-left">
    <div class="container">
      <h1>Expedition Photo Gallery</h1>
      <p>Browse through {len(catalog)}+ authentic group photos, mountain vistas, and student camaraderie captured across Himalayan trails.</p>
    </div>
  </header>

  <!-- Gallery Controls & Grid Section -->
  <section class="bg-white">
    <div class="container">
      
      <!-- Category Filter Buttons -->
      <div class="gallery-filters slide-up" style="margin-bottom: 40px;">
        <button class="filter-btn active" data-filter="all"><i class="fa-solid fa-layer-group"></i> All ({len(catalog)} Photos)</button>
        <button class="filter-btn" data-filter="kashmir"><i class="fa-solid fa-mountain-city"></i> Kashmir Chapter</button>
        <button class="filter-btn" data-filter="devipindi"><i class="fa-solid fa-water"></i> Devi Pindi Trek</button>
        <button class="filter-btn" data-filter="bir_billing"><i class="fa-solid fa-wind"></i> Bir Billing</button>
        <button class="filter-btn" data-filter="triund"><i class="fa-solid fa-campground"></i> Triund Peak</button>
        <button class="filter-btn" data-filter="bhaderwah"><i class="fa-solid fa-snowflake"></i> Bhaderwah Snow</button>
        <button class="filter-btn" data-filter="patnitop"><i class="fa-solid fa-tree"></i> Patnitop</button>
      </div>

      <!-- Gallery Photo Grid -->
      <div class="gallery-grid">

{all_grid_items}

      </div>
    </div>
  </section>

  <!-- Interactive Lightbox Modal -->
  <div class="lightbox-modal" id="lightbox-modal">
    <span class="lightbox-close" id="lightbox-close">&times;</span>
    <div class="lightbox-nav lightbox-prev" id="lightbox-prev"><i class="fa-solid fa-chevron-left"></i></div>
    <div class="lightbox-content">
      <img src="" alt="Full Resolution Expedition View" id="lightbox-img">
      <div class="lightbox-caption" id="lightbox-caption"></div>
    </div>
    <div class="lightbox-nav lightbox-next" id="lightbox-next"><i class="fa-solid fa-chevron-right"></i></div>
  </div>

  <!-- Footer -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <div class="logo" style="color: white; margin-bottom: 20px;">
            <div class="logo-icon" style="background: white; color: var(--primary);">
              <i class="fa-solid fa-mountain-sun"></i>
            </div>
            <span>Nature & Adventure Club<br><span style="font-size: 0.85rem; font-weight: 400; color: #CBD5E1;">IIT Jammu</span></span>
          </div>
          <p style="color: #CBD5E1; margin-bottom: 20px; font-size: 0.95rem;">Exploring the wild, protecting the mountains, and creating lifelong student memories.</p>
          <div style="display: flex; gap: 15px;">
            <a href="#" style="font-size: 1.4rem; color: #CBD5E1;"><i class="fa-brands fa-instagram"></i></a>
            <a href="#" style="font-size: 1.4rem; color: #CBD5E1;"><i class="fa-brands fa-linkedin"></i></a>
            <a href="https://wa.me/917015343304" target="_blank" style="font-size: 1.4rem; color: #CBD5E1;"><i class="fa-brands fa-whatsapp"></i></a>
          </div>
        </div>
        
        <div class="footer-col">
          <h3>Quick Links</h3>
          <ul>
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About Us</a></li>
            <li><a href="events.html">Events & Treks</a></li>
            <li><a href="gallery.html">Photo Gallery</a></li>
            <li><a href="team.html">Team & Coordinators</a></li>
            <li><a href="achievements.html">Achievements</a></li>
            <li><a href="contact.html">Contact Us</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h3>Contact Info</h3>
          <ul>
            <li><i class="fa-solid fa-envelope" style="margin-right: 10px; color: var(--saffron);"></i> nac@iitjammu.ac.in</li>
            <li><i class="fa-solid fa-phone" style="margin-right: 10px; color: var(--saffron);"></i> +91 7015343304</li>
            <li><i class="fa-solid fa-location-dot" style="margin-right: 10px; color: var(--saffron);"></i> IIT Jammu, Jagti Campus, Nagrota, Jammu - 181221</li>
          </ul>
        </div>

        <div class="footer-col">
          <h3>Club Leadership</h3>
          <ul>
            <li><strong>Faculty In-Charge:</strong><br>Dr. Ved Prakash Ranjan</li>
            <li style="margin-top: 10px;"><strong>Club Coordinator:</strong><br>Nitish Rathee (+91 7015343304)</li>
            <li style="margin-top: 10px;"><strong>Co-Coordinator:</strong><br>Priyanka</li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <p>&copy; 2026 Nature and Adventure Club, IIT Jammu. All rights reserved.</p>
      </div>
    </div>
  </footer>

  <script src="js/main.js"></script>
</body>
</html>
'''

with open(GALLERY_HTML, "w", encoding="utf-8") as f:
    f.write(full_html)

print("gallery.html updated with 66 photos!")
