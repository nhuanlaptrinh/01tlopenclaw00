/**
 * Script UI — Smooth scroll, mobile menu, scroll reveal, floating CTA
 * Form/email/webhook xử lý bằng Python Django (views.py)
 */

document.addEventListener('DOMContentLoaded', function () {

    // ── 1. Smooth scroll ──────────────────────────────────────────
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ── 2. Scroll Reveal ──────────────────────────────────────────
    var revealObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });

    document.querySelectorAll(
        '.content-section, .example-box, .popular-assistants-wrapper, ' +
        '.what-you-get-wrapper, .instructor-card, .registration-form, ' +
        '.techniques-list li, .automation-features li'
    ).forEach(function (el) {
        el.classList.add('reveal');
        revealObserver.observe(el);
    });

    // ── 3. Mobile Menu ────────────────────────────────────────────
    var menuToggle = document.querySelector('.menu-toggle');
    var navMenu = document.querySelector('.nav-menu');

    if (menuToggle && navMenu) {
        menuToggle.addEventListener('click', function () {
            menuToggle.classList.toggle('active');
            navMenu.classList.toggle('open');
        });

        navMenu.querySelectorAll('a').forEach(function (link) {
            link.addEventListener('click', function () {
                menuToggle.classList.remove('active');
                navMenu.classList.remove('open');
            });
        });

        document.addEventListener('click', function (e) {
            if (!menuToggle.contains(e.target) && !navMenu.contains(e.target)) {
                menuToggle.classList.remove('active');
                navMenu.classList.remove('open');
            }
        });

        window.addEventListener('resize', function () {
            if (window.innerWidth > 768) {
                menuToggle.classList.remove('active');
                navMenu.classList.remove('open');
            }
        });
    }

    // ── 4. Floating CTA ───────────────────────────────────────────
    var registerSection = document.getElementById('register');
    if (registerSection) {
        var floatingBtn = document.createElement('a');
        floatingBtn.href = '#registration-info';
        floatingBtn.className = 'floating-cta';
        floatingBtn.innerHTML = '↑ ĐĂNG KÝ NGAY';
        document.body.appendChild(floatingBtn);

        // Ẩn khi đã ở phần đăng ký
        var floatObserver = new IntersectionObserver(function (entries) {
            floatingBtn.style.opacity = entries[0].isIntersecting ? '0' : '1';
            floatingBtn.style.pointerEvents = entries[0].isIntersecting ? 'none' : 'auto';
        }, { threshold: 0.2 });
        floatObserver.observe(registerSection);
    }

    // ── 5. Phone number format ────────────────────────────────────
    var phoneInput = document.getElementById('phone');
    if (phoneInput) {
        phoneInput.addEventListener('input', function (e) {
            var value = e.target.value.replace(/\D/g, '');
            if (value.length > 11) value = value.slice(0, 11);
            e.target.value = value;
        });
    }
});
