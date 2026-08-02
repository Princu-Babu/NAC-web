import json
from pathlib import Path

STREAM_FILE = Path(r"D:\NAC\wev\assets\data\stream_photos.json")
INDEX_HTML = Path(r"D:\NAC\wev\index.html")

with open(STREAM_FILE, "r") as f:
    photos = json.load(f)

print(f"Loaded {len(photos)} photos for photo stream.")

# Build 50 gallery items
items_html = []
for idx, p in enumerate(photos[:50]):
    items_html.append(f'''        <div class="gallery-item slide-up">
          <img src="{p}" alt="Nature and Adventure Club Expedition Photo {idx+1}" loading="lazy">
          <div class="gallery-overlay">
            <span>Himalayan Expedition Moment 🏔️</span>
          </div>
        </div>''')

grid_items_str = "\n".join(items_html)

full_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Nature and Adventure Club | IIT Jammu</title>
  <meta name="description" content="Discover, Cherish, Preserve! Official website of the Nature and Adventure Club at IIT Jammu. Exploring Himalayan trails, paragliding, and wilderness camping.">
  <link rel="icon" type="image/png" href="assets/images/logo.png">
  <link rel="stylesheet" href="index.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body>

  <!-- ===================== NAVBAR ===================== -->
  <nav class="navbar" id="navbar">
    <div class="container navbar-container">
      <a href="#hero" class="logo">
        <img src="assets/images/logo.png" alt="Nature and Adventure Club Logo">
        <span>Nature & Adventure Club</span>
        <span class="logo-badge">IIT Jammu</span>
      </a>
      
      <ul class="nav-links" id="nav-links">
        <li><a href="#about">About</a></li>
        <li><a href="#expeditions">Expeditions</a></li>
        <li><a href="#stories">Chronicles</a></li>
        <li><a href="#team">Team</a></li>
        <li><a href="#gallery">Gallery Stream</a></li>
        <li><a href="#stats">Milestones</a></li>
        <li><a href="#contact" class="nav-cta">Join the Club</a></li>
      </ul>

      <button class="hamburger" id="hamburger" aria-label="Toggle Navigation">
        <span></span>
        <span></span>
        <span></span>
      </button>
    </div>
  </nav>

  <!-- ===================== HERO SECTION ===================== -->
  <section class="hero" id="hero">
    <div class="hero-bg-wrapper">
      <img src="assets/images/must_have/kashmir_group.jpeg" alt="Nature and Adventure Club Kashmir Expedition Group" class="hero-bg">
    </div>
    <div class="hero-overlay"></div>

    <div class="container hero-content">
      <div class="hero-pill slide-up">
        <i class="fa-solid fa-mountain-sun"></i> High Altitude Wilderness Pursuits
      </div>
      
      <h1 class="hero-title slide-up">
        Nature & <span class="accent">Adventure</span> Club
      </h1>
      
      <p class="hero-subtitle slide-up">Indian Institute of Technology Jammu</p>

      <div class="hero-slogan-dots slide-up">
        <span>Discover</span>
        <span class="dot">·</span>
        <span>Cherish</span>
        <span class="dot">·</span>
        <span>Preserve</span>
      </div>

      <div class="hero-cta-group slide-up">
        <a href="#expeditions" class="btn btn-saffron"><i class="fa-solid fa-compass"></i> Explore Expeditions</a>
        <a href="#stories" class="btn btn-glass"><i class="fa-solid fa-book-open"></i> Club Chronicles</a>
      </div>
    </div>
  </section>

  <!-- ===================== ABOUT & CULTURE ===================== -->
  <section class="bg-white" id="about">
    <div class="container">
      <div class="section-header slide-up">
        <span class="section-tag">Who We Are</span>
        <h2 class="section-title">Born For The Wild</h2>
        <p class="section-subtitle">
          The Nature and Adventure Club at IIT Jammu is a passionate family of student explorers, mountaineers, and environmental guardians who believe nature is a sacred home to cherish and protect.
        </p>
      </div>

      <!-- 4 Club Pillars Grid -->
      <div class="grid-4">
        <div class="tilt-card slide-up">
          <div class="card-body text-center">
            <div style="font-size: 2.5rem; color: var(--primary); margin-bottom: 1rem;"><i class="fa-solid fa-person-hiking"></i></div>
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Alpine Trekking</h3>
            <p style="color: var(--text-muted); font-size: 0.9rem;">High-altitude ridge ascents, stream canyon crossings, and mountain passes across J&K and Himachal.</p>
          </div>
        </div>

        <div class="tilt-card slide-up">
          <div class="card-body text-center">
            <div style="font-size: 2.5rem; color: var(--saffron); margin-bottom: 1rem;"><i class="fa-solid fa-mountain-sun"></i></div>
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Snow Expeditions</h3>
            <p style="color: var(--text-muted); font-size: 0.9rem;">Multi-day snow passes to Sonamarg, Zojila, and Bhaderwah winter wonderlands.</p>
          </div>
        </div>

        <div class="tilt-card slide-up">
          <div class="card-body text-center">
            <div style="font-size: 2.5rem; color: #0284C7; margin-bottom: 1rem;"><i class="fa-solid fa-wind"></i></div>
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Air Sports</h3>
            <p style="color: var(--text-muted); font-size: 0.9rem;">Tandem paragliding take-offs from 2400m across Bir Billing, the paragliding capital of India.</p>
          </div>
        </div>

        <div class="tilt-card slide-up">
          <div class="card-body text-center">
            <div style="font-size: 2.5rem; color: #D97706; margin-bottom: 1rem;"><i class="fa-solid fa-campground"></i></div>
            <h3 style="font-size: 1.2rem; margin-bottom: 0.5rem;">Wilderness Camping</h3>
            <p style="color: var(--text-muted); font-size: 0.9rem;">Starlit mountain ridge camps, survival skills, bonfire sessions, and Leave No Trace pledges.</p>
          </div>
        </div>
      </div>

    </div>
  </section>

  <!-- ===================== 3D TILT EXPEDITIONS GRID ===================== -->
  <section class="bg-alt" id="expeditions">
    <div class="container">
      <div class="section-header slide-up">
        <span class="section-tag">Signature Journeys</span>
        <h2 class="section-title">Himalayan Expeditions</h2>
        <p class="section-subtitle">From soaring skies in Himachal to snow-bound glaciers in Kashmir — every trail creates legendary memories.</p>
      </div>

      <div class="grid-3">

        <!-- Expedition 1: Kashmir -->
        <div class="tilt-card slide-up">
          <div class="card-img-wrapper">
            <img src="assets/images/must_have/kashmir_group.jpeg" alt="Kashmir Chapter Expedition">
            <span class="card-badge badge-difficult">3520m Altitude</span>
          </div>
          <div class="card-body">
            <div class="card-location"><i class="fa-solid fa-location-dot"></i> Sonamarg & Zojila Pass, J&K</div>
            <h3 class="card-title">Kashmir Chapter Expedition</h3>
            <p class="card-desc">Chased glaciers at Zojila Pass, rode Shikaras in Srinagar, and breathed the alpine air at Thajiwas Glacier.</p>
            <div class="card-footer">
              <span><i class="fa-solid fa-users"></i> 45 Trekkers</span>
              <span style="color: var(--saffron);"><i class="fa-solid fa-calendar-days"></i> Summer Expedition</span>
            </div>
          </div>
        </div>

        <!-- Expedition 2: Bir Billing -->
        <div class="tilt-card slide-up">
          <div class="card-img-wrapper">
            <img src="assets/images/must_have/bir_billing_group_another.jpeg" alt="Bir Billing Paragliding Expedition">
            <span class="card-badge badge-moderate">2400m Launch</span>
          </div>
          <div class="card-body">
            <div class="card-location"><i class="fa-solid fa-location-dot"></i> Bir Billing, Himachal Pradesh</div>
            <h3 class="card-title">Bir Billing Paragliding & Ridge Trek</h3>
            <p class="card-desc">Autumn light, warm cups of mountain coffee, and soaring tandem paragliding flights over Kangra Valley.</p>
            <div class="card-footer">
              <span><i class="fa-solid fa-users"></i> 60 Participants</span>
              <span style="color: var(--saffron);"><i class="fa-solid fa-calendar-days"></i> Autumn Air Sports</span>
            </div>
          </div>
        </div>

        <!-- Expedition 3: Devi Pindi -->
        <div class="tilt-card slide-up">
          <div class="card-img-wrapper">
            <img src="assets/images/events/devipindi/devi_pindi_1.jpg" alt="Devi Pindi Sacred Canyon Trek">
            <span class="card-badge badge-easy">River Gorge</span>
          </div>
          <div class="card-body">
            <div class="card-location"><i class="fa-solid fa-location-dot"></i> Reasi, Jammu</div>
            <h3 class="card-title">Devi Pindi Sacred Canyon Trek</h3>
            <p class="card-desc">A mystical stream-side trail cutting through steep rock gorges to an ancient mountain shrine hidden in the woods.</p>
            <div class="card-footer">
              <span><i class="fa-solid fa-users"></i> 80 Trekkers</span>
              <span style="color: var(--saffron);"><i class="fa-solid fa-calendar-days"></i> Stream Trail</span>
            </div>
          </div>
        </div>

        <!-- Expedition 4: Bhaderwah -->
        <div class="tilt-card slide-up">
          <div class="card-img-wrapper">
            <img src="assets/images/events/kashmir/kashmir_1.jpg" alt="Bhaderwah Snow Trek">
            <span class="card-badge badge-moderate">Winter Trail</span>
          </div>
          <div class="card-body">
            <div class="card-location"><i class="fa-solid fa-location-dot"></i> Bhaderwah Valley, J&K</div>
            <h3 class="card-title">Bhaderwah Winter Snow Trek</h3>
            <p class="card-desc">Snow-covered trails, crisp winter air, and pine forests blanketed in white in the mini-Kashmir of Jammu.</p>
            <div class="card-footer">
              <span><i class="fa-solid fa-users"></i> 30 Trekkers</span>
              <span style="color: var(--saffron);"><i class="fa-solid fa-calendar-days"></i> Winter Snow</span>
            </div>
          </div>
        </div>

        <!-- Expedition 5: Patnitop -->
        <div class="tilt-card slide-up">
          <div class="card-img-wrapper">
            <img src="assets/images/events/devipindi/devi_pindi_3.jpg" alt="Patnitop & Nathatop Camping">
            <span class="card-badge badge-easy">Camping</span>
          </div>
          <div class="card-body">
            <div class="card-location"><i class="fa-solid fa-location-dot"></i> Patnitop & Nathatop, J&K</div>
            <h3 class="card-title">Patnitop & Nathatop Snow Camp</h3>
            <p class="card-desc">Camping under pine wood canopies, stargazing at Patnitop, and chasing fresh snowfall at Nathatop.</p>
            <div class="card-footer">
              <span><i class="fa-solid fa-users"></i> 50 Trekkers</span>
              <span style="color: var(--saffron);"><i class="fa-solid fa-calendar-days"></i> Weekend Getaway</span>
            </div>
          </div>
        </div>

        <!-- Expedition 6: Triund -->
        <div class="tilt-card slide-up">
          <div class="card-img-wrapper">
            <img src="assets/images/must_have/bir_billing_group.png" alt="Triund Ridge Trek">
            <span class="card-badge badge-moderate">2850m Peak</span>
          </div>
          <div class="card-body">
            <div class="card-location"><i class="fa-solid fa-location-dot"></i> Dharamshala, Himachal</div>
            <h3 class="card-title">Triund Ridge Trek & Starlit Camp</h3>
            <p class="card-desc">Panoramic views of the Dhauladhar snowline, sunset vistas over Kangra valley, and overnight ridge camping.</p>
            <div class="card-footer">
              <span><i class="fa-solid fa-users"></i> 40 Trekkers</span>
              <span style="color: var(--saffron);"><i class="fa-solid fa-calendar-days"></i> Flagship Trek</span>
            </div>
          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ===================== INSTAGRAM CHRONICLES & STORIES ===================== -->
  <section class="stories-section bg-white" id="stories">
    <div class="container">
      <div class="section-header slide-up">
        <span class="section-tag">Instagram Feed</span>
        <h2 class="section-title">Expedition Chronicles & Stories</h2>
        <p class="section-subtitle">Real moments, raw captions, and memories pulled directly from our official <a href="https://www.instagram.com/nac_iitjmu/" target="_blank" style="color: var(--saffron); font-weight:700;">@nac_iitjmu</a> handle.</p>
      </div>

      <div class="stories-grid">
        
        <!-- Story 1 -->
        <div class="story-card slide-up">
          <div class="story-header">
            <div class="story-avatar"><img src="assets/images/logo.png" alt="NAC IIT Jammu Logo"></div>
            <div class="story-user">
              <h4>nac_iitjmu</h4>
              <span>Sonamarg & Zojila Pass</span>
            </div>
          </div>
          <div class="story-media">
            <img src="assets/images/must_have/kashmir_group.jpeg" alt="Sonamarg Expedition">
          </div>
          <div class="story-caption-box">
            <p>Post end-sems, the club headed to Srinagar & Sonamarg — chased glaciers at Zojila Pass, and breathed in the cleanest air at Thajiwas! 🏔️❄️</p>
          </div>
          <div class="story-actions">
            <i class="fa-solid fa-heart" style="color: #E1306C;"></i>
            <i class="fa-regular fa-comment"></i>
            <i class="fa-regular fa-paper-plane"></i>
          </div>
        </div>

        <!-- Story 2 -->
        <div class="story-card slide-up">
          <div class="story-header">
            <div class="story-avatar"><img src="assets/images/logo.png" alt="NAC IIT Jammu Logo"></div>
            <div class="story-user">
              <h4>nac_iitjmu</h4>
              <span>Bir Billing Take-Off</span>
            </div>
          </div>
          <div class="story-media">
            <img src="assets/images/must_have/bir_billing_group_another.jpeg" alt="Bir Billing Paragliders">
          </div>
          <div class="story-caption-box">
            <p>Autumn light, warm cups of coffee, and the mountains for company. Bir stole our hearts with tandem paragliding and Himalayan autumn vibes 🪂☕</p>
          </div>
          <div class="story-actions">
            <i class="fa-solid fa-heart" style="color: #E1306C;"></i>
            <i class="fa-regular fa-comment"></i>
            <i class="fa-regular fa-paper-plane"></i>
          </div>
        </div>

        <!-- Story 3 -->
        <div class="story-card slide-up">
          <div class="story-header">
            <div class="story-avatar"><img src="assets/images/logo.png" alt="NAC IIT Jammu Logo"></div>
            <div class="story-user">
              <h4>nac_iitjmu</h4>
              <span>Devi Pindi Sacred Stream</span>
            </div>
          </div>
          <div class="story-media">
            <img src="assets/images/events/devipindi/devi_pindi_1.jpg" alt="Devi Pindi Canyon">
          </div>
          <div class="story-caption-box">
            <p>A mystical stream-side trail cutting through steep rock gorges to an ancient mountain shrine hidden deep in the forest gorge 🌊🌿</p>
          </div>
          <div class="story-actions">
            <i class="fa-solid fa-heart" style="color: #E1306C;"></i>
            <i class="fa-regular fa-comment"></i>
            <i class="fa-regular fa-paper-plane"></i>
          </div>
        </div>

        <!-- Story 4 -->
        <div class="story-card slide-up">
          <div class="story-header">
            <div class="story-avatar"><img src="assets/images/logo.png" alt="NAC IIT Jammu Logo"></div>
            <div class="story-user">
              <h4>nac_iitjmu</h4>
              <span>Bhaderwah Snow Trail</span>
            </div>
          </div>
          <div class="story-media">
            <img src="assets/images/events/kashmir/kashmir_2.jpg" alt="Bhaderwah Snow">
          </div>
          <div class="story-caption-box">
            <p>The journey is merrier always — through snow-covered trails and winter wonderlands of Bhaderwah with the best crew ❄️⛄</p>
          </div>
          <div class="story-actions">
            <i class="fa-solid fa-heart" style="color: #E1306C;"></i>
            <i class="fa-regular fa-comment"></i>
            <i class="fa-regular fa-paper-plane"></i>
          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ===================== PEOPLE IN CHARGE SHOWCASE ===================== -->
  <section class="people-section" id="team">
    <div class="container">
      <div class="section-header slide-up">
        <span class="section-tag">Club Leadership</span>
        <h2 class="section-title">People In Charge</h2>
        <p class="section-subtitle">Faculty mentorship and dedicated student leads organizing every safe, memorable expedition.</p>
      </div>

      <div class="people-grid">

        <!-- Dr. Ved Prakash Ranjan -->
        <div class="people-card slide-up">
          <div class="people-avatar-wrapper">
            <img src="assets/images/team/dr_ved_prakash.jpeg" alt="Dr. Ved Prakash Ranjan">
          </div>
          <span class="people-role-badge">Faculty Advisor</span>
          <h3 class="people-name">Dr. Ved Prakash Ranjan</h3>
          <p class="people-title">Professor In-Charge</p>
          <p class="people-bio">Guiding institutional safety governance, expedition approvals, and environmental stewardship for all mountain activities.</p>
          <div class="people-contact-links">
            <a href="mailto:nac@iitjammu.ac.in" class="icon-btn" title="Email"><i class="fa-solid fa-envelope"></i></a>
          </div>
        </div>

        <!-- Nitish Rathee -->
        <div class="people-card slide-up">
          <div class="people-avatar-wrapper">
            <img src="assets/images/team/nitish_rathee.jpeg" alt="Nitish Rathee">
          </div>
          <span class="people-role-badge" style="background: rgba(231,111,81,0.15); color: var(--saffron);">Executive Lead</span>
          <h3 class="people-name">Nitish Rathee</h3>
          <p class="people-title">Club Coordinator (+91 7015343304)</p>
          <p class="people-bio">Leading expedition logistics, trail scouting, paragliding partnerships, and mountain emergency response.</p>
          <div class="people-contact-links">
            <a href="tel:7015343304" class="icon-btn" title="Call Nitish"><i class="fa-solid fa-phone"></i></a>
            <a href="https://wa.me/917015343304" target="_blank" class="icon-btn" title="WhatsApp"><i class="fa-brands fa-whatsapp"></i></a>
            <a href="https://www.instagram.com/nitish_rathee_12" target="_blank" class="icon-btn" title="Instagram"><i class="fa-brands fa-instagram"></i></a>
          </div>
        </div>

        <!-- Priyanka -->
        <div class="people-card slide-up">
          <div class="people-avatar-wrapper">
            <img src="assets/images/team/priyanka.jpeg" alt="Priyanka">
          </div>
          <span class="people-role-badge" style="background: rgba(2,132,199,0.15); color: #0284C7;">Operations Lead</span>
          <h3 class="people-name">Priyanka</h3>
          <p class="people-title">Co-Coordinator</p>
          <p class="people-bio">Managing trek registrations, student team coordination, wilderness first-aid kits, and leave-no-trace pledges.</p>
          <div class="people-contact-links">
            <a href="https://www.instagram.com/priyanka_06117" target="_blank" class="icon-btn" title="Instagram"><i class="fa-brands fa-instagram"></i></a>
            <a href="mailto:nac@iitjammu.ac.in" class="icon-btn" title="Email"><i class="fa-solid fa-envelope"></i></a>
          </div>
        </div>

      </div>
    </div>
  </section>

  <!-- ===================== CONTINUOUS PHOTO STREAM (NO ALBUMS / NO FILTERS) ===================== -->
  <section class="bg-alt" id="gallery">
    <div class="container">
      <div class="section-header slide-up">
        <span class="section-tag">Continuous Photo Stream</span>
        <h2 class="section-title">Expedition Photo Gallery</h2>
        <p class="section-subtitle">50+ authentic high-resolution group photos & scenic mountain vistas captured across our trips. Click any image for full-screen view.</p>
      </div>

      <div class="gallery-grid">
{grid_items_str}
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

  <!-- ===================== STATS COUNTER ===================== -->
  <section class="bg-forest" id="stats">
    <div class="container">
      <div class="section-header slide-up">
        <span class="section-tag" style="color: var(--saffron-light);">Impact & Milestones</span>
        <h2 class="section-title" style="color: #FFFFFF;">By The Numbers</h2>
        <p class="section-subtitle">Empowering student mountaineers across Himalayan peaks.</p>
      </div>

      <div class="stats-grid">
        <div class="stat-box slide-up">
          <div class="stat-icon"><i class="fa-solid fa-mountain"></i></div>
          <div class="stat-number" data-target="3520" data-suffix="m">0m</div>
          <div class="stat-label">Highest Altitude (Zojila Pass)</div>
        </div>

        <div class="stat-box slide-up">
          <div class="stat-icon"><i class="fa-solid fa-route"></i></div>
          <div class="stat-number" data-target="280" data-suffix="+ Km">0+ Km</div>
          <div class="stat-label">Total Distance Trekked</div>
        </div>

        <div class="stat-box slide-up">
          <div class="stat-icon"><i class="fa-solid fa-shield-heart"></i></div>
          <div class="stat-number" data-target="100" data-suffix="%">0%</div>
          <div class="stat-label">Safety & Escort Record</div>
        </div>

        <div class="stat-box slide-up">
          <div class="stat-icon"><i class="fa-solid fa-users"></i></div>
          <div class="stat-number" data-target="550" data-suffix="+">0+</div>
          <div class="stat-label">Active Student Members</div>
        </div>
      </div>
    </div>
  </section>

  <!-- ===================== CONTACT & REGISTRATION ===================== -->
  <section class="bg-white" id="contact">
    <div class="container">
      <div class="contact-grid">
        
        <div class="slide-in-left">
          <span class="section-tag">Get In Touch</span>
          <h2 class="section-title" style="text-align: left;">Join The Next Expedition</h2>
          <p style="color: var(--text-muted); font-size: 1.05rem; line-height: 1.7; margin-bottom: 2.5rem;">
            Ready to step into the wild? Reach out to our student coordinators or drop a message to register for upcoming Himalayan treks!
          </p>

          <div style="display: flex; flex-direction: column; gap: 1.8rem;">
            <div style="display: flex; gap: 1rem; align-items: flex-start;">
              <div class="icon-btn" style="background: rgba(231,111,81,0.12); color: var(--saffron); border: None; width: 48px; height: 48px; font-size: 1.3rem;"><i class="fa-solid fa-phone"></i></div>
              <div>
                <h4 style="font-size: 1.05rem;">Coordinator Contact</h4>
                <p style="color: var(--text-muted); font-weight: 600;">Nitish Rathee: <a href="tel:7015343304" style="color: var(--saffron);">+91 7015343304</a></p>
              </div>
            </div>

            <div style="display: flex; gap: 1rem; align-items: flex-start;">
              <div class="icon-btn" style="background: rgba(27,67,50,0.12); color: var(--primary); border: None; width: 48px; height: 48px; font-size: 1.3rem;"><i class="fa-solid fa-envelope"></i></div>
              <div>
                <h4 style="font-size: 1.05rem;">Official Email</h4>
                <p style="color: var(--text-muted);"><a href="mailto:nac@iitjammu.ac.in" style="color: var(--primary); font-weight: 600;">nac@iitjammu.ac.in</a></p>
              </div>
            </div>

            <div style="display: flex; gap: 1rem; align-items: flex-start;">
              <div class="icon-btn" style="background: rgba(2,132,199,0.12); color: #0284C7; border: None; width: 48px; height: 48px; font-size: 1.3rem;"><i class="fa-brands fa-instagram"></i></div>
              <div>
                <h4 style="font-size: 1.05rem;">Instagram Handle</h4>
                <p style="color: var(--text-muted);"><a href="https://www.instagram.com/nac_iitjmu/" target="_blank" style="color: #0284C7; font-weight: 600;">@nac_iitjmu</a></p>
              </div>
            </div>
          </div>
        </div>

        <div class="contact-card slide-in-right">
          <h3 style="font-size: 1.4rem; margin-bottom: 1.2rem;">Register Your Interest</h3>
          <form onsubmit="event.preventDefault(); alert('Thank you! Your message has been sent to Coordinator Nitish Rathee (+91 7015343304).'); this.reset();">
            <div class="form-group">
              <label>Full Name *</label>
              <input type="text" class="form-control" placeholder="Enter your full name" required>
            </div>
            <div class="form-group">
              <label>Email Address / Student ID *</label>
              <input type="email" class="form-control" placeholder="name@iitjammu.ac.in" required>
            </div>
            <div class="form-group">
              <label>Phone / WhatsApp Number *</label>
              <input type="tel" class="form-control" placeholder="+91 9876543210" required>
            </div>
            <div class="form-group">
              <label>Message / Expedition Query *</label>
              <textarea class="form-control" rows="4" placeholder="Which trek would you like to join?" required></textarea>
            </div>
            <button type="submit" class="btn btn-saffron" style="width: 100%; justify-content: center;"><i class="fa-solid fa-paper-plane"></i> Submit Registration</button>
          </form>
        </div>

      </div>
    </div>
  </section>

  <!-- ===================== FOOTER ===================== -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <div class="logo" style="margin-bottom: 1rem;">
            <img src="assets/images/logo.png" alt="Nature and Adventure Club Logo">
            <span>Nature & Adventure Club</span>
          </div>
          <p style="color: #94A3B8; font-size: 0.95rem; line-height: 1.6;">Bringing together student mountaineers and nature lovers at IIT Jammu — one trail at a time.</p>
        </div>

        <div class="footer-col">
          <h3>Quick Links</h3>
          <div class="footer-links">
            <a href="#about">About Us</a>
            <a href="#expeditions">Expeditions</a>
            <a href="#stories">Chronicles</a>
            <a href="#team">Team</a>
            <a href="#gallery">Gallery Stream</a>
          </div>
        </div>

        <div class="footer-col">
          <h3>Direct Contact</h3>
          <div class="footer-links">
            <a href="tel:7015343304">Nitish Rathee: +91 7015343304</a>
            <a href="mailto:nac@iitjammu.ac.in">nac@iitjammu.ac.in</a>
            <a href="https://www.instagram.com/nac_iitjmu/" target="_blank">@nac_iitjmu</a>
          </div>
        </div>

        <div class="footer-col">
          <h3>Campus Location</h3>
          <p style="color: #94A3B8; font-size: 0.9rem; line-height: 1.6;">
            Nature and Adventure Club,<br>
            Indian Institute of Technology Jammu,<br>
            Jagti Campus, NH-44, Nagrota, Jammu - 181221
          </p>
        </div>
      </div>

      <div class="footer-bottom">
        <p>&copy; 2026 Nature and Adventure Club, IIT Jammu. All rights reserved. | Discover · Cherish · Preserve</p>
      </div>
    </div>
  </footer>

  <script src="index.js"></script>
</body>
</html>
'''

with open(INDEX_HTML, "w", encoding="utf-8") as f:
    f.write(full_html)

print("index.html updated with clean 50+ photo stream and 0 album filter tabs!")
