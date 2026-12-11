from common import *


def build_campaigns():
    camps = [
        ('headset', 'Technical Support', 'Tier I and II support campaigns. Includes inbound issue handling templates, remote diagnostics scripts, and setup routines.', 'technical-support'),
        ('code', 'Website Sales', 'High-converting outbound web packages campaigns. Complete pitch decks, proposal templates, and client hooks supplied.', 'website-sales'),
        ('megaphone', 'Digital Marketing', 'Outbound marketing retainer packages sales. Pre-audited target lists, proposal setups, and ROI matrices included.', 'digital-marketing'),
        ('phone', 'Domestic Sales', 'High-volume calling campaigns inside India. Localized scripts, Dialers guidelines, and performance-based incentive frameworks.', 'domestic-sales'),
    ]
    cards = ''.join(f'''<article class="card">
  {ibox(i)}
  <h3>{t}</h3>
  <p>{d}</p>
  <div class="card-foot"><a href="#partnership-form" class="btn btn-dark btn-sm" data-campaign="{v}">Acquire Campaign</a></div>
</article>''' for i, t, d, v in camps)

    steps = [('Campaign', 'Ready-to-dial data and pitch scripts'), ('Training', 'Complete webinars, pitch recordings, coaching'),
             ('CRM', 'Integrated dashboards and lead metrics'), ('QA', 'Daily QA check audits and feedback cycles'),
             ('Daily Support', 'Dedicated campaign manager access')]
    nodes = ''.join(f'<span class="flow-node" style="--i:{n}"><i></i>{t}</span>' for n, (t, d) in enumerate(steps))
    xs = [100, 300, 500, 700, 900]
    jog = [40, -40, 0, 40, -40]
    lines = ''.join(f'<path d="M{x} 0 V30 H{x + j} V70 H{x} V100" pathLength="1" style="--i:{n}"/>' if j else f'<path d="M{x} 0 V100" pathLength="1" style="--i:{n}"/>'
                    for n, (x, j) in enumerate(zip(xs, jog)))
    cards_flow = ''.join(f'<li style="--i:{n}"><span class="n">{n + 1}</span><strong>{t}</strong><span>{d}</span></li>' for n, (t, d) in enumerate(steps))
    flow_html = (f'<div class="flow" data-flow data-no-reveal><div class="flow-rail">{nodes}</div>'
                 f'<svg class="flow-lines" viewBox="0 0 1000 100" preserveAspectRatio="none" aria-hidden="true">{lines}</svg>'
                 f'<ol class="flow-cards">{cards_flow}</ol></div>')

    body = f'''
{page_hero([('campaigns.html', 'Acquire Campaigns')], 'BPO Partnership', 'Acquire Live Campaigns',
           'Partner with Gysta and run proven campaigns with full support — training, CRM, QA, and daily guidance.',
           image='bpo-operations',
           buttons=[('#partnership-form', 'Become a Delivery Partner', 'btn-primary'), ('faq.html', 'Read the FAQ', 'btn-outline')])}

<section class="section">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Open Verticals</span><h2>Campaigns Available</h2></div>
    <div class="grid grid-4">{cards}</div>
  </div>
</section>

<section class="section alt">
  <div class="container">
    <div class="section-head center"><span class="eyebrow">Partnership Model</span><h2>How Gysta Partnership Works</h2></div>
    <article class="card provide-card">
      {ibox('briefcase')}
      <h3>You Provide:</h3>
      {checklist(['<strong>Infrastructure</strong> (IT Setup, PC Hardware)', '<strong>Agents</strong> (Capable English or Local languages callers)', '<strong>Team Leaders</strong> (To enforce daily call parameters)'])}
    </article>
    <article class="card featured flow-card">
      {ibox('layers', True)}
      <h3>We Provide (5-Step Process):</h3>
      {flow_html}
    </article>
  </div>
</section>

<section class="section" id="partnership-form">
  <div class="container split top">
    <div>
      <span class="eyebrow">Apply</span>
      <h2>Become a Delivery Partner</h2>
      <p class="lead">Submit the details of your call center infrastructure and we will get back to you within 24 hours.</p>
      <p class="muted">A minimum of 10 seats is recommended to start a campaign partnership. We support setups from 10 to 100+ seats.</p>
      <p class="muted">Questions? Email <a href="mailto:info@gystaglobalsolutions.com">info@gystaglobalsolutions.com</a> or see our <a href="faq.html">FAQ</a>.</p>
    </div>
    <div class="form-card">
      <form id="campaign-enquiry" action="{API_BASE}/api/campaign" method="POST" data-ajax data-success="Thank you — your partnership enquiry has been sent. We will get back to you within 24 hours.">
        <div class="form-grid">
          <div class="hp" aria-hidden="true"><label for="hp-website">Leave this field empty</label><input type="text" id="hp-website" name="website" tabindex="-1" autocomplete="off"></div>
          <div class="field float-label"><label for="name">Full Name</label><input type="text" id="name" name="name" required autocomplete="name" placeholder=" "></div>
          <div class="field float-label"><label for="email">Corporate Email</label><input type="email" id="email" name="email" required autocomplete="email" placeholder=" "></div>
          <div class="field float-label"><label for="phone">Phone Number</label><input type="tel" id="phone" name="phone" required autocomplete="tel" placeholder=" "></div>
          <div class="field float-label pinned"><label for="seats">Number of Seats Available</label>
            <select id="seats" name="seats" required>
              <option value="10-25">10 – 25 Seats</option><option value="26-50">26 – 50 Seats</option>
              <option value="51-100">51 – 100 Seats</option><option value="100+">100+ Seats</option>
            </select></div>
          <div class="field float-label pinned full"><label for="campaign-select">Campaign Interested In</label>
            <select id="campaign-select" name="campaign" required>
              <option value="technical-support">Technical Support</option><option value="website-sales">Website Sales</option>
              <option value="digital-marketing">Digital Marketing</option><option value="domestic-sales">Domestic Sales</option>
            </select></div>
          <div class="field float-label pinned full"><label for="infrastructure">Describe Your Infrastructure &amp; Calling Experience</label>
            <textarea id="infrastructure" name="infrastructure" placeholder="Tell us about your dialers, ISP setup, agent calling experience..." required></textarea></div>
          <div class="full"><button type="submit" class="btn btn-primary btn-block">Submit Partnership Enquiry</button>
            <p class="form-status" role="status" aria-live="polite"></p></div>
        </div>
      </form>
    </div>
  </div>
</section>
'''
    extra = '''<script>
document.querySelectorAll('[data-campaign]').forEach(function (a) {
  a.addEventListener('click', function () {
    var s = document.getElementById('campaign-select');
    if (s) s.value = a.getAttribute('data-campaign');
  });
});
</script>'''
    return page('campaigns.html', 'Acquire Campaigns | BPO Partnership | Gysta Global Solutions',
                'Partner with Gysta as a delivery partner and run proven Technical Support, Website Sales, Digital Marketing and Domestic Sales campaigns with full support.',
                'campaigns', body, extra)


