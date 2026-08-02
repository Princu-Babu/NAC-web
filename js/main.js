/**
 * Nature and Adventure Club (NAC) IIT Jammu
 * Main JavaScript File: js/main.js
 * 
 * Features:
 * 1. Navbar Scroll Effect: Add .scrolled class to .navbar when scrollY > 40.
 * 2. Mobile Menu Drawer: Toggle .active class on .nav-links and hamburger icon on click. Close menu when clicking outside or clicking any nav link.
 * 3. Scroll Reveal Animations: IntersectionObserver for .slide-up, .slide-in-left, .slide-in-right, .fade-in elements.
 * 4. Gallery Filter System: Filter buttons with data-filter attribute (all, kashmir, devipindi, bir_billing, triund, bhaderwah, patnitop). Show/hide gallery items matching data-category smoothly.
 * 5. Interactive Lightbox Modal: Click gallery item to open lightbox modal (#lightbox-modal, #lightbox-img, #lightbox-caption), prev/next navigation, ESC & arrow key navigation.
 * 6. Counter Animation for Stats: Animate stat numbers (.stat-number) from 0 to target value when scrolled into view.
 * 7. Active Nav Link Highlighting based on current page URL & section scroll position.
 */

document.addEventListener('DOMContentLoaded', () => {

    // =========================================================================
    // 1. NAVBAR SCROLL EFFECT
    // =========================================================================
    const initNavbarScroll = () => {
        const navbar = document.querySelector('.navbar') || document.getElementById('navbar');
        const scrollTopBtn = document.getElementById('scroll-top') || document.querySelector('.scroll-top');

        if (!navbar) return;

        const handleScroll = () => {
            const scrollPos = window.scrollY || document.documentElement.scrollTop;

            // Add .scrolled class when scrollY > 40
            if (scrollPos > 40) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }

            // Scroll-to-top button visibility
            if (scrollTopBtn) {
                if (scrollPos > 300) {
                    scrollTopBtn.classList.add('visible');
                } else {
                    scrollTopBtn.classList.remove('visible');
                }
            }
        };

        window.addEventListener('scroll', handleScroll, { passive: true });
        handleScroll(); // Initial check on load

        if (scrollTopBtn) {
            scrollTopBtn.addEventListener('click', () => {
                window.scrollTo({
                    top: 0,
                    behavior: 'smooth'
                });
            });
        }
    };

    // =========================================================================
    // 2. MOBILE MENU DRAWER
    // =========================================================================
    const initMobileMenu = () => {
        const hamburger = document.querySelector('.hamburger') || 
                          document.getElementById('hamburger') || 
                          document.querySelector('.mobile-menu-btn') || 
                          document.querySelector('.menu-toggle');
        const navLinks = document.querySelector('.nav-links') || document.getElementById('nav-links');

        if (!hamburger || !navLinks) return;

        // Toggle .active class on .nav-links and hamburger icon on click
        hamburger.addEventListener('click', (e) => {
            e.stopPropagation();
            const isActive = navLinks.classList.contains('active');
            navLinks.classList.toggle('active');
            hamburger.classList.toggle('active');
            hamburger.setAttribute('aria-expanded', !isActive);
        });

        // Close menu when clicking any nav link
        const links = navLinks.querySelectorAll('a');
        links.forEach(link => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('active');
                hamburger.classList.remove('active');
                hamburger.setAttribute('aria-expanded', 'false');
            });
        });

        // Close menu when clicking outside
        document.addEventListener('click', (e) => {
            if (navLinks.classList.contains('active')) {
                if (!navLinks.contains(e.target) && !hamburger.contains(e.target)) {
                    navLinks.classList.remove('active');
                    hamburger.classList.remove('active');
                    hamburger.setAttribute('aria-expanded', 'false');
                }
            }
        });
    };

    // =========================================================================
    // 3. SCROLL REVEAL ANIMATIONS
    // =========================================================================
    const initScrollReveals = () => {
        const revealElements = document.querySelectorAll(
            '.slide-up, .slide-in-left, .slide-in-right, .fade-in, .reveal-up, .reveal-left, .reveal-right'
        );

        if (revealElements.length === 0) return;

        const observerOptions = {
            root: null,
            rootMargin: '0px 0px -50px 0px',
            threshold: 0.15
        };

        const revealObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('active', 'visible', 'revealed');
                    entry.target.style.animationPlayState = 'running';
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);

        revealElements.forEach(el => {
            revealObserver.observe(el);
        });
    };

    // =========================================================================
    // 4. GALLERY FILTER SYSTEM
    // =========================================================================
    const initGalleryFilter = () => {
        const filterButtons = document.querySelectorAll('[data-filter], .filter-btn, .tab-btn');
        const galleryItems = document.querySelectorAll('.gallery-item, [data-category]');

        if (filterButtons.length === 0 || galleryItems.length === 0) return;

        filterButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const filterValue = (btn.getAttribute('data-filter') || 'all').trim().toLowerCase();

                // Toggle active state on filter buttons
                filterButtons.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');

                // Filter items matching data-category
                galleryItems.forEach(item => {
                    const category = (item.getAttribute('data-category') || '').trim().toLowerCase();

                    if (filterValue === 'all' || filterValue === '*' || category === filterValue || category.includes(filterValue)) {
                        item.classList.remove('hide');
                        item.style.display = '';
                        setTimeout(() => {
                            item.style.opacity = '1';
                            item.style.transform = 'scale(1)';
                        }, 10);
                    } else {
                        item.style.opacity = '0';
                        item.style.transform = 'scale(0.8)';
                        item.classList.add('hide');
                        setTimeout(() => {
                            if (item.classList.contains('hide')) {
                                item.style.display = 'none';
                            }
                        }, 300);
                    }
                });
            });
        });
    };

    // =========================================================================
    // 5. INTERACTIVE LIGHTBOX MODAL
    // =========================================================================
    const initLightbox = () => {
        const modal = document.getElementById('lightbox-modal') || 
                      document.getElementById('lightbox') || 
                      document.querySelector('.lightbox-modal') || 
                      document.querySelector('.lightbox');
        const modalImg = document.getElementById('lightbox-img') || document.querySelector('.lightbox-image');
        const modalCaption = document.getElementById('lightbox-caption') || document.querySelector('.lightbox-caption');
        const closeBtn = document.getElementById('lightbox-close') || document.querySelector('.lightbox-close');
        const prevBtn = document.getElementById('lightbox-prev') || document.querySelector('.lightbox-prev');
        const nextBtn = document.getElementById('lightbox-next') || document.querySelector('.lightbox-next');
        const galleryContainer = document.querySelector('.gallery-grid') || document.querySelector('.gallery');

        if (!modal || !modalImg || !galleryContainer) return;

        let currentIndex = 0;
        let activeItems = [];

        // Helper: retrieve array of currently visible gallery items
        const getActiveItems = () => {
            const allItems = Array.from(document.querySelectorAll('.gallery-item, [data-category]'));
            return allItems.filter(item => {
                const isHidden = item.classList.contains('hide') || 
                                 item.style.display === 'none' || 
                                 getComputedStyle(item).display === 'none';
                return !isHidden;
            });
        };

        const getItemDetails = (item) => {
            const img = item.querySelector('img') || (item.tagName === 'IMG' ? item : null);
            const overlaySpan = item.querySelector('.gallery-item-overlay span') || 
                                item.querySelector('.gallery-overlay span') || 
                                item.querySelector('.gallery-caption') || 
                                item.querySelector('figcaption');

            const src = img ? (img.getAttribute('data-fullsize') || img.src) : '';
            const alt = img ? img.alt : '';
            const caption = overlaySpan ? overlaySpan.innerText : (item.getAttribute('data-caption') || alt || 'Nature & Adventure Club');

            return { src, alt, caption };
        };

        const showImage = (index) => {
            activeItems = getActiveItems();
            if (activeItems.length === 0) return;

            if (index < 0) {
                currentIndex = activeItems.length - 1;
            } else if (index >= activeItems.length) {
                currentIndex = 0;
            } else {
                currentIndex = index;
            }

            const item = activeItems[currentIndex];
            const details = getItemDetails(item);

            modalImg.src = details.src;
            modalImg.alt = details.alt || details.caption;
            
            if (modalCaption) {
                modalCaption.textContent = details.caption;
            }
        };

        const openLightbox = (item) => {
            activeItems = getActiveItems();
            const idx = activeItems.indexOf(item);
            currentIndex = idx !== -1 ? idx : 0;

            showImage(currentIndex);
            modal.classList.add('active');
            modal.style.display = 'flex';
            document.body.style.overflow = 'hidden'; // Prevent background scrolling
        };

        const closeLightbox = () => {
            modal.classList.remove('active');
            setTimeout(() => {
                if (!modal.classList.contains('active')) {
                    modal.style.display = '';
                }
            }, 300);
            document.body.style.overflow = ''; // Restore scrolling
        };

        // Open Lightbox on item click
        galleryContainer.addEventListener('click', (e) => {
            const item = e.target.closest('.gallery-item, [data-category]');
            if (item) {
                openLightbox(item);
            }
        });

        // Close Button
        if (closeBtn) {
            closeBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                closeLightbox();
            });
        }

        // Navigation Controls: Prev / Next
        if (prevBtn) {
            prevBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                showImage(currentIndex - 1);
            });
        }

        if (nextBtn) {
            nextBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                showImage(currentIndex + 1);
            });
        }

        // Close on clicking backdrop
        modal.addEventListener('click', (e) => {
            if (e.target === modal || e.target.classList.contains('lightbox-backdrop') || e.target.classList.contains('lightbox-overlay')) {
                closeLightbox();
            }
        });

        // Keyboard Controls: ESC to close, Left/Right arrows for navigation
        document.addEventListener('keydown', (e) => {
            const isOpen = modal.classList.contains('active') || modal.style.display === 'flex';
            if (!isOpen) return;

            if (e.key === 'Escape' || e.key === 'Esc') {
                closeLightbox();
            } else if (e.key === 'ArrowLeft') {
                showImage(currentIndex - 1);
            } else if (e.key === 'ArrowRight') {
                showImage(currentIndex + 1);
            }
        });
    };

    // =========================================================================
    // 6. COUNTER ANIMATION FOR STATS
    // =========================================================================
    const initCounterAnimation = () => {
        const statNumbers = document.querySelectorAll('.stat-number, [data-target]');
        if (statNumbers.length === 0) return;

        const animateCounter = (el) => {
            const targetAttr = el.getAttribute('data-target');
            const target = parseFloat(targetAttr || el.textContent.replace(/[^0-9.]/g, ''));
            if (isNaN(target)) return;

            // Preserve prefix and suffix formatting (+, %, m, km, etc.)
            const prefix = el.getAttribute('data-prefix') || '';
            const rawText = el.textContent.trim();
            const suffixMatches = rawText.match(/[^0-9.]+$/);
            const suffix = el.getAttribute('data-suffix') || (suffixMatches ? suffixMatches[0] : (targetAttr ? '+' : ''));

            const duration = 2000; // 2 seconds
            const fps = 60;
            const totalSteps = Math.round((duration / 1000) * fps);
            let step = 0;

            const timer = setInterval(() => {
                step++;
                const progress = step / totalSteps;
                // Cubic ease-out
                const easeOut = 1 - Math.pow(1 - progress, 3);
                const current = Math.floor(easeOut * target);

                if (step >= totalSteps) {
                    el.textContent = `${prefix}${target}${suffix}`;
                    clearInterval(timer);
                } else {
                    el.textContent = `${prefix}${current}${suffix}`;
                }
            }, 1000 / fps);
        };

        const counterObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.3 });

        statNumbers.forEach(stat => counterObserver.observe(stat));
    };

    // =========================================================================
    // 7. ACTIVE NAV LINK HIGHLIGHTING BASED ON CURRENT PAGE URL
    // =========================================================================
    const initActiveNavLinks = () => {
        const navLinks = document.querySelectorAll('.nav-links a, .navbar-nav a');
        if (navLinks.length === 0) return;

        const currentPath = window.location.pathname.split('/').pop() || 'index.html';
        const currentHash = window.location.hash;

        // 1. URL Path / Anchor matching
        navLinks.forEach(link => {
            const linkHref = link.getAttribute('href');
            if (!linkHref) return;

            const linkPath = linkHref.split('#')[0].split('/').pop();

            if (linkPath && linkPath === currentPath && currentPath !== 'index.html' && currentPath !== '') {
                link.classList.add('active');
            } else if (currentHash && linkHref === currentHash) {
                link.classList.add('active');
            }
        });

        // 2. ScrollSpy section observer for single-page sites
        const sections = document.querySelectorAll('section[id], header[id]');
        if (sections.length > 0) {
            const scrollSpyObserver = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const id = entry.target.getAttribute('id');
                        if (!id) return;

                        navLinks.forEach(link => {
                            const href = link.getAttribute('href');
                            if (href === `#${id}`) {
                                navLinks.forEach(l => l.classList.remove('active'));
                                link.classList.add('active');
                            }
                        });
                    }
                });
            }, {
                root: null,
                rootMargin: '-20% 0px -60% 0px',
                threshold: 0
            });

            sections.forEach(section => scrollSpyObserver.observe(section));
        }
    };

    // Execute all feature initializations
    initNavbarScroll();
    initMobileMenu();
    initScrollReveals();
    initGalleryFilter();
    initLightbox();
    initCounterAnimation();
    initActiveNavLinks();
});
