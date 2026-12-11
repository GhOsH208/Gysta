/* Gysta Global Solutions — site scripts (no libraries) */
(function () {
  'use strict';

  var root = document.documentElement;
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canObserve = 'IntersectionObserver' in window;
  var motion = !reduceMotion && canObserve;
  if (motion) root.classList.add('motion');          /* normally already set in <head> */
  var finePointer = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  function each(sel, fn, scope) { Array.prototype.forEach.call((scope || document).querySelectorAll(sel), fn); }

  /* =====================================================
     Navigation
     ===================================================== */
  var header = document.querySelector('.site-header');
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open && header) header.classList.remove('is-hidden');
    });
  }
  each('.nav-drop > button', function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var drop = btn.parentElement;
      var open = drop.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function (e) {
    each('.nav-drop.open', function (d) {
      if (!d.contains(e.target) && window.innerWidth > 1080) {
        d.classList.remove('open');
        d.querySelector('button').setAttribute('aria-expanded', 'false');
      }
    });
  });

  /* =====================================================
     Blur-up images: show the tiny preview until the photo loads
     ===================================================== */
  each('.lqip img', function (img) {
    var wrap = img.closest('.lqip');
    var done = function () { wrap.classList.add('is-loaded'); };
    if (img.complete && img.naturalWidth) done();
    else img.addEventListener('load', done, { once: true });
  });
  root.classList.add('lqip-on');

  /* =====================================================
     Home hero: headline rises in word by word
     ===================================================== */
  var heroTitle = document.querySelector('.hero h1');
  if (heroTitle && motion) {
    var wordIndex = 0;
    (function split(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            var outer = document.createElement('span');
            var inner = document.createElement('span');
            outer.className = 'w';
            inner.className = 'wi';
            inner.textContent = part;
            inner.style.setProperty('--i', wordIndex++);
            outer.appendChild(inner);
            frag.appendChild(outer);
          });
          node.replaceChild(frag, child);
        } else if (child.nodeType === 1) {
          split(child);
        }
      });
    })(heroTitle);
    heroTitle.classList.add('split-ready');
  }

  /* =====================================================
     Counting numbers (500+, 1,000+, 99%, 48 hrs …)
     ===================================================== */
  var counters = document.querySelectorAll('[data-count]');
  if (counters.length && motion) {
    var countIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        countIO.unobserve(entry.target);
        runCount(entry.target);
      });
    }, { threshold: 0.6 });
    Array.prototype.forEach.call(counters, function (el) {
      var m = el.textContent.trim().match(/^(\D*)([\d,]+)(.*)$/);
      if (!m) return;
      el.dataset.final = el.textContent;
      el.dataset.prefix = m[1];
      el.dataset.target = m[2].replace(/,/g, '');
      el.dataset.suffix = m[3];
      el.style.minWidth = el.getBoundingClientRect().width + 'px';   /* no layout jump */
      el.style.display = el.style.display || 'inline-block';
      el.textContent = m[1] + '0' + m[3];
      countIO.observe(el);
    });
  }
  function runCount(el) {
    var target = parseInt(el.dataset.target, 10);
    var start = null, duration = 1500;
    function frame(ts) {
      if (start === null) start = ts;
      var p = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      var val = Math.round(target * eased);
      el.textContent = el.dataset.prefix + val.toLocaleString('en-IN') + el.dataset.suffix;
      if (p < 1) requestAnimationFrame(frame);
      else el.textContent = el.dataset.final;
    }
    requestAnimationFrame(frame);
  }

  /* =====================================================
     Spotlight: gold glow follows the mouse on cards
     ===================================================== */
  if (finePointer) {
    var spotTarget = null, spotX = 0, spotY = 0, spotQueued = false;
    document.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      spotTarget = e.target.closest ? e.target.closest('.card, .dcard, .feature-item') : null;
      if (!spotTarget) return;
      spotX = e.clientX; spotY = e.clientY;
      if (spotQueued) return;
      spotQueued = true;
      requestAnimationFrame(function () {
        spotQueued = false;
        if (!spotTarget) return;
        var r = spotTarget.getBoundingClientRect();
        spotTarget.style.setProperty('--mx', (spotX - r.left) + 'px');
        spotTarget.style.setProperty('--my', (spotY - r.top) + 'px');
      });
    }, { passive: true });
  }

  /* =====================================================
     "How we work": draw the line once it is in view
     ===================================================== */
  each('.process', function (p) {
    if (!motion) { p.classList.add('is-drawn'); return; }
    var pio = new IntersectionObserver(function (entries) {
      if (entries[0].isIntersecting) { p.classList.add('is-drawn'); pio.disconnect(); }
    }, { threshold: 0.35 });
    pio.observe(p);
  });

  /* =====================================================
     Testimonials: tabs, cross-fade and gentle autoplay
     ===================================================== */
  each('[data-quote-tabs]', function (bar) {
    var tabs = Array.prototype.slice.call(bar.querySelectorAll('.quote-tab'));
    var section = bar.closest('section') || bar.parentElement;
    function selectQuote(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.classList.toggle('active', on);
        t.setAttribute('aria-pressed', on ? 'true' : 'false');
        var panel = document.getElementById(t.getAttribute('data-target'));
        if (panel) {
          panel.classList.toggle('is-active', on);
          panel.setAttribute('aria-hidden', on ? 'false' : 'true');
        }
      });
    }
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function (e) {
        if (e.isTrusted) bar.classList.remove('autoplay');   /* the visitor took over: stop rotating */
        selectQuote(tab);
      });
    });
    if (!motion) return;
    bar.classList.add('autoplay', 'paused');
    var hovering = false, focused = false, visible = false;
    function sync() { bar.classList.toggle('paused', hovering || focused || !visible || document.hidden); }
    tabs.forEach(function (tab, i) {
      tab.addEventListener('animationend', function (e) {
        if (e.animationName !== 'q-progress' || !bar.classList.contains('autoplay')) return;
        selectQuote(tabs[(i + 1) % tabs.length]);
      });
    });
    section.addEventListener('mouseenter', function () { hovering = true; sync(); });
    section.addEventListener('mouseleave', function () { hovering = false; sync(); });
    section.addEventListener('focusin', function () { focused = true; sync(); });
    section.addEventListener('focusout', function (e) { if (!section.contains(e.relatedTarget)) { focused = false; sync(); } });
    document.addEventListener('visibilitychange', sync);
    new IntersectionObserver(function (entries) { visible = entries[0].isIntersecting; sync(); }, { threshold: 0.4 }).observe(section);
  });

  /* =====================================================
     FAQ: filter, search, smooth open / close
     ===================================================== */
  var faqRoot = document.getElementById('faq-list');
  if (faqRoot) {
    var search = document.getElementById('faq-search');
    var empty = document.getElementById('faq-empty');
    var currentCat = 'all';
    var groups = faqRoot.querySelectorAll('.faq-group');
    var applyFaq = function () {
      var q = (search.value || '').trim().toLowerCase();
      var shown = 0;
      Array.prototype.forEach.call(groups, function (g) {
        var catOk = currentCat === 'all' || g.getAttribute('data-cat') === currentCat;
        var groupShown = 0;
        each('.faq-item', function (item) {
          var match = catOk && (!q || item.textContent.toLowerCase().indexOf(q) !== -1);
          item.hidden = !match;
          if (match) { groupShown++; if (q) item.open = true; }
        }, g);
        g.hidden = groupShown === 0;
        shown += groupShown;
      });
      empty.hidden = shown !== 0;
    };
    each('#faq-filters .filter-btn', function (btn) {
      btn.addEventListener('click', function () {
        currentCat = btn.getAttribute('data-filter');
        each('#faq-filters .filter-btn', function (b) {
          b.classList.toggle('active', b === btn);
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        applyFaq();
        if (window.innerWidth > 900 && faqRoot.getBoundingClientRect().top < 0) {
          faqRoot.scrollIntoView({ block: 'start', behavior: motion ? 'smooth' : 'auto' });
        }
      });
    });
    search.addEventListener('input', applyFaq);
  }
  if (motion && Element.prototype.animate) {
    each('.faq-item', function (d) {
      var summary = d.querySelector('summary');
      var body = d.querySelector('.answer');
      if (!summary || !body) return;
      summary.addEventListener('click', function (e) {
        e.preventDefault();
        if (d.dataset.busy) return;
        d.dataset.busy = '1';
        if (!d.open) {
          d.open = true;
          var h = body.offsetHeight;
          body.animate([{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }],
            { duration: 320, easing: 'cubic-bezier(.3,.7,.3,1)' }).onfinish = function () { delete d.dataset.busy; };
        } else {
          var h2 = body.offsetHeight;
          body.animate([{ height: h2 + 'px', opacity: 1 }, { height: '0px', opacity: 0 }],
            { duration: 240, easing: 'ease' }).onfinish = function () { d.open = false; delete d.dataset.busy; };
        }
      });
    });
  }

  /* =====================================================
     Sliding gold pill for INR/USD and India/Global switches
     ===================================================== */
  var thumbs = [];
  each('.seg', function (seg) {
    var thumb = document.createElement('span');
    thumb.className = 'seg-thumb';
    thumb.setAttribute('aria-hidden', 'true');
    seg.insertBefore(thumb, seg.firstChild);
    seg.classList.add('has-thumb');
    var place = function () {
      var active = seg.querySelector('.seg-btn.active');
      if (!active) return;
      thumb.style.width = active.offsetWidth + 'px';
      thumb.style.transform = 'translateX(' + active.offsetLeft + 'px)';
    };
    place();
    requestAnimationFrame(function () { thumb.classList.add('ready'); });
    thumbs.push(place);
    new MutationObserver(place).observe(seg, { attributes: true, subtree: true, attributeFilter: ['class'] });
  });
  window.addEventListener('resize', function () { thumbs.forEach(function (f) { f(); }); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { thumbs.forEach(function (f) { f(); }); });

  /* ---- Pricing: India / US / Europe region switch ----
     The region is stored on <html data-region> (set early by the inline head script, so
     the right prices show without a flash); CSS shows the matching .rp[data-r] prices. */
  var REGIONS = ['in', 'us', 'eu'];
  function currentRegion() {
    var r = document.documentElement.getAttribute('data-region');
    return REGIONS.indexOf(r) === -1 ? 'in' : r;
  }
  function syncRegionButtons() {
    var r = currentRegion();
    each('[data-region-btn]', function (b) {
      var on = b.getAttribute('data-region-btn') === r;
      b.classList.toggle('active', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }
  function setRegion(r, animate) {
    if (REGIONS.indexOf(r) === -1) return;
    document.documentElement.setAttribute('data-region', r);
    try { localStorage.setItem('gysta-region', r); } catch (e) { /* storage unavailable */ }
    syncRegionButtons();
    if (animate && motion) {
      each('.rp[data-r="' + r + '"]', function (el) {
        if (!el.offsetParent) return;
        el.classList.remove('swap-in'); void el.offsetWidth; el.classList.add('swap-in');
      });
    }
  }
  each('[data-region-btn]', function (b) {
    b.addEventListener('click', function () { setRegion(b.getAttribute('data-region-btn'), true); });
  });
  syncRegionButtons();

  /* ---- UPI payments: fill in the item + amount (payments page and the on-page payment window) ---- */
  function cleanFor(t) { return String(t || '').replace(/\s+/g, ' ').trim().slice(0, 160); }
  function cleanAmount(a) {
    var n = String(a || '').replace(/[^\d.]/g, '');
    return /^\d{1,7}(\.\d{1,2})?$/.test(n) && Number(n) > 0 ? Number(n) : 0;
  }
  function inr(n) { return '\u20B9' + n.toLocaleString('en-IN', { maximumFractionDigits: 2 }); }
  var CURRENCY = { 'in': 'INR', us: 'USD', eu: 'EUR' };
  function money(n, cur) {
    if (cur === 'USD') return '$' + n.toLocaleString('en-US', { maximumFractionDigits: 2 });
    if (cur === 'EUR') return '\u20AC' + n.toLocaleString('en-US', { maximumFractionDigits: 2 });
    if (cur === 'GBP') return '\u00A3' + n.toLocaleString('en-GB', { maximumFractionDigits: 2 });
    return inr(n);
  }
  function fillPay(scope, payFor, amount, currency) {
    currency = ['USD', 'EUR', 'GBP'].indexOf(currency) > -1 ? currency : 'INR';
    var isINR = currency === 'INR';
    var summary = scope.querySelector('[data-pay-summary]');
    if (summary) {
      summary.hidden = !(payFor || amount);
      var ft = summary.querySelector('[data-pay-for-text]');
      var at = summary.querySelector('[data-pay-amount-text]');
      if (ft) ft.textContent = payFor || 'Gysta Global Solutions';
      if (at) at.textContent = amount ? money(amount, currency) : '';
    }
    var intl = scope.querySelector('[data-intl-note]');
    if (intl) intl.hidden = isINR;
    var limit = scope.querySelector('[data-limit-note]');
    if (limit) limit.hidden = !(isINR && amount > 100000);
    var app = scope.querySelector('[data-upi-app]');
    if (app) {
      var base = app.getAttribute('data-base');
      var upiAmount = isINR && amount && amount <= 100000;
      app.href = upiAmount ? base + '&am=' + amount.toFixed(2) + '&cu=INR&tn=' + encodeURIComponent(('Gysta ' + payFor).slice(0, 50)) : base;
      app.textContent = upiAmount ? 'Pay ' + inr(amount) + ' with a UPI app' : 'Pay with a UPI app';
    }
    var form = scope.querySelector('form.pay-form');
    if (form) {
      if (form.elements.currency) form.elements.currency.value = currency;
      if (form.elements['for'] && (payFor || !form.elements['for'].value)) form.elements['for'].value = payFor || '';
      if (form.elements.amount && (amount || !form.elements.amount.value)) form.elements.amount.value = amount ? String(amount) : '';
    }
  }

  // Make a Payment page: item and amount come from the link (payments.html?for=...&amount=...)
  if (document.querySelector('.pay-card [data-pay-summary]')) {
    var params = new URLSearchParams(location.search);
    var pFor = cleanFor(params.get('for'));
    var pAmount = cleanAmount(params.get('amount'));
    var pCur = (params.get('currency') || 'INR').toUpperCase();
    fillPay(document, pFor, pAmount, pCur);
    if (pFor || pAmount) {
      var msg = 'Hello Gysta, I have made a payment' + (pAmount ? ' of ' + money(pAmount, pCur) : '') +
        (pFor ? ' for ' + pFor : '') + '. Transaction ID (UTR): ';
      var waLink = document.getElementById('pay-wa');
      var mailLink = document.getElementById('pay-mail');
      if (waLink) waLink.href = waLink.href.split('?')[0] + '?text=' + encodeURIComponent(msg);
      if (mailLink) mailLink.href = 'mailto:info@gystaglobalsolutions.com?subject=' +
        encodeURIComponent('Payment confirmation' + (pFor ? ': ' + pFor : '')) + '&body=' + encodeURIComponent(msg);
    }
  }

  // On-page payment window, opened by "Pay ₹X via UPI" and "Upload payment screenshot"
  var payDialog = document.getElementById('pay-dialog');
  if (payDialog && typeof payDialog.showModal === 'function') {
    var openPay = function (payFor, amount, currency) {
      fillPay(payDialog, payFor, amount, currency || CURRENCY[currentRegion()]);
      var st = payDialog.querySelector('.form-status');
      if (st) { st.textContent = ''; st.className = 'form-status'; }
      payDialog.showModal();
      payDialog.scrollTop = 0;
    };
    each('[data-pay]', function (btn) {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        var r = currentRegion();
        openPay(cleanFor(btn.getAttribute('data-pay-for')), cleanAmount(btn.getAttribute('data-pay-amount-' + r)),
          btn.getAttribute('data-pay-cur-' + r) || CURRENCY[r]);
      });
    });
    each('[data-open-pay]', function (btn) {
      btn.addEventListener('click', function () { openPay('', 0); });
    });
    each('[data-close-dialog]', function (btn) {
      btn.addEventListener('click', function () { payDialog.close(); });
    });
    payDialog.addEventListener('click', function (e) {
      if (e.target === payDialog) payDialog.close(); // click on the dimmed backdrop
    });
  } else if (payDialog) {
    // Very old browsers without <dialog>: the strip button goes to the payments page instead
    each('[data-open-pay]', function (btn) {
      btn.addEventListener('click', function () { location.href = 'payments.html#confirm'; });
    });
  }

  /* ---- Screenshot upload: check the file and show a preview ---- */
  var MAX_FILE = 5 * 1024 * 1024;
  var FILE_OK = /^(image\/(png|jpeg|webp|heic|heif)|application\/pdf)$/;
  each('[data-file-drop]', function (drop) {
    var input = drop.querySelector('input[type="file"]');
    var zone = drop.querySelector('.fd-zone');
    var preview = drop.querySelector('.fd-preview');
    var thumb = drop.querySelector('.fd-thumb');
    var fileIc = drop.querySelector('.fd-file');
    var nameEl = drop.querySelector('.fd-name');
    var form = drop.closest('form');
    var status = form && form.querySelector('.form-status');
    var url = null;
    function clear() {
      if (url) { URL.revokeObjectURL(url); url = null; }
      input.value = '';
      preview.hidden = true; zone.hidden = false;
      drop.classList.remove('has-file');
    }
    function show(file) {
      if (url) URL.revokeObjectURL(url);
      var isImg = /^image\/(png|jpeg|webp)$/.test(file.type);
      url = isImg ? URL.createObjectURL(file) : null;
      thumb.hidden = !isImg; if (isImg) thumb.src = url;
      fileIc.hidden = isImg;
      var kb = file.size / 1024;
      nameEl.textContent = file.name + ' (' + (kb > 1024 ? (kb / 1024).toFixed(1) + ' MB' : Math.max(1, Math.round(kb)) + ' KB') + ')';
      preview.hidden = false; zone.hidden = true;
      drop.classList.add('has-file');
    }
    input.addEventListener('change', function () {
      var file = input.files && input.files[0];
      if (!file) { clear(); return; }
      var typeOk = FILE_OK.test(file.type) || /\.(heic|heif)$/i.test(file.name);
      if (!typeOk || file.size > MAX_FILE) {
        clear();
        if (status) {
          status.textContent = !typeOk ? 'Please attach a PNG, JPG, HEIC or PDF file.' : 'The screenshot is too large. Please attach a file under 5 MB.';
          status.className = 'form-status err';
        }
        return;
      }
      if (status && status.classList.contains('err')) { status.textContent = ''; status.className = 'form-status'; }
      show(file);
    });
    drop.querySelector('.fd-remove').addEventListener('click', function () { clear(); input.focus(); });
    ['dragenter', 'dragover'].forEach(function (ev) {
      drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add('drag'); });
    });
    ['dragleave', 'drop'].forEach(function (ev) {
      drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove('drag'); });
    });
    drop.addEventListener('drop', function (e) {
      if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files.length) {
        try { input.files = e.dataTransfer.files; } catch (err) { /* older browsers */ }
        input.dispatchEvent(new Event('change'));
      }
    });
    if (form) form.addEventListener('gysta:sent', clear);
  });

  each('.copy-btn[data-copy]', function (btn) {
    var label = btn.querySelector('span');
    btn.addEventListener('click', function () {
      var text = btn.getAttribute('data-copy');
      var done = function () {
        if (label) label.textContent = 'Copied';
        btn.classList.add('copied');
        setTimeout(function () { if (label) label.textContent = 'Copy'; btn.classList.remove('copied'); }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, function () {});
      } else {
        var ta = document.createElement('textarea');
        ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        try { document.execCommand('copy'); done(); } catch (e) { /* ignore */ }
        document.body.removeChild(ta);
      }
    });
  });

  /* ---- Pricing: INR / USD switch (legacy) ---- */
  each('[data-currency-switch]', function (sw) {
    var btns = sw.querySelectorAll('[data-currency]');
    function setCur(c, animate) {
      Array.prototype.forEach.call(btns, function (b) {
        var on = b.getAttribute('data-currency') === c;
        b.classList.toggle('active', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      each('[data-cur]', function (el) {
        var show = el.getAttribute('data-cur') === c;
        el.hidden = !show;
        if (show && animate && motion) {
          el.classList.remove('swap-in'); void el.offsetWidth; el.classList.add('swap-in');
        }
      });
      try { localStorage.setItem('gysta-currency', c); } catch (e) { /* storage unavailable */ }
    }
    Array.prototype.forEach.call(btns, function (b) {
      b.addEventListener('click', function () { setCur(b.getAttribute('data-currency'), true); });
    });
    var saved = null;
    try { saved = localStorage.getItem('gysta-currency'); } catch (e) { /* ignore */ }
    if (saved === 'usd' || saved === 'inr') setCur(saved, false);
  });

  /* ---- Tabs (marketing packages) ---- */
  each('[data-tabs]', function (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.classList.toggle('active', on);
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        e.preventDefault();
        var next = tabs[(i + (e.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length];
        select(next); next.focus();
      });
    });
  });

  /* =====================================================
     Scroll effects: smart header, reading progress, photo depth
     ===================================================== */
  var progress = document.querySelector('.read-progress');
  var layers = Array.prototype.slice.call(document.querySelectorAll('[data-parallax]'));
  var wideScreen = window.matchMedia && window.matchMedia('(min-width: 761px)');
  var lastY = window.scrollY || 0, ticking = false;
  function onScroll() {
    ticking = false;
    var y = window.scrollY || 0;
    if (header) {
      header.classList.toggle('is-scrolled', y > 24);
      if (motion) {
        var busy = (nav && nav.classList.contains('open')) || header.matches(':hover') ||
                   header.contains(document.activeElement) && document.activeElement !== document.body ||
                   document.querySelector('.nav-drop.open');
        if (y > 360 && y > lastY + 6 && !busy) header.classList.add('is-hidden');
        else if (y < lastY - 6 || y <= 360) header.classList.remove('is-hidden');
      }
    }
    if (progress) {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      progress.style.transform = 'scaleX(' + (max > 0 ? Math.min(y / max, 1) : 0) + ')';
    }
    if (motion && layers.length && wideScreen && wideScreen.matches && y < 1400) {
      layers.forEach(function (el) {
        el.style.translate = '0 ' + (y * parseFloat(el.getAttribute('data-parallax'))).toFixed(1) + 'px';
      });
    }
    lastY = y;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();

  /* =====================================================
     Gentle fade-in as sections scroll into view
     ===================================================== */
  if (motion) {
    var revealSel = '.section-head, .card, .dcard, .feature-item, .timeline li, .overview-panel, .faq-group, ' +
      '.cta-panel, .hl-grid li, .gold-stats > div, .quote-stage, .pull-quote, .img-frame, .form-card, .contact-item, .table-wrap, .notice, .highlights';
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        el.classList.add('is-visible');
        io.unobserve(el);
        var delay = parseInt(el.style.transitionDelay, 10) || 0;
        setTimeout(function () { el.classList.remove('reveal', 'is-visible'); el.style.transitionDelay = ''; }, 700 + delay);
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
    each(revealSel, function (el) {
      if (el.closest('.reveal') || el.closest('.hero') || el.closest('.page-hero') || el.closest('[data-no-reveal]')) return;
      var idx = Array.prototype.indexOf.call(el.parentNode.children, el) % 4;
      el.style.transitionDelay = (idx * 70) + 'ms';
      el.classList.add('reveal');
      io.observe(el);
    });
  }

  /* =====================================================
     Contact pre-selection, forms, help widget
     ===================================================== */
  var params = new URLSearchParams(window.location.search);
  var svc = params.get('service');
  var svcSelect = document.getElementById('service-select');
  if (svc && svcSelect && svcSelect.querySelector('option[value="' + svc + '"]')) svcSelect.value = svc;

  var FALLBACK_EMAIL = 'info@gystaglobalsolutions.com';
  each('form[data-ajax]', function (form) {
    var status = form.querySelector('.form-status');
    var showError = function (text) {
      status.textContent = text;
      status.className = 'form-status err';
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      var label = btn.textContent;
      status.className = 'form-status';
      status.textContent = '';
      if (location.protocol === 'file:') {
        showError('Sending works when the site runs through the Gysta server (start-demo.bat, or npm start in the backend folder). You can also email us at ' + FALLBACK_EMAIL + '.');
        return;
      }
      btn.disabled = true;
      btn.textContent = 'Sending…';
      var hasFile = form.querySelector('input[type="file"]');
      fetch(form.getAttribute('action'), {
        method: 'POST',
        body: hasFile ? new FormData(form) : new URLSearchParams(new FormData(form)),
        headers: { 'Accept': 'application/json' }
      })
        .then(function (r) {
          return r.json().catch(function () { return {}; }).then(function (data) {
            if (!r.ok || !data.ok) {
              var err = new Error(data.error || 'Submission failed');
              err.fromServer = Boolean(data.error);
              err.field = data.errors ? Object.keys(data.errors)[0] : null;
              throw err;
            }
          });
        })
        .then(function () {
          var msg = document.createElement('span');
          msg.textContent = form.getAttribute('data-success') || 'Thank you — we will get back to you within 24 hours.';
          status.innerHTML = '<svg class="tick" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="m7.5 12.5 3 3 6-6.5"/></svg>';
          status.appendChild(msg);
          status.className = 'form-status ok';
          form.reset();
          form.dispatchEvent(new CustomEvent('gysta:sent'));
        })
        .catch(function (err) {
          showError(err.fromServer ? err.message : 'Something went wrong. Please try again or email us at ' + FALLBACK_EMAIL + '.');
          var bad = err.field && form.elements[err.field];
          if (bad && bad.focus) bad.focus();
        })
        .finally(function () {
          btn.disabled = false;
          btn.textContent = label;
        });
    });
  });

  var helpBtn = document.querySelector('.help-toggle');
  var helpPanel = document.getElementById('help-panel');
  if (helpBtn && helpPanel) {
    var setHelp = function (open) {
      helpPanel.hidden = !open;
      helpBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    };
    helpBtn.addEventListener('click', function () { setHelp(helpPanel.hidden); });
    var close = helpPanel.querySelector('.help-close');
    if (close) close.addEventListener('click', function () { setHelp(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setHelp(false); });
  }

  var yr = document.getElementById('year');
  if (yr) yr.textContent = new Date().getFullYear();
})();