def build_contact():
    body = f'''
{page_hero([('contact.html', 'Contact')], 'Get in Touch', 'Contact Us',
           'Have an enquiry? Fill out the form below or drop us a message on WhatsApp.',
           buttons=[(WHATSAPP, WA_SVG + '<span>Chat on WhatsApp</span>', 'btn-wa btn-wa-lg'), (f'tel:{PHONE_TEL}', f'Call {PHONE_DISPLAY}', 'btn-outline')])}

<section class="section">
  <div class="container split split-5-7 top">
    <div>
      <h2 style="font-size:1.5rem">Direct Channels</h2>
      <div class="contact-list" style="margin-top:20px">
        <div class="contact-item">{ibox('mail')}<div><p>Email Address</p><a href="mailto:info@gystaglobalsolutions.com">info@gystaglobalsolutions.com</a></div></div>
        <!-- TODO: confirm the real phone number (also used in the footer and WhatsApp link) -->
        <div class="contact-item">{ibox('phone')}<div><p>Phone Number</p><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div></div>
        <div class="contact-item">{ibox('chat', True)}<div><p>WhatsApp</p><a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Message us on WhatsApp</a></div></div>
        <div class="contact-item">{ibox('pin', True)}<div><p>Location</p><span>India</span></div></div>
        <div class="contact-item">{ibox('clock', True)}<div><p>Business Hours</p><span>Monday–Saturday, 9 AM – 7 PM IST</span></div></div>
      </div>
      <div class="map" style="margin-top:20px">
        <iframe title="Gysta location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3502.5620247653896!2d77.06013347587843!3d28.61291157567406!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x390d1b326aaaaaab%3A0x8670ff8b495d43a6!2sDwarka%20Sector%2012%2C%20Dwarka%2C%20Delhi!5e0!3m2!1sen!2sin!4v1700000000000!5m2!1sen!2sin"></iframe>
      </div>
    </div>
    <div class="form-card">
      <h2 style="font-size:1.5rem">Send a Message</h2>
      <p class="muted">Our team responds within 24 hours.</p>
      <form id="contact-form" action="{API_BASE}/api/contact" method="POST" data-ajax data-success="Thank you — your message has been sent. We will get back to you within 24 hours.">
        <div class="form-grid">
          <div class="hp" aria-hidden="true"><label for="hp-website">Leave this field empty</label><input type="text" id="hp-website" name="website" tabindex="-1" autocomplete="off"></div>
          <div class="field float-label"><label for="name">Full Name</label><input type="text" id="name" name="name" required autocomplete="name" placeholder=" "></div>
          <div class="field float-label"><label for="email">Email Address</label><input type="email" id="email" name="email" required autocomplete="email" placeholder=" "></div>
          <div class="field float-label pinned full"><label for="service-select">Service Interested In</label>
            <select id="service-select" name="service">
              <option value="bpo-solutions">BPO Solutions</option>
              <option value="website-design-dev">Website Design &amp; Development</option>
              <option value="digital-marketing">Digital Marketing Retainers</option>
              <option value="coaching-academy">Transformation Academy Coaching</option>
              <option value="gifts-gysta-moments">Gysta Moments Gifting</option>
              <option value="acquire-campaign">Acquire Campaigns Support</option>
              <option value="tech-support">Technical Support Packages</option>
              <option value="general-enquiry">General Business Enquiry</option>
            </select></div>
          <div class="field float-label full"><label for="message">Message</label><textarea id="message" name="message" placeholder=" " required></textarea></div>
          <div class="full"><button type="submit" class="btn btn-primary btn-block">Send Message</button>
            <p class="form-status" role="status" aria-live="polite"></p></div>
        </div>
      </form>
    </div>
  </div>
</section>
'''
    extra = ''
    return page('contact.html', 'Contact Us | Gysta Global Solutions Pvt. Ltd.',
                'Contact Gysta Global Solutions by email, phone or WhatsApp, or send us a message about BPO, IT, marketing, coaching or gifting.',
                'contact', body, extra)


