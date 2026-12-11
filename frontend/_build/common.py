"""Shared layout for the Gysta static site build."""

ICONS = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'chev': '<path d="m6 9 6 6 6-6"/>',
    'headset': '<path d="M3 14v-2a9 9 0 0 1 18 0v2"/><path d="M21 15a2 2 0 0 1-2 2h-1v-6h1a2 2 0 0 1 2 2zM3 15a2 2 0 0 0 2 2h1v-6H5a2 2 0 0 0-2 2z"/><path d="M18 17v1a3 3 0 0 1-3 3h-3"/>',
    'code': '<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
    'megaphone': '<path d="M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1z"/><path d="M16 8a5 5 0 0 1 0 8M19 5a9 9 0 0 1 0 14"/>',
    'cap': '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
    'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v9H5v-9"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
    'monitor': '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>',
    'briefcase': '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2M2 13h20"/>',
    'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.8 2z"/>',
    'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    'users': '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    'user': '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    'heart': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    'globe': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 4 10 15 15 0 0 1-4 10 15 15 0 0 1-4-10 15 15 0 0 1 4-10z"/>',
    'layers': '<path d="m12 2 10 5-10 5L2 7l10-5z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
    'trend': '<path d="m23 6-9.5 9.5-5-5L1 18"/><path d="M17 6h6v6"/>',
    'settings': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'badge': '<circle cx="12" cy="8" r="6"/><path d="M15.5 13 17 22l-5-3-5 3 1.5-9"/>',
    'chart': '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
    'award': '<circle cx="12" cy="9" r="6"/><path d="m8.5 13.9-1.5 8.1 5-3 5 3-1.5-8.1"/>',
    'qr': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
    'copy': '<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
    'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
    'upload': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m17 8-5-5-5 5M12 3v12"/>',
    'file': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h4"/>',
    'bulb': '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.3h6c0-1 .4-1.8 1-2.3A7 7 0 0 0 12 2z"/>',
    'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
    'database': '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.7-4 3-9 3s-9-1.3-9-3"/><path d="M3 5v14c0 1.7 4 3 9 3s9-1.3 9-3V5"/>',
    'pen': '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    'share': '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    'ring': '<circle cx="12" cy="14" r="7"/><path d="m9 3 3 4 3-4"/>',
    'star': '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
    'expand': '<path d="M7 17 17 7M9 7h8v8"/>',
    'laptop': '<rect x="4" y="4" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
    'apple': '<path d="M16 3c-1.5.2-3 1.2-3.5 2.6M12 7c-1-.5-2-.8-3-.8C6.2 6.2 4 8.6 4 12c0 4 3 9 5.5 9 1 0 1.6-.6 2.5-.6s1.5.6 2.5.6C17 21 20 16 20 12.5c0-3-2-5.6-4.6-5.6-1.3 0-2.3.6-3.4 1.1z"/>',
}


def icon(name, cls=''):
    c = f' class="{cls}"' if cls else ''
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def ibox(name, teal=False):
    return f'<div class="icon-box{" teal" if teal else ""}">{icon(name)}</div>'


ARROW = ''  # chevrons are drawn by CSS on .btn-primary, .btn-dark and .link-arrow

def brand_lockup(sizes, eager):
    """Round Gysta badge + 'Gysta / Global Solutions' wordmark (header and footer)."""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="brand-logo" src="assets/img/gysta-logo-160.webp" '
            f'srcset="assets/img/gysta-logo-160.webp 156w, assets/img/gysta-logo-320.webp 312w" sizes="{sizes}" '
            f'width="156" height="160" alt="" {load} decoding="async">'
            '<span class="brand-text"><span class="brand-name">Gysta</span><span class="brand-sub">Global Solutions</span></span>')


DIVISIONS = [
    ('bpo-solutions.html', 'BPO Solutions'),
    ('it-solutions.html', 'IT Solutions'),
    ('digital-marketing.html', 'Digital Marketing'),
    ('transformation-academy.html', 'Transformation Academy'),
    ('gysta-moments.html', 'Gysta Moments &amp; More'),
    ('tech-support.html', 'Technical Support Packages'),
]

IMG_SIZE = {'it-solutions': (1024, 786), 'tanay-sau': (1024, 1365), 'sutapa-mondal': (1024, 1365)}


import json as _json, os as _os
LQIP = _json.load(open(_os.path.join(_os.path.dirname(__file__), 'lqip.json')))


def pic(name, alt, sizes='(max-width: 900px) 100vw, 50vw', cls='', eager=False):
    """Responsive WebP image with JPG fallback, wrapped in a tiny blurred preview (blur-up)."""
    w, h = IMG_SIZE.get(name, (1024, 1024))
    c = f' class="{cls}"' if cls else ''
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<span class="lqip" style="background-image:url({LQIP[name]})">'
            f'<picture><source type="image/webp" srcset="assets/img/{name}-640.webp 640w, assets/img/{name}-1024.webp 1024w" sizes="{sizes}">'
            f'<img src="assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}"{c} {load} decoding="async"></picture></span>')


WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>')

DIV_INFO = [
    ('bpo-solutions.html', 'BPO Solutions', 'headset', 'Outsourcing, 24/7 customer support and domestic sales campaigns'),
    ('it-solutions.html', 'IT Solutions', 'code', 'Websites, software solutions and IT consulting'),
    ('digital-marketing.html', 'Digital Marketing', 'megaphone', 'SEO, Google &amp; Facebook ads, social media and branding'),
    ('transformation-academy.html', 'Transformation Academy', 'cap', 'Coaching and mentorship for India and global clients'),
    ('gysta-moments.html', 'Gysta Moments &amp; More', 'gift', 'Wedding, engagement and corporate gift hampers'),
    ('tech-support.html', 'Technical Support Packages', 'monitor', 'Independent Windows PC and macOS support plans'),
]

# Base URL of the backend API. Empty = same server as the website (backend/ serves both).
# If the API is hosted elsewhere, set e.g. 'https://api.gystaglobalsolutions.com' and rebuild.
API_BASE = ''

PHONE_DISPLAY = '+91 9874622119'
PHONE_TEL = '+919874622119'
WHATSAPP = 'https://wa.me/919874622119?text=Hello%20Gysta%20Support%2C%20I%20have%20an%20enquiry'
WHATSAPP_NUMBER = '919874622119'

# UPI payments (decoded from the founders' Google Pay QR code; assets/img/upi-qr.svg encodes UPI_URI)
UPI_ID = 'natasha.mondal15@okicici'
UPI_NAME = 'Sutapa Mondal'
UPI_URI = 'upi://pay?pa=natasha.mondal15@okicici&pn=Sutapa%20Mondal&aid=uGICAgICjoLKLZQ'


def header(active):
    def cls(key):
        return ' class="active" aria-current="page"' if key == active else ''

    about_active = active in ('about', 'directors')
    svc_active = active == 'services' or active in [d[0] for d in DIVISIONS]

    def mitem(href, name, ic, desc, key):
        act = ' active' if key == active else ''
        cur = ' aria-current="page"' if key == active else ''
        return (f'<a href="{href}" class="mega-item{act}"{cur}><span class="mi-ic">{icon(ic)}</span>'
                f'<span class="mi-text"><strong>{name}</strong><small>{desc}</small></span></a>')

    about_links = ('<div class="mega-grid one">'
                   + mitem('about.html', 'About Us', 'globe', 'Our story, values and milestones', 'about')
                   + mitem('directors.html', 'Leadership', 'users', 'Meet our founders and directors', 'directors')
                   + '</div>')
    from pricing import mega_divisions  # local import: pricing.py imports from this module
    svc_links = (mega_divisions(active)
                 + f'<div class="mega-foot"><a href="services.html" class="link-arrow{" active" if active == "services" else ""}">All services</a>'
                 + '<a href="campaigns.html" class="link-arrow">Acquire a campaign</a>'
                 + '<a href="payments.html" class="link-arrow">Make a payment</a></div>')

    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a href="index.html" class="brand" aria-label="Gysta Global Solutions home">
      {brand_lockup('51px', True)}
    </a>
    <button type="button" class="theme-toggle" data-theme-toggle aria-pressed="false" aria-label="Light mode" title="Switch to light mode">
      <svg class="tt-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.6 4.6l1.6 1.6M17.8 17.8l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.6 19.4l1.6-1.6M17.8 6.2l1.6-1.6"/></svg>
      <svg class="tt-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.5 14.4A8.5 8.5 0 0 1 9.6 3.5a8.5 8.5 0 1 0 10.9 10.9z"/></svg>
    </button>
    <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="main-nav">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
    </button>
    <nav class="main-nav" id="main-nav" aria-label="Main">
      <div class="nav-links">
        <div class="nav-drop{' active' if about_active else ''}">
          <button type="button" aria-expanded="false" aria-haspopup="true">About {icon('chev')}</button>
          <div class="drop-menu mega-menu small">{about_links}</div>
        </div>
        <div class="nav-drop wide{' active' if svc_active else ''}">
          <button type="button" aria-expanded="false" aria-haspopup="true">Business Divisions {icon('chev')}</button>
          <div class="drop-menu mega-menu wide">{svc_links}</div>
        </div>
        <a href="campaigns.html"{cls("campaigns")}>Acquire Campaigns</a>
        <a href="faq.html"{cls("faq")}>FAQ</a>
      </div>
      <div class="nav-actions">
        <a href="{WHATSAPP}" class="wa-head" target="_blank" rel="noopener noreferrer" aria-label="Chat with us on WhatsApp" title="Chat on WhatsApp">{WA_SVG}<span>WhatsApp</span></a>
        <a href="contact.html" class="text-link{' active' if active == 'contact' else ''}">Contact us</a>
        <a href="campaigns.html#partnership-form" class="btn btn-primary btn-sm">Acquire a Campaign</a>
      </div>
    </nav>
  </div>