/* =========================================================
   v7 motion (reference videos): pinned sections that get covered,
   text that fills in with scroll, depth, timeline fill, closing cards,
   division stepper, conveyor, popping tags. Only with html.motion.
   ========================================================= */
(function () {
  'use strict';
  var root = document.documentElement;
  if (!root.classList.contains('motion') || !('IntersectionObserver' in window)) return;
  function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
  function esc(t) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function once(el, cls, threshold, after) {
    var io = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return;
      io.disconnect(); el.classList.add(cls); if (after) after(el);
    }, { threshold: threshold || 0.25 });
    io.observe(el);
  }

  /* Tags and highlight lists pop in one after another */
  each('.pill-list, .highlights', function (el) {
    el.classList.add('pop');
    Array.prototype.forEach.call(el.children, function (c, i) { c.style.setProperty('--i', i); });
    once(el, 'in', 0.3);
  });

  /* Ticks draw in one by one; hub lines draw out; footer wordmark rises */
  each('.check-list, .hl-grid', function (el) {
    el.classList.add('tick-seq');
    Array.prototype.forEach.call(el.children, function (c, i) { c.style.setProperty('--i', i); });
    once(el, 'in', 0.3);
  });
  each('[data-hub]', function (el) { once(el, 'in', 0.35); });
  each('.foot-word', function (el) { once(el, 'in', 0.2); });

  /* Tilted fact cards and value cards */
  each('.show-cards', function (el) { once(el, 'in', 0.25); });
  each('.values-tilt', function (el) {
    once(el, 'in', 0.2, function () {
      setTimeout(function () { each('.values-tilt .tilt-in', function (c) { c.classList.remove('tilt-in'); }); }, 1700);
    });
  });

  /* Conveyor runs only while on screen */
  each('[data-conveyor]', function (el) {
    new IntersectionObserver(function (es) { el.classList.toggle('run', es[0].isIntersecting); }).observe(el);
  });

  /* ---- Scroll-linked effects ---- */
  var stacks = [], scrubs = [], steppers = [];
  each('[data-stack]', function (s) {
    var pin = s.querySelector('.stack-pin'), over = s.querySelector('.stack-over');
    if (pin && over) stacks.push({ pin: pin, over: over, last: -1 });
  });
  each('[data-scrub]', function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(function (w) { return '<span class="w">' + esc(w) + '</span>'; }).join(' ');
    scrubs.push({ el: el, parts: el.querySelectorAll('.w'), last: -1, start: 0.9, end: 0.36 });
  });
  each('[data-scrub-lines]', function (el) { scrubs.push({ el: el, parts: el.children, last: -1, start: 0.92, end: 0.5 }); });
  var depths = Array.prototype.slice.call(document.querySelectorAll('[data-depth]'));
  var tl = document.querySelector('[data-timeline]');
  var tlItems = tl ? Array.prototype.slice.call(tl.querySelectorAll('li')) : [];
  var finale = document.querySelector('[data-finale]');
  each('[data-stepper]', function (st) {
    steppers.push({ el: st, sticky: st.querySelector('.st-sticky'), panels: st.querySelectorAll('.st-panel'),
      bar: st.querySelector('.st-bar'), num: st.querySelector('[data-st-num]'), cur: 0 });
  });
  if (!stacks.length && !scrubs.length && !depths.length && !tl && !finale && !steppers.length) return;

  var ticking = false;
  function frame() {
    ticking = false;
    var vh = window.innerHeight || 800;

    stacks.forEach(function (s) {
      var p = Math.round(clamp((vh - s.over.getBoundingClientRect().top) / vh) * 100) / 100;
      if (p !== s.last) { s.last = p; s.pin.style.setProperty('--p', p); }
    });

    scrubs.forEach(function (s) {
      var top = s.el.getBoundingClientRect().top;
      var p = Math.round(clamp((vh * s.start - top) / (vh * (s.start - s.end))) * 200) / 200;
      if (p === s.last) return;
      s.last = p;
      var n = s.parts.length, lit = p * (n + 1.2);
      for (var i = 0; i < n; i++) s.parts[i].style.opacity = (0.16 + clamp(lit - i) * 0.84).toFixed(3);
    });

    depths.forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect();
      if (box.bottom < -300 || box.top > vh + 300) return;
      var c = box.top + box.height / 2 - vh / 2;
      el.style.translate = '0 ' + (-c * parseFloat(el.getAttribute('data-depth'))).toFixed(1) + 'px';
    });

    if (tl) {
      var r = tl.getBoundingClientRect();
      var tp = clamp((vh * 0.62 - r.top) / r.height);
      tl.style.setProperty('--tl', tp.toFixed(3));
      var reach = tp * r.height;
      tlItems.forEach(function (li) { li.classList.toggle('lit', li.offsetTop + 10 <= reach + 1); });
    }

    if (finale) {
      var fr = finale.getBoundingClientRect();
      finale.style.setProperty('--f', clamp((vh - fr.top) / (vh * 0.8)).toFixed(3));
    }

    steppers.forEach(function (s) {
      if (!s.sticky || getComputedStyle(s.sticky).position !== 'sticky') return;
      var sr = s.el.getBoundingClientRect(), span = sr.height - vh;
      var sp = span > 0 ? clamp(-sr.top / span) : 0;
      var n = s.panels.length, idx = Math.min(n - 1, Math.floor(sp * n));
      if (s.bar) s.bar.style.setProperty('--sp', sp.toFixed(3));
      if (idx !== s.cur) {
        s.cur = idx;
        Array.prototype.forEach.call(s.panels, function (pnl, i) { pnl.classList.toggle('active', i === idx); });
        if (s.num) s.num.textContent = (idx < 9 ? '0' : '') + (idx + 1);
      }
    });
  }
  function request() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll', request, { passive: true });
  window.addEventListener('resize', request);
  frame();
})();