FAQ = [
    ('business', 'Business', [
        ('What is Gysta Global Solutions?', 'Gysta Global Solutions Pvt. Ltd. is a multi-industry solutions provider headquartered in India. We offer BPO outsourcing, IT &amp; website development, digital marketing, professional coaching through our Transformation Academy, and curated gifting through Gysta Moments &amp; More.'),
        ('Is Gysta MSME registered?', 'Yes. Gysta Global Solutions Pvt. Ltd. is an MSME registered organization under the Ministry of Micro, Small and Medium Enterprises, Government of India.'),
        ('What industries does Gysta serve?', 'We serve 15+ industries including Healthcare, E-Commerce, Retail, BFSI, Telecom, Real Estate, Education, Technology, Coaching, Finance, and more. Our services are flexible enough to adapt to any industry vertical.'),
        ('How quickly can Gysta scale operations?', 'We can scale your operations up or down in as little as 48 hours. Our flexible workforce model, pre-trained talent pool, and robust infrastructure allow us to respond quickly to seasonal demands or growth spurts.'),
        ('What languages does your team support?', 'Our multilingual team supports 10+ languages including English, Hindi, Bengali, Tamil, Telugu, Kannada, Spanish, French, German, and Arabic. Additional language support can be recruited on demand.'),
    ]),
    ('campaigns', 'Campaigns', [
        ('What does "Acquire a Campaign" mean?', 'Acquiring a campaign means partnering with Gysta as a delivery partner. You provide the infrastructure (PCs, internet) and agents, and we provide the campaign data, scripts, CRM access, training, QA audits, and daily expert guidance.'),
        ('What campaigns are currently available?', 'We currently offer four campaign verticals: Technical Support, Website Sales, Digital Marketing, and Domestic Sales. Each comes with ready-to-use scripts, pitch decks, and lead data.'),
        ('What do I need to provide as a delivery partner?', 'You need to provide: (1) Infrastructure — IT setup, PC hardware, and internet; (2) Agents — capable English or local language callers; (3) Team Leaders — to enforce daily call parameters and manage floor ops.'),
        ('How many seats do I need to start?', 'A minimum of 10 seats is recommended to start a campaign partnership. We support setups from 10 to 100+ seats.'),
    ]),
    ('academy', 'Academy', [
        ('What is Gysta Transformation Academy?', "The Transformation Academy is Gysta's dedicated coaching and corporate training vertical. We provide upskilling programs for communication, personality development, sales training, and leadership development for individuals and teams."),
        ('Who can enroll in the Academy?', 'Anyone — from fresh graduates looking to build BPO-ready skills, to corporate teams needing specialised upskilling, to individual professionals seeking personal development coaching.'),
        ('Are certifications provided?', 'Yes. All Academy programs include a Gysta-issued completion certificate. Corporate batches can receive customized certification aligned to company training frameworks.'),
    ]),
    ('website', 'Website', [
        ('What website packages does Gysta offer?', 'We offer five website packages: Starter Website ₹57,999 ($699), Business Website ₹1,24,999 ($1,499), Professional Website ₹2,49,999 ($2,999), Ecommerce Website ₹4,15,999 ($4,999) and Custom Portal from ₹6,24,999 ($7,500+). See the IT Solutions page for what each package includes.'),
        ('What is the typical turnaround time?', 'Starter websites are delivered in 7–14 business days. Professional sites take 3–6 weeks. Enterprise projects are scoped individually with milestones, and typically take 8–16 weeks.'),
        ('Do you provide hosting and domain?', 'Yes. All Professional and Enterprise packages include first-year hosting and domain registration. Starter packages can add hosting as an optional add-on.'),
    ]),
    ('marketing', 'Digital Marketing', [
        ('What digital marketing services do you offer?', 'We offer SEO, SEM (Google/Bing Ads), social media marketing, content marketing, email campaigns, lead generation for Indian and US markets, and performance analytics reporting.'),
        ('Do you work with both Indian and US clients?', 'Yes. We have separate lead generation and outreach processes for Indian and US markets, each with region-specific pricing and optimized strategies.'),
        ('What is a typical marketing retainer cost?', 'Retainer packages vary by scope and geography. Indian market packages start from ₹15,000/mo. US market packages start from $500/mo. Custom enterprise packages are scoped during consultation.'),
    ]),
    ('gifts', 'Gifts', [
        ('What is Gysta Moments &amp; More?', 'Gysta Moments &amp; More is our curated e-commerce gifting division offering premium hampers for weddings, corporate events, engagement ceremonies, baby showers, and festive occasions.'),
        ('Do you accept bulk orders?', 'Yes. Bulk orders of 50+ units qualify for volume discounts. Corporate gift programs with branding and custom packaging are available for orders of 100+ units.'),
        ('Can I customize the gift hamper contents?', 'Absolutely. Our team works with you to curate each hamper to your exact specifications — from product selection, dietary requirements, to branded packaging and personalized messaging.'),
    ]),
    ('contact', 'Contact', [
        ('How do I reach Gysta?', f'You can reach us via email at <a href="mailto:info@gystaglobalsolutions.com">info@gystaglobalsolutions.com</a>, by phone at <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>, or through the contact form on our <a href="contact.html">Contact page</a>. Our team responds within 24 hours.'),
        ('What are your business hours?', 'Our offices are open Monday–Saturday, 9 AM – 7 PM IST. BPO operations run 24/7 depending on the client engagement.'),
        ('Where is Gysta headquartered?', 'Gysta Global Solutions Pvt. Ltd. is headquartered in India, with expanding operations across Southeast Asia and planned presence in the Middle East.'),
    ]),
]