</header>'''


SOCIAL = {
    'LinkedIn': '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6zM2 9h4v12H2z"/><circle cx="4" cy="4" r="2"/>',
    'Twitter': '<path d="M23 3a10.9 10.9 0 0 1-3.1 1.5 4.5 4.5 0 0 0-7.9 3v1A10.7 10.7 0 0 1 3 4s-4 9 5 13a11.6 11.6 0 0 1-7 2c9 5 20 0 20-11.5 0-.3 0-.6-.1-.8A7.7 7.7 0 0 0 23 3z"/>',
    'Facebook': '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
}


def footer():
    socials = ''.join(
        f'<a href="#" aria-label="{n}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg></a>'
        for n, p in SOCIAL.items())
    divs = ''.join(f'<li><a href="{f}">{n}</a></li>' for f, n in DIVISIONS[:5])
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a href="index.html" class="brand" aria-label="Gysta Global Solutions home">{brand_lockup('70px', False)}</a>
        <p>Gysta Global Solutions Pvt. Ltd. is a global Business Process Outsourcing (BPO) and multi-industry solutions partner.</p>
        <!-- TODO: replace # with the real social profile URLs -->
        <div class="socials">{socials}</div>
      </div>
      <div>
        <h4>Divisions</h4>
        <ul>{divs}</ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="about.html">About Us</a></li>
          <li><a href="directors.html">Leadership</a></li>
          <li><a href="campaigns.html">Acquire Campaigns</a></li>
          <li><a href="services.html">Services</a></li>
          <li><a href="faq.html">FAQ</a></li>
          <li><a href="payments.html">Make a Payment</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:info@gystaglobalsolutions.com">info@gystaglobalsolutions.com</a></li>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li>India</li>
          <li><a href="contact.html">Send us a message</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-docs">
      <span class="fd-label">Company Documents</span>
      <div class="fd-links">
        <a class="doc-link" href="assets/docs/gysta-msme-registration-certificate.pdf" target="_blank" rel="noopener">{icon('file')}<span>MSME Registration Certificate</span><span class="doc-tag">PDF</span></a>
        <a class="doc-link" href="assets/docs/gysta-certificate-of-incorporation.pdf" target="_blank" rel="noopener">{icon('file')}<span>Certificate of Incorporation</span><span class="doc-tag">PDF</span></a>
      </div>
    </div>
    <div class="footer-bottom">
      <span><span class="loc">{icon('globe')} India</span>&nbsp;&nbsp;&middot;&nbsp;&nbsp;&copy; <span id="year">2026</span> Gysta Global Solutions Pvt. Ltd. All rights reserved.</span>
      <nav aria-label="Legal"><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a></nav>
    </div>
  </div>
  <div class="foot-word" aria-hidden="true">GYSTA</div>
</footer>

<div class="help-widget">
  <div class="help-panel" id="help-panel" hidden>
    <div class="help-head">
      <div><strong>Gysta Support</strong><span>We reply within 24 hours</span></div>
      <button type="button" class="help-close" aria-label="Close">&times;</button>
    </div>
    <div class="help-body">
      <p>Hello! Thank you for visiting Gysta Global Solutions. How can we help you scale your business operations today?</p>
      <div class="help-links">
        <a href="campaigns.html">Acquire a Campaign</a>
        <a href="contact.html?service=website-design-dev">Request IT Quote</a>
        <a href="transformation-academy.html">Join Academy</a>
        <a href="contact.html">Send us a message</a>
        <a href="payments.html">Make a payment</a>
        <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a>
      </div>
      <p class="help-foot">Or email <a href="mailto:info@gystaglobalsolutions.com">info@gystaglobalsolutions.com</a></p>
    </div>
  </div>
  <button type="button" class="help-toggle" aria-expanded="false" aria-controls="help-panel">{icon('chat')} Need help?</button>
</div>

<nav class="mobile-bar" aria-label="Quick contact">
  <a href="tel:{PHONE_TEL}">{icon('phone')}<span>Call</span></a>
  <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">{WA_SVG}<span>WhatsApp</span></a>
  <a href="contact.html" class="primary">{icon('mail')}<span>Enquire</span></a>
</nav>'''


