/**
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

        // URL Query Parameter auto-filter check (e.g., ?filter=bir)
        const urlParams = new URLSearchParams(window.location.search);
        const filterParam = urlParams.get('filter');
        if (filterParam) {
            applyFilter(filterParam);
        }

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