def build_faq():
    total = sum(len(q) for _, _, q in FAQ)
    bar = (f'<button type="button" class="filter-btn active" data-filter="all" aria-pressed="true">All questions<span class="count">{total}</span></button>'
           + ''.join(f'<button type="button" class="filter-btn" data-filter="{k}" aria-pressed="false">{n}<span class="count">{len(qs)}</span></button>'
                     for k, n, qs in FAQ))
    groups = ''
    for k, n, qs in FAQ:
        items = ''.join(f'<details class="faq-item"><summary>{q}</summary><div class="answer"><p>{a}</p></div></details>' for q, a in qs)
        groups += f'<div class="faq-group" data-cat="{k}"><h2>{n}</h2>{items}</div>'

    body = f'''
{page_hero([('faq.html', 'FAQ')], 'Help Center', 'Frequently Asked Questions',
           'Find answers about our services, campaigns, academy, website packages, digital marketing, gifting, and more.')}

<section class="section">
  <div class="container faq-layout">
    <aside class="faq-side" aria-label="Search and filter questions">
      <div class="faq-search">{icon('search')}<input type="search" id="faq-search" placeholder="Search FAQs by keywords..." aria-label="Search FAQs"></div>
      <p class="faq-side-label">Categories</p>
      <div class="filter-bar" id="faq-filters">{bar}</div>
      <div class="faq-side-help">
        <strong>Can&rsquo;t find an answer?</strong>
        <a href="contact.html" class="link-arrow">Contact our team</a>
      </div>
    </aside>
    <div class="faq-main">
      <div id="faq-list">{groups}</div>
      <div class="faq-empty" id="faq-empty" hidden>
        <h3>No FAQ Results Found</h3>
        <p class="muted">We couldn't find any answers matching your keywords. Please try adjusting your search terms or contact our support team directly.</p>
        <a href="contact.html" class="btn btn-dark btn-sm">Contact Us</a>
      </div>
    </div>
  </div>
</section>

{cta_band('Still Have Questions?', 'Our team is ready to help. Reach out and we&rsquo;ll get back to you within 24 hours.',
          [('contact.html', 'Contact Us', 'btn-primary')])}
'''
    return page('faq.html', 'FAQ | Gysta Global Solutions Pvt. Ltd.',
                'Answers about Gysta services, campaign partnerships, the Transformation Academy, website packages, digital marketing, gifting and contact details.',
                'faq', body, progress=True)


