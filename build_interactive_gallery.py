import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "assets" / "images" / "trips" / "trips_data.json"

def get_gallery_css():
    return """
/* ==========================================================================
   INTERACTIVE TRIP ALBUMS & GALLERY ENHANCEMENTS
   ========================================================================== */

.section-albums {
  padding: 5rem 0 3rem 0;
  background-color: var(--bg-main, #F8FAF9);
}

.section-tag {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(231, 111, 81, 0.1);
  color: var(--saffron, #E76F51);
  padding: 6px 16px;
  border-radius: 99px;
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  margin-bottom: 12px;
}

.trip-albums-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 2.5rem;
  margin-top: 2rem;
}

.trip-album-card {
  background: #ffffff;
  border-radius: 20px;
  padding: 1.5rem;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.06);
  border: 1px solid rgba(226, 232, 240, 0.8);
  transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
  cursor: pointer;
  display: flex;
  flex-direction: column;
  position: relative;
  overflow: visible;
}

.trip-album-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px rgba(27, 67, 50, 0.12);
  border-color: rgba(231, 111, 81, 0.4);
}

/* 3D Stack Effect */
.album-stack {
  position: relative;
  height: 220px;
  width: 100%;
  margin-bottom: 1.5rem;
  perspective: 1000px;
}

.stack-layer {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border-radius: 16px;
  background-size: cover;
  background-position: center;
  transition: all 0.4s cubic-bezier(0.34, 1.56, 0.64, 1);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.stack-back {
  transform: scale(0.9) translateY(12px) rotate(4deg);
  opacity: 0.6;
  filter: brightness(0.85);
}

.stack-mid {
  transform: scale(0.95) translateY(6px) rotate(-3deg);
  opacity: 0.85;
  filter: brightness(0.95);
}

.stack-top {
  transform: scale(1) translateY(0) rotate(0deg);
  z-index: 3;
  position: relative;
  overflow: hidden;
}

.stack-top::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(0,0,0,0) 40%, rgba(0,0,0,0.65) 100%);
}

.trip-album-card:hover .stack-back {
  transform: scale(0.93) translateY(16px) rotate(8deg);
  opacity: 0.75;
}

.trip-album-card:hover .stack-mid {
  transform: scale(0.97) translateY(8px) rotate(-6deg);
  opacity: 0.95;
}

.trip-album-card:hover .stack-top {
  transform: scale(1.02) translateY(-4deg);
}

.album-photo-count {
  position: absolute;
  top: 14px;
  right: 14px;
  z-index: 4;
  background: rgba(15, 23, 42, 0.75);
  backdrop-filter: blur(8px);
  color: #ffffff;
  font-size: 0.8rem;
  font-weight: 600;
  padding: 6px 14px;
  border-radius: 99px;
  display: flex;
  align-items: center;
  gap: 6px;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.album-badge {
  position: absolute;
  bottom: 14px;
  left: 14px;
  z-index: 4;
  background: var(--saffron, #E76F51);
  color: #ffffff;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 5px 12px;
  border-radius: 6px;
  letter-spacing: 0.3px;
  text-transform: uppercase;
}

.album-info {
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.album-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.85rem;
  color: #64748B;
  margin-bottom: 8px;
  font-weight: 500;
}

.album-tag {
  color: var(--primary, #1B4332);
  font-weight: 700;
}

.album-title {
  font-size: 1.35rem;
  font-weight: 800;
  color: #0F172A;
  margin-bottom: 8px;
  line-height: 1.3;
}

.album-desc {
  font-size: 0.9rem;
  color: #475569;
  line-height: 1.5;
  margin-bottom: 1.2rem;
  flex-grow: 1;
}

.btn-album-action {
  width: 100%;
  padding: 10px 18px;
  background: #F1F5F9;
  color: #0F172A;
  border: none;
  border-radius: 12px;
  font-size: 0.9rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.trip-album-card:hover .btn-album-action {
  background: var(--primary, #1B4332);
  color: #ffffff;
}

/* Gallery Filter Pills */
.gallery-filters {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 12px;
  margin-bottom: 3rem;
}

.filter-btn {
  background: #ffffff;
  color: #475569;
  border: 1px solid #E2E8F0;
  padding: 10px 22px;
  border-radius: 99px;
  font-size: 0.92rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
}

.filter-btn:hover {
  background: #F8FAFC;
  color: var(--primary, #1B4332);
  border-color: #CBD5E1;
  transform: translateY(-2px);
}

.filter-btn.active {
  background: linear-gradient(135deg, var(--primary, #1B4332), var(--primary-light, #2D6A4F));
  color: #ffffff;
  border-color: transparent;
  box-shadow: 0 6px 18px rgba(27, 67, 50, 0.25);
}

/* Gallery Photo Grid */
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
}

.gallery-item {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  height: 260px;
  background: #0F172A;
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
  animation: albumFadeIn 0.5s ease forwards;
}

@keyframes albumFadeIn {
  from { opacity: 0; transform: scale(0.94) translateY(10px); }
  to { opacity: 1; transform: scale(1) translateY(0); }
}

.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.6s cubic-bezier(0.165, 0.84, 0.44, 1);
}

.gallery-item:hover img {
  transform: scale(1.08);
}

.gallery-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(15, 23, 42, 0.1) 0%, rgba(15, 23, 42, 0.85) 100%);
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  padding: 1.25rem;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.gallery-item:hover .gallery-overlay {
  opacity: 1;
}

.gallery-overlay i {
  font-size: 1.8rem;
  color: var(--saffron, #E76F51);
  margin-bottom: 8px;
  transform: translateY(10px);
  transition: transform 0.3s ease;
}

.gallery-item:hover .gallery-overlay i {
  transform: translateY(0);
}

.gallery-overlay span {
  color: #ffffff;
  font-weight: 600;
  font-size: 0.95rem;
  line-height: 1.4;
}

.gallery-trip-badge {
  position: absolute;
  top: 14px;
  left: 14px;
  z-index: 2;
  background: rgba(15, 23, 42, 0.7);
  backdrop-filter: blur(6px);
  color: #ffffff;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 6px;
  letter-spacing: 0.3px;
}

/* Lightbox Modal Polish */
.lightbox-modal {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: rgba(11, 19, 32, 0.92);
  backdrop-filter: blur(12px);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.lightbox-modal.active {
  display: flex;
  animation: modalFadeIn 0.3s ease forwards;
}

@keyframes modalFadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.lightbox-content {
  position: relative;
  max-width: 1100px;
  max-height: 85vh;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.lightbox-content img {
  max-width: 100%;
  max-height: 75vh;
  border-radius: 12px;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
  object-fit: contain;
}

.lightbox-caption {
  margin-top: 15px;
  color: #E2E8F0;
  font-size: 1rem;
  font-weight: 600;
  text-align: center;
  background: rgba(255, 255, 255, 0.1);
  padding: 8px 20px;
  border-radius: 99px;
  backdrop-filter: blur(8px);
}

.lightbox-close {
  position: absolute;
  top: 24px;
  right: 28px;
  font-size: 2.2rem;
  color: #ffffff;
  cursor: pointer;
  opacity: 0.8;
  transition: opacity 0.2s;
  z-index: 10000;
}

.lightbox-close:hover {
  opacity: 1;
  color: var(--saffron, #E76F51);
}

.lightbox-nav {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 50px;
  height: 50px;
  background: rgba(255, 255, 255, 0.15);
  color: #ffffff;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.4rem;
  cursor: pointer;
  transition: all 0.3s ease;
  backdrop-filter: blur(8px);
}

.lightbox-nav:hover {
  background: var(--saffron, #E76F51);
  transform: translateY(-50%) scale(1.1);
}

.lightbox-prev { left: 30px; }
.lightbox-next { right: 30px; }

@media (max-width: 768px) {
  .trip-albums-grid {
    grid-template-columns: 1fr;
  }
  .gallery-grid {
    grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  }
  .lightbox-prev { left: 10px; }
  .lightbox-next { right: 10px; }
}
"""