/* =========================================================
   v8 motion (second set of reference videos): card scan line,
   scroll badges, quote words, drifting words, scroll-reactive marquee,
   glow stepper, photo band, flow diagram, photo pills.
   ========================================================= */
(function () {
  'use strict';
  var root = document.documentElement;
  function each(sel, fn) { Array.prototype.forEach.call(document.querySelectorAll(sel), fn); }
  function clamp(v) { return v < 0 ? 0 : v > 1 ? 1 : v; }

  /* "Scroll to explore" badges in page headers: jump to the next section */
  each('[data-scroll-next]', function (btn) {
    btn.addEventListener('click', function () {
      var hero = btn.closest('section'), next = hero && hero.nextElementSibling;
      while (next && !next.offsetHeight) next = next.nextElementSibling;
      if (next) next.scrollIntoView({ behavior: root.classList.contains('motion') ? 'smooth' : 'auto', block: 'start' });
    });
  });

  var motion = root.classList.contains('motion') && 'IntersectionObserver' in window;
  if (!motion) return;

  function once(el, cls, threshold) {
    var io = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return;
      io.disconnect(); el.classList.add(cls);
    }, { threshold: threshold || 0.25 });
    io.observe(el);
  }

  /* Scan line on card hover (mouse users) */
  if (window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
    each('.card, .feature-item, .dcard, .price-card', function (c) {
      if (c.querySelector(':scope > .scanline')) return;
      var s = document.createElement('span');
      s.className = 'scanline'; s.setAttribute('aria-hidden', 'true');
      c.appendChild(s);
    });
  }

  /* Testimonial words come into focus one by one */
  each('.quote-panel blockquote', function (q) {
    if (q.querySelector('.qw')) return;
    var words = q.textContent.trim().split(/\s+/);
    q.textContent = '';
    words.forEach(function (w, i) {
      var s = document.createElement('span');
      s.className = 'qw'; s.style.setProperty('--i', i); s.textContent = w;
      q.appendChild(s);
      if (i < words.length - 1) q.appendChild(document.createTextNode(' '));
    });
  });

  each('[data-flow]', function (el) { once(el, 'in', 0.3); });
  each('[data-pills]', function (el) { once(el, 'in', 0.5); });
  each('[data-photo-band]', function (el) { once(el, 'in', 0.35); });

  /* Scroll-linked: drifting words, glow stepper, photo band zoom */
  var drifts = Array.prototype.slice.call(document.querySelectorAll('[data-drift]'));
  var glows = Array.prototype.slice.call(document.querySelectorAll('[data-glow-steps]'));
  var bands = Array.prototype.slice.call(document.querySelectorAll('[data-photo-band]'));
  var ticking = false;
  function frame() {
    ticking = false;
    var vh = window.innerHeight || 800;
    drifts.forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect();
      if (box.bottom < 0 || box.top > vh) return;
      var p = clamp((vh - box.top) / (vh + box.height));
      el.style.setProperty('--dx', ((0.15 - p) * window.innerWidth * 0.6).toFixed(1) + 'px');
    });
    glows.forEach(function (ol) {
      var r = ol.getBoundingClientRect();
      var p = clamp((vh * 0.65 - r.top) / r.height);
      ol.style.setProperty('--gs', p.toFixed(3));
      ol.style.setProperty('--gh', r.height + 'px');
      var reach = p * r.height + 60;
      Array.prototype.forEach.call(ol.children, function (li) { li.classList.toggle('lit', li.offsetTop + 20 <= reach); });
    });
    bands.forEach(function (b) {
      var r = b.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      b.style.setProperty('--pb', clamp((vh - r.top) / (vh * 0.9 + r.height * 0.3)).toFixed(3));
    });
  }
  function request() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  if (drifts.length || glows.length || bands.length) {
    window.addEventListener('scroll', request, { passive: true });
    window.addEventListener('resize', request);
    frame();
  }

  /* Giant marquee: drifts on its own, speeds up with scrolling and turns with scroll direction */
  each('[data-big-marquee]', function (sec) {
    var track = sec.querySelector('.bm-track'), run = track && track.firstElementChild;
    if (!run) return;
    var x = 0, dir = -1, boost = 0, lastY = window.scrollY, visible = false, raf = 0, prev = 0;
    window.addEventListener('scroll', function () {
      var y = window.scrollY, d = y - lastY; lastY = y;
      if (d) { dir = d > 0 ? -1 : 1; boost = Math.min(boost + Math.abs(d) * 0.35, 14); }
    }, { passive: true });
    function step(t) {
      var dt = prev ? Math.min(t - prev, 50) : 16; prev = t;
      var w = run.offsetWidth;
      x += dir * (0.6 + boost) * dt / 16;
      boost *= 0.92;
      if (x <= -w) x += w; else if (x > 0) x -= w;
      track.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
      if (visible) raf = requestAnimationFrame(step); else { raf = 0; prev = 0; }
    }
    new IntersectionObserver(function (es) {
      visible = es[0].isIntersecting;
      if (visible && !raf) raf = requestAnimationFrame(step);
    }).observe(sec);
  });
})();