def build_payments():
    from payui import upi_card, payment_form
    body = f"""
{page_hero([('payments.html', 'Make a Payment')], 'Payments', 'Make a Payment',
           'Pay Gysta Global Solutions with any UPI app: Google Pay, PhonePe, Paytm, BHIM or your bank&rsquo;s app. Then send us the screenshot below.')}

<section class="section">
  <div class="container split split-5-7 top pay-layout">
    <div class="card pay-card">
      {upi_card(summary=True, eager=True)}
    </div>
    <div>
      <span class="eyebrow">How It Works</span>
      <h2 style="font-size:1.8rem">Pay in three steps</h2>
      <ol class="pay-steps">
        <li><strong>Scan or enter the UPI ID</strong><span>Scan the QR code with any UPI app, or pay to <b>{UPI_ID}</b>.</span></li>
        <li><strong>Check the name and amount</strong><span>Make sure the payee shows as <b>{UPI_NAME}</b>, enter the agreed amount and pay.</span></li>
        <li><strong>Send us the confirmation</strong><span>Fill in the form below and attach the payment screenshot. It goes straight to our founders.</span></li>
      </ol>
      <div class="card pay-confirm-card" id="confirm">
        <h3>Payment confirmation</h3>
        <p class="muted small">We will check the payment and confirm by email, usually within one working day.</p>
        {payment_form('Make a Payment page', 'pay-page-form')}
      </div>
      <p class="small muted pay-alt">Prefer chat? <a id="pay-wa" href="https://wa.me/{WHATSAPP_NUMBER}?text=Hello%20Gysta%2C%20I%20have%20made%20a%20UPI%20payment.%20Transaction%20ID%20(UTR)%3A%20" target="_blank" rel="noopener noreferrer">Send it on WhatsApp</a> or <a id="pay-mail" href="mailto:info@gystaglobalsolutions.com?subject=Payment%20confirmation">by email</a>.</p>
      <div class="notice pay-notes">
        <ul>
          <li>UPI payments are made in Indian rupees from Indian bank accounts. Paying from the US, Europe or elsewhere? <a href="contact.html">Contact us</a> for bank transfer details.</li>
          <li>UPI apps usually allow up to ₹1,00,000 in a single payment. For larger amounts, contact us for bank transfer details.</li>
          <li>Keep your transaction ID until we confirm your payment.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

{cta_band('Not sure what to pay?', 'Contact us first and we will confirm the package and amount with you.',
          [('contact.html', 'Contact Us', 'btn-primary'), ('services.html', 'View Services &amp; Pricing', 'btn-outline')])}
"""
    return page('payments.html', 'Make a Payment | Gysta Global Solutions Pvt. Ltd.',
                'Pay Gysta Global Solutions by UPI: scan the QR code or pay to the UPI ID, then upload your payment screenshot to confirm.',
                'payments', body)


