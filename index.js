document.addEventListener('DOMContentLoaded', () => {
    // 1. Navbar Scroll Effect
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
    }

    // 2. Mobile Hamburger Menu
    const hamburger = document.querySelector('.hamburger');
    const navLinks = document.querySelector('.nav-links');
    if (hamburger && navLinks) {
        hamburger.addEventListener('click', () => {
            hamburger.classList.toggle('active');
            navLinks.classList.toggle('active');
        });

        // Close menu when a nav link is clicked
        const navItems = navLinks.querySelectorAll('a');
        navItems.forEach(item => {
            item.addEventListener('click', () => {
                hamburger.classList.remove('active');
                navLinks.classList.remove('active');
            });
        });

        // Close menu on outside click
        document.addEventListener('click', (e) => {
            if (!navbar.contains(e.target) && navLinks.classList.contains('active')) {
                hamburger.classList.remove('active');
                navLinks.classList.remove('active');
            }
        });
    }

    // 3. Smooth Scroll Navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                e.preventDefault();
                const headerOffset = 80;
                const elementPosition = targetElement.getBoundingClientRect().top;
                const offsetPosition = elementPosition + window.scrollY - headerOffset;

                window.scrollTo({
                    top: offsetPosition,
                    behavior: "smooth"
                });
            }
        });
    });

    // 4. Scroll Reveal Animations (IntersectionObserver)
    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                // observer.unobserve(entry.target); // Optional: stop observing once revealed
            }
        });
    }, { threshold: 0.15, rootMargin: '0px 0px -50px 0px' });

    document.querySelectorAll('.reveal, .reveal-left, .reveal-right, .reveal-scale').forEach(el => {
        revealObserver.observe(el);
    });

    // 5. Animated Counters
    function animateCounter(element, target, duration = 2000) {
        let start = 0;
        const startTime = performance.now();

        function updateCounter(currentTime) {
            const elapsedTime = currentTime - startTime;
            const progress = Math.min(elapsedTime / duration, 1);
            
            // Easing out function
            const easeOutQuart = 1 - Math.pow(1 - progress, 4);
            const currentNumber = Math.floor(easeOutQuart * target);
            
            element.textContent = currentNumber + '+';

            if (progress < 1) {
                requestAnimationFrame(updateCounter);
            } else {
                element.textContent = target + '+';
            }
        }
        requestAnimationFrame(updateCounter);
    }

    function initCounters() {
        const statsSection = document.querySelector('.about-stats');
        const counterElements = document.querySelectorAll('.counter');
        
        if (!statsSection || counterElements.length === 0) return;

        let hasAnimated = false;

        const counterObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting && !hasAnimated) {
                    hasAnimated = true;
                    counterElements.forEach(counterEl => {
                        const target = parseInt(counterEl.getAttribute('data-target'), 10) || parseInt(counterEl.textContent, 10) || 0;
                        animateCounter(counterEl, target, 2000);
                    });
                }
            });
        }, { threshold: 0.5 });

        counterObserver.observe(statsSection);
    }

    // 6. Hero Typewriter Effect
    function initTypewriter() {
        const subtitleEl = document.querySelector('.hero-subtitle');
        if (!subtitleEl) return;
        
        const text = subtitleEl.getAttribute('data-text') || subtitleEl.textContent.trim() || 'Explore the Unseen';
        subtitleEl.textContent = '';
        subtitleEl.style.borderRight = '2px solid white'; // Blink cursor
        subtitleEl.style.whiteSpace = 'pre';
        
        // CSS for blinking cursor
        const style = document.createElement('style');
        style.innerHTML = `
            @keyframes blinkCursor {
                from, to { border-color: transparent }
                50% { border-color: white; }
            }
            .hero-subtitle {
                animation: blinkCursor 1s step-end infinite;
            }
        `;
        document.head.appendChild(style);

        let i = 0;
        function typeWriter() {
            if (i < text.length) {
                subtitleEl.textContent += text.charAt(i);
                i++;
                setTimeout(typeWriter, 50);
            }
        }
        
        setTimeout(typeWriter, 500);
    }

    // 7. Hero Floating Particles
    function createParticles() {
        const container = document.querySelector('.hero-particles');
        if (!container) return;

        // Inject dynamic CSS for particles
        const style = document.createElement('style');
        style.innerHTML = `
            @keyframes float-particle {
                0% { transform: translateY(100vh) translateX(0px); opacity: 0; }
                10% { opacity: var(--max-opacity); }
                90% { opacity: var(--max-opacity); }
                100% { transform: translateY(-100px) translateX(var(--drift)); opacity: 0; }
            }
            .hero-particle {
                position: absolute;
                border-radius: 50%;
                background-color: white;
                bottom: -10px;
                pointer-events: none;
                animation: float-particle linear infinite;
            }
        `;
        document.head.appendChild(style);

        for (let i = 0; i < 30; i++) {
            const particle = document.createElement('div');
            particle.classList.add('hero-particle');
            
            const size = Math.random() * 5 + 3; // 3 to 8px
            const posX = Math.random() * 100; // 0 to 100%
            const maxOpacity = Math.random() * 0.4 + 0.1; // 0.1 to 0.5
            const duration = Math.random() * 12 + 8; // 8 to 20s
            const delay = Math.random() * 10; // 0 to 10s
            const drift = (Math.random() - 0.5) * 100; // -50px to 50px
            
            particle.style.width = `${size}px`;
            particle.style.height = `${size}px`;
            particle.style.left = `${posX}%`;
            particle.style.setProperty('--max-opacity', maxOpacity);
            particle.style.setProperty('--drift', `${drift}px`);
            particle.style.animationDuration = `${duration}s`;
            particle.style.animationDelay = `-${delay}s`; // start midway occasionally
            
            container.appendChild(particle);
        }
    }

    // 8. Gallery Lightbox
    const lightbox = {
        element: null,
        images: [],
        currentIndex: 0,
        
        init() {
            this.element = document.getElementById('lightbox');
            if (!this.element) return;

            const galleryImages = document.querySelectorAll('.gallery-item img');
            if (galleryImages.length === 0) return;

            this.images = Array.from(galleryImages).map(img => img.src);
            
            // Click on gallery item opens lightbox
            document.querySelectorAll('.gallery-item').forEach((item, index) => {
                item.addEventListener('click', (e) => {
                    e.preventDefault();
                    this.open(index);
                });
            });
            
            // Close button
            const closeBtn = document.querySelector('.lightbox-close');
            if (closeBtn) closeBtn.addEventListener('click', () => this.close());
            
            // Navigation arrows
            const prevBtn = document.querySelector('.lightbox-prev');
            const nextBtn = document.querySelector('.lightbox-next');
            if (prevBtn) prevBtn.addEventListener('click', (e) => { e.stopPropagation(); this.prev(); });
            if (nextBtn) nextBtn.addEventListener('click', (e) => { e.stopPropagation(); this.next(); });
            
            // Close on background click
            this.element.addEventListener('click', (e) => {
                if (e.target === this.element) this.close();
            });
            
            // Keyboard navigation
            document.addEventListener('keydown', (e) => {
                if (!this.element.classList.contains('active')) return;
                if (e.key === 'Escape') this.close();
                if (e.key === 'ArrowLeft') this.prev();
                if (e.key === 'ArrowRight') this.next();
            });
        },
        
        open(index) {
            this.currentIndex = index;
            this.updateImage();
            this.element.classList.add('active');
            document.body.style.overflow = 'hidden';
        },
        
        close() {
            this.element.classList.remove('active');
            document.body.style.overflow = '';
        },
        
        prev() {
            this.currentIndex = (this.currentIndex - 1 + this.images.length) % this.images.length;
            this.updateImage();
        },
        
        next() {
            this.currentIndex = (this.currentIndex + 1) % this.images.length;
            this.updateImage();
        },
        
        updateImage() {
            const img = this.element.querySelector('.lightbox-image');
            if (img) img.src = this.images[this.currentIndex];
        }
    };

    // 9. Testimonials Carousel
    const carousel = {
        track: null,
        dots: [],
        currentSlide: 0,
        totalSlides: 0,
        autoplayInterval: null,
        
        init() {
            this.track = document.querySelector('.testimonials-track');
            if (!this.track) return;
            
            this.totalSlides = this.track.children.length;
            if (this.totalSlides === 0) return;

            this.dots = document.querySelectorAll('.testimonials-dots .dot');
            
            // Dot click handlers
            this.dots.forEach((dot, i) => {
                dot.addEventListener('click', () => {
                    this.goTo(i);
                    this.startAutoplay(); // Reset autoplay on manual interaction
                });
            });
            
            // Auto-play every 5 seconds
            this.startAutoplay();
            
            // Pause on hover
            const carouselContainer = this.track.closest('.testimonials-carousel');
            if (carouselContainer) {
                carouselContainer.addEventListener('mouseenter', () => this.stopAutoplay());
                carouselContainer.addEventListener('mouseleave', () => this.startAutoplay());
            }

            // Touch swiping support
            let touchStartX = 0;
            let touchEndX = 0;
            this.track.addEventListener('touchstart', e => {
                touchStartX = e.changedTouches[0].screenX;
            }, {passive: true});
            this.track.addEventListener('touchend', e => {
                touchEndX = e.changedTouches[0].screenX;
                if (touchStartX - touchEndX > 50) this.next(); // swipe left
                if (touchEndX - touchStartX > 50) this.prev(); // swipe right
            }, {passive: true});
        },
        
        goTo(index) {
            this.currentSlide = index;
            this.track.style.transform = `translateX(-${index * 100}%)`;
            this.dots.forEach((dot, i) => dot.classList.toggle('active', i === index));
        },
        
        next() {
            this.goTo((this.currentSlide + 1) % this.totalSlides);
        },

        prev() {
            this.goTo((this.currentSlide - 1 + this.totalSlides) % this.totalSlides);
        },
        
        startAutoplay() {
            this.stopAutoplay();
            this.autoplayInterval = setInterval(() => this.next(), 5000);
        },
        
        stopAutoplay() {
            if (this.autoplayInterval) clearInterval(this.autoplayInterval);
        }
    };

    // 10. Scroll-to-Top Button
    const scrollTopBtn = document.querySelector('.scroll-top');
    if (scrollTopBtn) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 500) {
                scrollTopBtn.classList.add('visible');
            } else {
                scrollTopBtn.classList.remove('visible');
            }
        });
        scrollTopBtn.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // 11. Active Nav Link Highlighting
    function initActiveNavHighlight() {
        const sections = document.querySelectorAll('section[id]');
        const navItems = document.querySelectorAll('.nav-links a[href^="#"]');
        
        if (sections.length === 0 || navItems.length === 0) return;

        const navHighlightObserver = new IntersectionObserver((entries) => {
            let visibleSection = null;
            
            // Find the most visible section intersecting
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    visibleSection = entry.target.id;
                }
            });

            if (visibleSection) {
                navItems.forEach(link => {
                    link.classList.remove('active');
                    if (link.getAttribute('href') === `#${visibleSection}`) {
                        link.classList.add('active');
                    }
                });
            }
        }, {
            threshold: 0.2, // Trigger when 20% of section is visible
            rootMargin: '-10% 0px -50% 0px' // Adjust bounds
        });

        sections.forEach(section => {
            navHighlightObserver.observe(section);
        });
        
        // Update on scroll as a fallback (optional, but observer is usually enough)
        window.addEventListener('scroll', () => {
            let current = '';
            sections.forEach(section => {
                const sectionTop = section.offsetTop;
                const sectionHeight = section.clientHeight;
                if (window.scrollY >= (sectionTop - 150)) {
                    current = section.getAttribute('id');
                }
            });

            navItems.forEach(link => {
                link.classList.remove('active');
                if (link.getAttribute('href') === `#${current}`) {
                    link.classList.add('active');
                }
            });
        }, { passive: true });
    }

    // 12. Parallax Effect on Hero
    const heroBg = document.querySelector('.hero-bg');
    if (heroBg) {
        window.addEventListener('scroll', () => {
            const scrolled = window.scrollY;
            if (scrolled < window.innerHeight) {
                heroBg.style.transform = `translateY(${scrolled * 0.4}px)`;
            }
        }, { passive: true });
    }

    // 13. Contact Form Handler
    function initFormHandler() {
        const contactForm = document.querySelector('#contact-form') || document.querySelector('.contact-form form');
        if (contactForm) {
            contactForm.addEventListener('submit', (e) => {
                e.preventDefault();
                
                // Simple validation
                const inputs = contactForm.querySelectorAll('input[required], textarea[required]');
                let valid = true;
                inputs.forEach(input => {
                    if (!input.value.trim()) valid = false;
                });
                
                if (valid) {
                    // Show success message
                    let msgDiv = contactForm.querySelector('.form-message');
                    if (!msgDiv) {
                        msgDiv = document.createElement('div');
                        msgDiv.className = 'form-message success';
                        msgDiv.style.marginTop = '1rem';
                        msgDiv.style.padding = '1rem';
                        msgDiv.style.backgroundColor = 'rgba(76, 175, 80, 0.1)';
                        msgDiv.style.color = '#4caf50';
                        msgDiv.style.borderRadius = '5px';
                        msgDiv.style.textAlign = 'center';
                        contactForm.appendChild(msgDiv);
                    }
                    
                    msgDiv.textContent = 'Message sent successfully! We will get back to you soon.';
                    contactForm.reset();
                    
                    setTimeout(() => {
                        msgDiv.style.display = 'none';
                    }, 5000);
                }
            });
        }
    }

    // 14. Tilt Effect on Adventure Cards
    function initTiltCards() {
        const cards = document.querySelectorAll('.adventure-card');
        
        cards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left; // x position within the element
                const y = e.clientY - rect.top; // y position within the element
                
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;
                
                // Max tilt 5 degrees
                const rotateX = ((y - centerY) / centerY) * -5;
                const rotateY = ((x - centerX) / centerX) * 5;
                
                card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale3d(1.02, 1.02, 1.02)`;
                card.style.transition = 'none';
            });
            
            card.addEventListener('mouseleave', () => {
                card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) scale3d(1, 1, 1)';
                card.style.transition = 'transform 0.5s ease';
            });
        });
    }

    // Initialize Everything
    createParticles();
    lightbox.init();
    carousel.init();
    initTypewriter();
    initCounters();
    initTiltCards();
    initFormHandler();
    initActiveNavHighlight();
});
