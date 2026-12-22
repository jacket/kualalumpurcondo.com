/* kualalumpurcondo.com: no dependencies */
(function () {
  'use strict';

  /* Small-screen menu toggle */
  var nav = document.getElementById('topnav');
  if (nav) {
    var button = nav.querySelector('.menu-toggle');
    var menu = nav.querySelector('ul');
    if (button && (!menu || !menu.children.length)) {
      button.style.display = 'none';
    } else if (button) {
      button.setAttribute('role', 'button');
      button.setAttribute('tabindex', '0');
      button.setAttribute('aria-expanded', 'false');
      var toggle = function () {
        var open = menu.classList.toggle('toggled-on');
        button.classList.toggle('toggled-on', open);
        button.setAttribute('aria-expanded', String(open));
      };
      button.addEventListener('click', toggle);
      button.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); }
      });
    }
  }

  /* Home page slideshow (replaces jQuery FlexSlider) */
  document.querySelectorAll('.flexslider').forEach(function (root) {
    var track = root.querySelector('.slides');
    var slides = track ? track.children : [];
    var count = slides.length;
    if (count < 2) return;

    var DELAY = 7000;
    var current = 0;
    var timer = null;
    var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    var viewport = document.createElement('div');
    viewport.className = 'flex-viewport';
    root.insertBefore(viewport, track);
    viewport.appendChild(track);

    var dots = document.createElement('ol');
    dots.className = 'flex-control-nav flex-control-paging';
    for (var i = 0; i < count; i++) {
      var li = document.createElement('li');
      var a = document.createElement('button');
      a.type = 'button';
      a.setAttribute('aria-label', 'Show slide ' + (i + 1));
      a.dataset.index = i;
      li.appendChild(a);
      dots.appendChild(li);
    }
    root.appendChild(dots);

    function arrow(cls, label, step) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = cls;
      b.setAttribute('aria-label', label);
      b.addEventListener('click', function () { go(current + step); restart(); });
      root.appendChild(b);
    }
    arrow('flex-prev', 'Previous slide', -1);
    arrow('flex-next', 'Next slide', 1);

    function go(n) {
      current = (n + count) % count;
      track.style.transform = 'translateX(' + (-100 * current) + '%)';
      dots.querySelectorAll('button').forEach(function (d, k) {
        d.classList.toggle('flex-active', k === current);
        d.setAttribute('aria-current', k === current ? 'true' : 'false');
      });
    }
    function stop() { clearInterval(timer); timer = null; }
    function start() { if (!reduceMotion && !timer) timer = setInterval(function () { go(current + 1); }, DELAY); }
    function restart() { stop(); start(); }

    dots.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (b) { go(Number(b.dataset.index)); restart(); }
    });
    root.addEventListener('mouseenter', stop);
    root.addEventListener('mouseleave', start);
    root.addEventListener('focusin', stop);
    root.addEventListener('focusout', start);

    /* Swipe */
    var x0 = null;
    viewport.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; stop(); }, { passive: true });
    viewport.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 40) go(current + (dx < 0 ? 1 : -1));
      x0 = null; start();
    });

    root.classList.add('is-ready');
    go(0);
    start();
  });
})();