def build_404():
    body = '''
<section class="section glow notfound">
  <div class="container">
    <p class="nf-code" aria-hidden="true">404</p>
    <span class="eyebrow">Page not found</span>
    <h1>This page could not be <em>found</em></h1>
    <p class="lead">The page you are looking for may have moved or no longer exists. Try one of these instead:</p>
    <div class="btn-row">
      <a href="index.html" class="btn btn-primary">Back to Home</a>
      <a href="services.html" class="btn btn-outline">Explore Services</a>
      <a href="contact.html" class="link-arrow" style="margin-left:8px">Contact Us</a>
    </div>
  </div>
</section>
'''
    html = page('404.html', 'Page not found | Gysta Global Solutions Pvt. Ltd.',
                'The page you are looking for could not be found.', '', body, robots='noindex, follow')
    # A 404 page can be served at any URL depth, so use root-relative links.
    import re
    html = re.sub(r'(href|src|srcset)="(?!https?:|mailto:|tel:|data:|#|/)([^"]+)"', lambda m: f'{m.group(1)}="/{m.group(2)}"', html)
    html = re.sub(r'(assets/img/[\w-]+\.webp \d+w), (assets/)', r'\1, /\2', html)
    return html


def build_legal(filename, title, html, desc):
    body = f'''
{page_hero([(filename, title)], 'Legal', title, 'Last updated: June 29, 2026')}

<section class="section">
  <div class="container narrow legal">
{html}
  </div>
</section>
'''
    return page(filename, f'{title} | Gysta Global Solutions Pvt. Ltd.', desc, filename, body, progress=True)