HEAD_SCRIPT = """<script>(function(){var d=document.documentElement;try{if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches&&'IntersectionObserver' in window){d.classList.add('motion');}}catch(e){}var r=null;try{r=localStorage.getItem('gysta-region');}catch(e){}if(r!=='in'&&r!=='us'&&r!=='eu'){var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'';}catch(e){}r=(tz==='Asia/Kolkata'||tz==='Asia/Calcutta')?'in':(tz.indexOf('Europe/')===0?'eu':'us');}d.setAttribute('data-region',r);var t=null;try{t=localStorage.getItem('gysta-theme');}catch(e){}if(t!=='light')t='dark';d.setAttribute('data-theme',t);if(t==='light'){var m=document.querySelector('meta[name=theme-color]');if(m)m.setAttribute('content','#FAF8F3');}})();</script>"""


def page(filename, title, description, active, body, extra_after_footer='', robots='index, follow', progress=False, pre_body=''):
    canonical = 'https://www.gysta.com/' + ('' if filename == 'index.html' else filename)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0A1628">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/img/favicon-192.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:site_name" content="Gysta Global Solutions">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://www.gysta.com/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="https://www.gysta.com/assets/img/og-image.jpg">
{HEAD_SCRIPT}
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
{pre_body}{header(active)}
{'<div class="read-progress" aria-hidden="true"></div>' if progress else ''}
<main id="main">
{body}
</main>
{footer()}
{extra_after_footer}
<script src="assets/js/main.js"></script>
</body>
</html>
'''


def page_hero(crumbs, eyebrow, h1, intro, image=None, buttons=None, alt=''):
    trail = '<a href="index.html">Home</a>'
    for href, name in crumbs[:-1]:
        trail += f'<span>/</span><a href="{href}">{name}</a>'
    trail += f'<span>/</span>{crumbs[-1][1]}'
    photo = (f'<div class="ph-photo" aria-hidden="true" data-parallax="0.12" data-parallax-mode="top">{pic(image, "", sizes="(max-width: 900px) 100vw, 60vw", eager=True)}</div>'
             if image else '')
    btns = ''
    if buttons:
        def ext(h):
            return ' target="_blank" rel="noopener noreferrer"' if h.startswith('http') else ''
        btns = '<div class="btn-row ph-actions">' + ''.join(f'<a href="{h}" class="btn {c}"{ext(h)}>{t}</a>' for h, t, c in buttons) + '</div>'
    badge = scroll_badge() if image else ''
    return f'''<section class="page-hero glow{' has-photo' if image else ''}">
  <span class="ph-beam" aria-hidden="true"></span>
  {photo}
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">{trail}</nav>
    <span class="eyebrow">{eyebrow}</span>
    <h1><span class="mask"><span>{h1}</span></span></h1>
    <p>{intro}</p>
    {btns}
  </div>
  {badge}
</section>'''


def scroll_badge(href=None):
    """Circular 'Scroll to explore' badge with rotating text (video: Valery)."""
    ring = ('<svg class="sb-ring" viewBox="0 0 100 100" aria-hidden="true"><defs><path id="sb-circle" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0"/></defs>'
            '<text><textPath href="#sb-circle" textLength="236" lengthAdjust="spacing">Scroll to explore &#8226; Scroll down &#8226; </textPath></text></svg>')
    inner = f'{ring}<span class="sb-arrow">{icon("arrow")}</span>'
    if href:
        return f'<a class="scroll-badge" href="{href}" aria-label="Scroll to the next section">{inner}</a>'
    return f'<button type="button" class="scroll-badge" data-scroll-next aria-label="Scroll to the next section">{inner}</button>'


def highlights(items):
    return '<ul class="highlights">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


# Faint grid with gold sparkles that twinkle on the grid crossings (decorative).
CTA_SKY = ('<span class="cta-sky" aria-hidden="true">'
           + ''.join(f'<i style="left:calc(50% + {x}px);top:calc(50% + {y}px);--t:{t}s"></i>'
                     for x, y, t in [(-352, -96, 0), (288, -96, 1.2), (-224, 96, 2.1), (416, 32, .6), (-480, 32, 1.7), (160, 160, 2.8), (32, -160, 3.3)])
           + '</span>')


def cta_band(title, text, buttons):
    btns = ''.join(f'<a href="{h}" class="btn {c}">{t}</a>' for h, t, c in buttons)
    return f'''<section class="cta-wrap">
  <div class="container">
    <div class="cta-panel">
      {CTA_SKY}
      <span class="eyebrow">Get Started Today</span>
      <h2>{title}</h2>
      <p>{text}</p>
      <div class="btn-row">{btns}</div>
    </div>
  </div>
</section>'''


def checklist(items, compact=False):
    return f'<ul class="check-list{" compact" if compact else ""}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
