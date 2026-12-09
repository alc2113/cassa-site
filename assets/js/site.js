// Cassa Strategy site script: mobile menu and Cal.com booking popups.
(function () {
  // Mobile menu
  var burger = document.querySelector('.burger');
  var menu = document.getElementById('mobile-menu');
  if (burger && menu) {
    var setOpen = function (open) {
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      menu.hidden = !open;
      document.body.classList.toggle('menu-open', open);
    };
    burger.addEventListener('click', function () {
      setOpen(burger.getAttribute('aria-expanded') !== 'true');
    });
    menu.addEventListener('click', function (e) {
      if (e.target.closest('a')) setOpen(false);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') setOpen(false);
    });
  }

  // Cal.com popup on any element with data-cal-link.
  // Without the script the link still goes to the booking page.
  if (document.querySelector('[data-cal-link]')) {
    (function (C, A, L) {
      var p = function (a, ar) { a.q.push(ar); };
      var d = C.document;
      C.Cal = C.Cal || function () {
        var cal = C.Cal; var ar = arguments;
        if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement('script')).src = A; cal.loaded = true; }
        if (ar[0] === L) {
          var api = function () { p(api, arguments); };
          var namespace = ar[1];
          api.q = api.q || [];
          if (typeof namespace === 'string') { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ['initNamespace', namespace]); }
          else p(cal, ar);
          return;
        }
        p(cal, ar);
      };
    })(window, 'https://app.cal.com/embed/embed.js', 'init');
    if (!(window.Cal.ns && window.Cal.ns['intro-call'])) {
      window.Cal('init', 'intro-call', { origin: 'https://app.cal.com' });
    }
    window.Cal.ns['intro-call']('ui', { hideEventTypeDetails: false, layout: 'month_view' });

    // Once the Cal script has loaded, the popup replaces the link's normal navigation.
    var calReady = false;
    var calScript = document.querySelector('script[src*="cal.com/embed"]');
    if (calScript) calScript.addEventListener('load', function () { calReady = true; });
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[data-cal-link]');
      if (a && calReady) e.preventDefault();
    });
  }
})();