/* =========================================================
   v9 light / dark theme toggle (saved as 'gysta-theme'; dark is the default)
   ========================================================= */
(function () {
  'use strict';
  var root = document.documentElement, KEY = 'gysta-theme';
  var meta = document.querySelector('meta[name="theme-color"]');
  var toggles = Array.prototype.slice.call(document.querySelectorAll('[data-theme-toggle]'));
  function current() { return root.getAttribute('data-theme') === 'light' ? 'light' : 'dark'; }
  function sync() {
    var light = current() === 'light';
    if (meta) meta.setAttribute('content', light ? '#FAF8F3' : '#0A1628');
    toggles.forEach(function (b) {
      b.setAttribute('aria-pressed', light ? 'true' : 'false');
      b.setAttribute('title', light ? 'Switch to dark mode' : 'Switch to light mode');
    });
  }
  function apply(t) { root.setAttribute('data-theme', t); sync(); }
  sync();
  toggles.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = current() === 'light' ? 'dark' : 'light';
      try { localStorage.setItem(KEY, next); } catch (e) {}
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (reduce || !document.startViewTransition) { apply(next); return; }
      var r = btn.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
      root.style.setProperty('--tx', x + 'px');
      root.style.setProperty('--ty', y + 'px');
      root.style.setProperty('--tr', Math.ceil(Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y))) + 'px');
      root.classList.add('theme-vt');
      var vt = document.startViewTransition(function () { apply(next); });
      var done = function () { root.classList.remove('theme-vt'); };
      vt.finished.then(done, done);
    });
  });
  /* keep other open tabs in step */
  window.addEventListener('storage', function (e) {
    if (e.key === KEY && (e.newValue === 'light' || e.newValue === 'dark')) apply(e.newValue);
  });
})();
