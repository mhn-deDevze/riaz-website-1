/* تفصيل ستائر كنب مجالس — site script */
(function () {
  'use strict';
  var WA = '966592578202';

  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
        btn.focus();
      }
    });
  }

  // Gallery lightbox
  var box = document.querySelector('.lightbox');
  if (box) {
    var img = box.querySelector('img');
    var cap = box.querySelector('p');
    var closeBtn = box.querySelector('button');
    var last = null;
    document.querySelectorAll('.gallery button').forEach(function (b) {
      b.addEventListener('click', function () {
        var src = b.querySelector('img');
        last = b;
        img.src = src.currentSrc || src.src;
        img.alt = src.alt;
        cap.textContent = src.alt;
        box.classList.add('open');
        closeBtn.focus();
      });
    });
    var close = function () {
      box.classList.remove('open');
      img.removeAttribute('src');
      if (last) last.focus();
    };
    closeBtn.addEventListener('click', close);
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && box.classList.contains('open')) close();
    });
  }

  // Quote form -> WhatsApp message (nothing is stored on the website)
  document.querySelectorAll('form[data-wa]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var v = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ''; };
      var lines = [
        'السلام عليكم، أرغب في طلب عرض سعر / موعد قياس.',
        'الاسم: ' + v('name'),
        'الجوال: ' + v('phone'),
        'الخدمة: ' + v('service'),
        'الحي: ' + v('area')
      ];
      if (v('details')) lines.push('التفاصيل: ' + v('details'));
      window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  });

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