def generate_gallery_html(trips_data):
    # Collect all photos
    all_photos = []
    for trip in trips_data:
        all_photos.extend(trip["photos"])

    # Create album cards HTML
    album_cards_html = ""
    for trip in trips_data:
        p = trip["photos"]
        p1 = p[0]["thumb_url"] if len(p) > 0 else ""
        p2 = p[1]["thumb_url"] if len(p) > 1 else p1
        p3 = p[2]["thumb_url"] if len(p) > 2 else p1

        album_cards_html += f"""
        <!-- {trip['title']} Album Card -->
        <div class="trip-album-card slide-up" data-trip="{trip['id']}">
          <div class="album-stack">
            <div class="stack-layer stack-back" style="background-image: url('{p3}');"></div>
            <div class="stack-layer stack-mid" style="background-image: url('{p2}');"></div>
            <div class="stack-layer stack-top" style="background-image: url('{p1}');">
              <span class="album-photo-count"><i class="fa-solid fa-camera"></i> {trip['photo_count']} Photos</span>
              <span class="album-badge">{trip['badge']}</span>
            </div>
          </div>
          <div class="album-info">
            <div class="album-meta">
              <span><i class="fa-solid fa-location-dot"></i> {trip['location']}</span>
              <span class="album-tag">{trip['tag']}</span>
            </div>
            <h3 class="album-title">{trip['title']}</h3>
            <p class="album-desc">{trip['description']}</p>
            <button class="btn-album-action" data-filter="{trip['id']}">
              <span>View Expedition Photos ({trip['photo_count']})</span> <i class="fa-solid fa-arrow-right"></i>
            </button>
          </div>
        </div>
        """

    # Create gallery grid items HTML
    gallery_items_html = ""
    for trip in trips_data:
        for idx, photo in enumerate(trip["photos"], start=1):
            gallery_items_html += f"""
        <div class="gallery-item slide-up" data-category="{trip['id']}" data-full="{photo['web_url']}" data-caption="{photo['caption']}">
          <img src="{photo['thumb_url']}" alt="{photo['title']}" loading="lazy">
          <span class="gallery-trip-badge"><i class="fa-solid {trip['icon']}"></i> {trip['title'].split()[0]} #{idx}</span>
          <div class="gallery-overlay">
            <i class="fa-solid fa-magnifying-glass-plus"></i>
            <span>{photo['caption']}</span>
          </div>
        </div>
        """

    full_page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Photo Gallery | Nature and Adventure Club IIT Jammu</title>
  <meta name="description" content="Explore authentic Himalayan expedition photo albums: Bir Billing Paragliding, Devi Pindi Sacred Canyon Trek, and Kashmir Zojila Expedition captured by Nature & Adventure Club IIT Jammu.">
  <link rel="icon" type="image/png" href="assets/images/logo.png">
  <link rel="stylesheet" href="css/style.css">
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
        <span>Nature &amp; Adventure Club <span style="color: var(--saffron); font-size: 0.9rem; font-weight: 500;">| IIT Jammu</span></span>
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
      <h1>Expedition Photo Albums</h1>
      <p>Authentic group photos, mountain vistas, and high-altitude moments captured across Himalayan trails.</p>
    </div>
  </header>

  <!-- Featured Trip Albums Showcase Section -->
  <section class="section-albums">
    <div class="container">
      <div class="section-header slide-up" style="text-align: center; margin-bottom: 2.5rem;">
        <span class="section-tag"><i class="fa-solid fa-folder-open"></i> Curated Trip Albums</span>
        <h2 style="font-size: 2.2rem; font-weight: 800; color: #0F172A; margin-top: 10px;">Select an Expedition Album</h2>
        <p style="color: #64748B; font-size: 1.05rem; max-width: 680px; margin: 0.5rem auto 0 auto;">
          Click any 3D stacked album card below to instantly filter photos from that specific Himalayan trip.
        </p>
      </div>

      <div class="trip-albums-grid">
        {album_cards_html}
      </div>
    </div>
  </section>

  <!-- Full Gallery Grid Section -->
  <section class="bg-white" id="gallery-grid-section" style="padding: 4rem 0 6rem 0;">
    <div class="container">
      
      <div class="section-header slide-up" style="text-align: center; margin-bottom: 2rem;">
        <span class="section-tag" style="background: rgba(27,67,50,0.1); color: var(--primary);"><i class="fa-solid fa-images"></i> Complete Photo Stream</span>
        <h2 style="font-size: 2rem; font-weight: 800; color: #0F172A; margin-top: 8px;">Expedition Gallery Stream</h2>
      </div>

      <!-- Category Filter Buttons -->
      <div class="gallery-filters slide-up">
        <button class="filter-btn active" data-filter="all"><i class="fa-solid fa-layer-group"></i> All Expeditions ({len(all_photos)})</button>
        <button class="filter-btn" data-filter="bir"><i class="fa-solid fa-wind"></i> Bir Billing ({len(trips_data[0]['photos'])})</button>
        <button class="filter-btn" data-filter="devipindi"><i class="fa-solid fa-water"></i> Devi Pindi Trek ({len(trips_data[1]['photos'])})</button>
        <button class="filter-btn" data-filter="kashmir"><i class="fa-solid fa-snowflake"></i> Kashmir Chapter ({len(trips_data[2]['photos'])})</button>
      </div>

      <!-- Gallery Photo Grid -->
      <div class="gallery-grid">
        {gallery_items_html}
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
            <span>Nature &amp; Adventure Club<br><span style="font-size: 0.85rem; font-weight: 400; color: #CBD5E1;">IIT Jammu</span></span>
          </div>
          <p style="color: #CBD5E1; margin-bottom: 20px; font-size: 0.95rem;">Exploring the wild, protecting the mountains, and creating lifelong student memories.</p>
          <div style="display: flex; gap: 15px;">
            <a href="https://www.instagram.com/nac_iitjmu/" target="_blank" style="font-size: 1.4rem; color: #CBD5E1;"><i class="fa-brands fa-instagram"></i></a>
            <a href="mailto:nac@iitjammu.ac.in" style="font-size: 1.4rem; color: #CBD5E1;"><i class="fa-solid fa-envelope"></i></a>
            <a href="https://wa.me/917015343304" target="_blank" style="font-size: 1.4rem; color: #CBD5E1;"><i class="fa-brands fa-whatsapp"></i></a>
          </div>
        </div>
        
        <div class="footer-col">
          <h3>Quick Links</h3>
          <ul>
            <li><a href="index.html">Home</a></li>
            <li><a href="about.html">About Us</a></li>
            <li><a href="events.html">Events &amp; Treks</a></li>
            <li><a href="gallery.html">Photo Gallery</a></li>
            <li><a href="team.html">Team &amp; Coordinators</a></li>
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
            <li><strong>Faculty Advisor:</strong><br>Dr. Ved Prakash Ranjan</li>
            <li style="margin-top: 10px;"><strong>Club Coordinator:</strong><br>Nitish (+91 7015343304)</li>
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
"""
    return full_page_html

def update_main_js():
    js_content = """/**
 * Nature and Adventure Club (NAC) IIT Jammu
 * Main JavaScript File: js/main.js
 */

document.addEventListener('DOMContentLoaded', () => {

    // 1. NAVBAR SCROLL EFFECT
    const initNavbarScroll = () => {
        const navbar = document.querySelector('.navbar') || document.getElementById('navbar');
        if (!navbar) return;

        const handleScroll = () => {
            if (window.scrollY > 40) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        };
        window.addEventListener('scroll', handleScroll, { passive: true });
        handleScroll();
    };

    // 2. MOBILE MENU DRAWER
    const initMobileMenu = () => {
        const hamburger = document.querySelector('.hamburger') || document.querySelector('.mobile-menu-btn');
        const navLinks = document.querySelector('.nav-links');
        if (!hamburger || !navLinks) return;

        hamburger.addEventListener('click', (e) => {
            e.stopPropagation();
            navLinks.classList.toggle('active');
            hamburger.classList.toggle('active');
        });

        document.querySelectorAll('.nav-links a').forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                hamburger.classList.remove('active');
            });
        });
    };

    // 3. SCROLL REVEAL ANIMATIONS
    const initScrollReveals = () => {
        const revealElements = document.querySelectorAll('.slide-up, .slide-in-left, .slide-in-right, .fade-in');
        if (!revealElements.length) return;

        const observer = new IntersectionObserver((entries, obs) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active', 'visible');
                    obs.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });

        revealElements.forEach(el => observer.observe(el));
    };

    // 4. INTERACTIVE TRIP ALBUM & GALLERY FILTER SYSTEM
    const initGalleryFilter = () => {
        const filterButtons = document.querySelectorAll('[data-filter], .filter-btn');
        const galleryItems = document.querySelectorAll('.gallery-item');
        const albumCards = document.querySelectorAll('.trip-album-card');

        if (!galleryItems.length) return;

        const applyFilter = (filterValue) => {
            // Update filter pill UI
            filterButtons.forEach(btn => {
                if (btn.getAttribute('data-filter') === filterValue) {
                    btn.classList.add('active');
                } else {
                    btn.classList.remove('active');
                }
            });

            // Show/Hide items with animation
            galleryItems.forEach(item => {
                const category = item.getAttribute('data-category');
                if (filterValue === 'all' || category === filterValue) {
                    item.style.display = 'block';
                    item.style.animation = 'none';
                    // Trigger reflow
                    void item.offsetWidth;
                    item.style.animation = 'albumFadeIn 0.4s ease forwards';
                } else {
                    item.style.display = 'none';
                }
            });
        };

        // Filter button event listeners
        filterButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const filterVal = btn.getAttribute('data-filter');
                if (filterVal) {
                    applyFilter(filterVal);
                    // Smooth scroll to gallery grid if clicked from album section
                    if (btn.classList.contains('btn-album-action')) {
                        const gridSection = document.getElementById('gallery-grid-section');
                        if (gridSection) {
                            gridSection.scrollIntoView({ behavior: 'smooth' });
                        }
                    }
                }
            });
        });

        // Album card click listener
        albumCards.forEach(card => {
            card.addEventListener('click', () => {
                const tripId = card.getAttribute('data-trip');
                if (tripId) {
                    applyFilter(tripId);
                    const gridSection = document.getElementById('gallery-grid-section');
                    if (gridSection) {
                        gridSection.scrollIntoView({ behavior: 'smooth' });
                    }
                }
            });
        });
    };

    // 5. FULL-SCREEN LIGHTBOX MODAL WITH ARROW NAVIGATION
    const initLightbox = () => {
        const modal = document.getElementById('lightbox-modal');
        const modalImg = document.getElementById('lightbox-img');
        const modalCaption = document.getElementById('lightbox-caption');
        const closeBtn = document.getElementById('lightbox-close');
        const prevBtn = document.getElementById('lightbox-prev');
        const nextBtn = document.getElementById('lightbox-next');

        if (!modal || !modalImg) return;

        let visibleItems = [];
        let currentIndex = 0;

        const updateLightboxContent = () => {
            if (!visibleItems.length) return;
            const currentItem = visibleItems[currentIndex];
            const fullSrc = currentItem.getAttribute('data-full') || currentItem.querySelector('img').src;
            const caption = currentItem.getAttribute('data-caption') || currentItem.querySelector('.gallery-overlay span')?.innerText || '';

            modalImg.src = fullSrc;
            modalCaption.innerText = `[${currentIndex + 1} / ${visibleItems.length}] ${caption}`;
        };

        const openLightbox = (index) => {
            visibleItems = Array.from(document.querySelectorAll('.gallery-item')).filter(
                item => item.style.display !== 'none'
            );
            if (!visibleItems.length) return;
            currentIndex = index;
            updateLightboxContent();
            modal.classList.add('active');
            document.body.style.overflow = 'hidden';
        };

        const closeLightbox = () => {
            modal.classList.remove('active');
            document.body.style.overflow = '';
        };

        // Attach click listeners to all gallery items
        document.querySelectorAll('.gallery-item').forEach((item) => {
            item.addEventListener('click', () => {
                visibleItems = Array.from(document.querySelectorAll('.gallery-item')).filter(
                    i => i.style.display !== 'none'
                );
                const idx = visibleItems.indexOf(item);
                openLightbox(idx >= 0 ? idx : 0);
            });
        });

        if (closeBtn) closeBtn.addEventListener('click', closeLightbox);

        if (modal) {
            modal.addEventListener('click', (e) => {
                if (e.target === modal) closeLightbox();
            });
        }

        if (prevBtn) {
            prevBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                if (visibleItems.length > 0) {
                    currentIndex = (currentIndex - 1 + visibleItems.length) % visibleItems.length;
                    updateLightboxContent();
                }
            });
        }

        if (nextBtn) {
            nextBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                if (visibleItems.length > 0) {
                    currentIndex = (currentIndex + 1) % visibleItems.length;
                    updateLightboxContent();
                }
            });
        }

        // Keyboard arrow & Escape navigation
        document.addEventListener('keydown', (e) => {
            if (!modal.classList.contains('active')) return;
            if (e.key === 'Escape') closeLightbox();
            if (e.key === 'ArrowLeft' && prevBtn) prevBtn.click();
            if (e.key === 'ArrowRight' && nextBtn) nextBtn.click();
        });
    };

    initNavbarScroll();
    initMobileMenu();
    initScrollReveals();
    initGalleryFilter();
    initLightbox();
});
"""
    return js_content

def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        trips_data = json.load(f)

    # 1. Update css/style.css & index.css
    css_enhancements = get_gallery_css()
    
    style_css_path = BASE_DIR / "css" / "style.css"
    with open(style_css_path, "r", encoding="utf-8") as f:
        style_content = f.read()
    if "INTERACTIVE TRIP ALBUMS & GALLERY ENHANCEMENTS" not in style_content:
        with open(style_css_path, "a", encoding="utf-8") as f:
            f.write("\n\n" + css_enhancements)
        print("Appended gallery styles to css/style.css")

    index_css_path = BASE_DIR / "index.css"
    with open(index_css_path, "r", encoding="utf-8") as f:
        index_css_content = f.read()
    if "INTERACTIVE TRIP ALBUMS & GALLERY ENHANCEMENTS" not in index_css_content:
        with open(index_css_path, "a", encoding="utf-8") as f:
            f.write("\n\n" + css_enhancements)
        print("Appended gallery styles to index.css")

    # 2. Write gallery.html
    gallery_html_content = generate_gallery_html(trips_data)
    gallery_html_path = BASE_DIR / "gallery.html"
    with open(gallery_html_path, "w", encoding="utf-8") as f:
        f.write(gallery_html_content)
    print("Updated gallery.html")

    # 3. Update js/main.js and index.js
    main_js_content = update_main_js()
    main_js_path = BASE_DIR / "js" / "main.js"
    with open(main_js_path, "w", encoding="utf-8") as f:
        f.write(main_js_content)
    print("Updated js/main.js")

    index_js_path = BASE_DIR / "index.js"
    with open(index_js_path, "w", encoding="utf-8") as f:
        f.write(main_js_content)
    print("Updated index.js")

if __name__ == "__main__":
    main()
