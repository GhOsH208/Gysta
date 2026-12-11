from common import *


def media_card(img, alt, eyebrow, title, inner, href, link_text='Explore division'):
    return f'''<article class="card media-card">
  <a href="{href}" class="cover">{pic(img, alt, sizes="(max-width: 640px) 100vw, (max-width: 900px) 50vw, 380px")}</a>
  <div class="body">
    <span class="eyebrow">{eyebrow}</span>
    <h3><a href="{href}" style="color:inherit">{title}</a></h3>
    {inner}
    <div class="card-foot"><a href="{href}" class="link-arrow">{link_text}</a></div>
  </div>
</article>'''


from catalog import BY_KEY
from pricing import pricing_section, sub_nav, division_sub_links


# ---------------------------------------------------------------- motion sections
def conveyor():
    """BPO: customer contacts ride a belt into Gysta and come out resolved (decorative)."""
    chans = [('phone', 'Voice call', '-9deg'), ('mail', 'Email', '7deg'), ('chat', 'Live chat', '-4deg'), ('file', 'CRM ticket', '11deg')]
    ins = ''.join(f'<span class="cv-item" style="--i:{n};--r:{r}">{icon(i)}<b>{t}</b><em>Open</em></span>' for n, (i, t, r) in enumerate(chans))
    outs = ''.join(f'<span class="cv-item done" style="--i:{n}">{icon("check")}<b>{t}</b><em>Resolved</em></span>' for n, (i, t, r) in enumerate(chans))
    return f"""<section class="section conveyor-sec" data-no-reveal>
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">How It Flows</span>
      <h2>Voice, email, chat &amp; CRM tickets &mdash; <em>resolved</em></h2>
      <p>Multilingual operations across voice, email, chat, and CRM ticket resolutions.</p>
    </div>
  </div>
  <div class="conveyor" data-conveyor aria-hidden="true">
    <div class="cv-belt"></div>
    <div class="cv-lane in">{ins}</div>
    <div class="cv-lane out">{outs}</div>
    <div class="cv-chip"><span class="cv-wire top"></span><span class="cv-wire bottom"></span>
      <span class="cv-core"><img src="assets/img/gysta-logo-160.webp" alt="" width="160" height="160" loading="lazy"><b>GYSTA</b></span></div>
  </div>
</section>"""


DIV_IMAGES = {'bpo-solutions.html': 'bpo-operations', 'it-solutions.html': 'it-solutions', 'digital-marketing.html': 'digital-marketing',
              'transformation-academy.html': 'transformation-academy', 'gysta-moments.html': 'gysta-moments'}


def service_rows():
    """Services hub: rows that expand on hover or focus to show a photo, description and sub-service links."""
    from catalog import CATALOG
    by_page = {d['page']: d for d in CATALOG}
    rows = ''
    for i, (href, name, ic, desc) in enumerate(DIV_INFO):
        d = by_page.get(href)
        img = DIV_IMAGES.get(href)
        tags = ''.join(f'<a href="{href}#{sb["id"]}">{sb.get("short", sb["name"])}</a>' for sb in d['subs']) if d else ''
        media = pic(img, '', sizes='300px') if img else f'<span class="st-icon">{icon(ic)}</span>'
        rows += (f'<article class="srow"><a class="srow-head" href="{href}"><span class="srow-no">{i + 1:02d}</span><h3>{name}</h3>'
                 f'<span class="srow-arrow" aria-hidden="true">{icon("arrow")}</span></a>'
                 f'<div class="srow-body"><div class="srow-inner"><span class="srow-media">{media}</span>'
                 f'<div class="srow-text"><p>{desc}</p><div class="srow-tags">{tags}</div></div></div></div></article>')
    return rows


def division_stepper():
    """Services hub: pinned heading, cards that change with scroll, numbered progress (decorative order, real links)."""
    n = len(DIV_INFO)
    panels = ''
    for i, (href, name, ic, desc) in enumerate(DIV_INFO):
        img = DIV_IMAGES.get(href)
        media = pic(img, '', sizes='(max-width: 900px) 92vw, 560px') if img else f'<span class="st-icon">{icon(ic)}</span>'
        panels += (f'<a class="st-panel{" active" if i == 0 else ""}" href="{href}"><span class="st-media">{media}</span>'
                   f'<span class="st-body"><span class="st-no">{i + 1:02d} / {n:02d}</span><strong>{name}</strong>'
                   f'<span class="st-desc">{desc}</span><span class="link-arrow">Explore {name}</span></span></a>')
    return f"""<section class="stepper" data-stepper data-no-reveal style="--n:{n}">
  <div class="st-sticky">
    <div class="container st-grid">
      <div class="st-copy">
        <span class="eyebrow">Our Divisions</span>
        <h2>Six divisions, <em>one partner</em></h2>
        <p>BPO, IT, digital marketing, coaching, gifting and technical support &mdash; each division lists its services, with prices for India, the US and Europe.</p>
        <a href="contact.html" class="btn btn-outline">Not sure? Ask us</a>
      </div>
      <div class="st-stage">
        <div class="st-cards">{panels}</div>
        <div class="st-progress" aria-hidden="true"><span data-st-num>01</span><span class="st-bar"><i></i></span><span>{n:02d}</span></div>
      </div>
    </div>
  </div>
</section>"""


def what_we_offer(eyebrow, title_html, highlight_items, division, para=''):
    p = f'<p>{para}</p>' if para else ''
    return f"""<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">{eyebrow}</span>
      <h2>{title_html}</h2>
      {p}
    </div>
    {highlights(highlight_items)}
    {sub_nav(division)}
  </div>
</section>"""


def build_services():
    def card(key, img, alt, eyebrow, title, link_text='Explore division'):
        d = BY_KEY[key]
        return media_card(img, alt, eyebrow, title, division_sub_links(d), d['page'], link_text)

    cards = ''.join([
        card('bpo', 'bpo-operations', 'BPO operations centre', 'Division 1', 'Business Solutions (BPO)'),
        card('it', 'it-solutions', 'Developer workstation', 'Division 2', 'IT Solutions &amp; Development'),
        card('dm', 'digital-marketing', 'Digital marketing performance dashboard', 'Division 3', 'Digital Marketing'),
        card('academy', 'transformation-academy', 'Leadership workshop', 'Division 4', 'Transformation Academy'),
        card('moments', 'gysta-moments', 'Premium gift hampers', 'Division 5', 'Gysta Moments &amp; More'),
    ])
    sup = BY_KEY['support']
    support = f"""<article class="card">
  {ibox('monitor', True)}
  <span class="eyebrow teal">Helpdesk Support</span>
  <h3><a href="tech-support.html" style="color:inherit">Technical Support Packages</a></h3>
  {division_sub_links(sup)}
  <p class="small muted" style="margin-top:12px">One-time, 1, 2 and 3-year plans.</p>
  <div class="card-foot"><a href="tech-support.html" class="link-arrow">View packages</a></div>
</article>"""

    body = f"""
{page_hero([('services.html', 'Services')], 'Our Services', 'Comprehensive Solutions',
           'Comprehensive solutions across BPO, IT, Digital Marketing, Personal Development, and E-Commerce. Every division lists its services with prices for India, the US and Europe.')}

{division_stepper()}

<section class="section srows-sec">
  <div class="container">
    <div class="section-head"><span class="eyebrow">All Services</span><h2>Every division, <em>in detail</em></h2></div>
    <div class="srows" data-no-reveal>{service_rows()}</div>
  </div>
</section>

{cta_band('Not sure where to start?', "Tell us what you need and we'll point you to the right division.",
          [('contact.html', 'Contact Us', 'btn-primary'), ('campaigns.html', 'Acquire a Campaign', 'btn-outline')])}
"""
    return page('services.html', 'Services | Gysta Global Solutions Pvt. Ltd.',
                'BPO, IT and website development, digital marketing, Transformation Academy coaching, Gysta Moments gifting and technical support packages, with prices for India, the US and Europe.',
                'services', body)


# ---------------------------------------------------------------- BPO
def build_bpo():
    d = BY_KEY['bpo']
    body = f"""
{page_hero([('services.html', 'Services'), ('bpo-solutions.html', 'BPO Solutions')], 'Division 1 &middot; B2B', 'Business Solutions (BPO)',
           'Asset-light BPO support, 24/7 multilingual customer support and domestic sales campaigns — delivered with measurable outcomes.',
           image='bpo-operations',
           buttons=[('campaigns.html', 'Acquire a Campaign', 'btn-primary'), ('#pricing', 'Services &amp; Pricing', 'btn-outline')])}

{what_we_offer('What We Offer', 'BPO <em>Services</em>', ['Technical Support (Tier I)', 'Website Sales Process', 'Digital Marketing Sales', 'Domestic Sales Campaigns'], d,
               'Gysta Global Solutions Pvt. Ltd. is a global Business Process Outsourcing (BPO) company dedicated to delivering measurable business outcomes through deep industry expertise, a comprehensive portfolio of services, operational excellence, and an unwavering commitment to ethical business practices and sustainability.')}

{conveyor()}

{pricing_section(d, 'BPO <em>Services</em>', 'Every BPO engagement is quoted for your process, volume and region.')}

{cta_band('Run a proven campaign with full support', 'Partner with Gysta and run proven campaigns with full support — training, CRM, QA, and daily guidance.',
          [('campaigns.html', 'Acquire a Campaign', 'btn-primary'), ('contact.html?service=bpo-solutions', 'Contact Us', 'btn-outline')])}
"""
    return page('bpo-solutions.html', 'BPO Solutions | Gysta Global Solutions Pvt. Ltd.',
                'Asset-light BPO outsourcing, 24/7 multilingual customer support and domestic sales campaigns from Gysta Global Solutions.',
                'bpo-solutions.html', body)


# ---------------------------------------------------------------- IT
def build_it():
    d = BY_KEY['it']
    body = f"""
{page_hero([('services.html', 'Services'), ('it-solutions.html', 'IT Solutions')], 'Division 2 &middot; B2B', 'IT Solutions &amp; Development',
           'Website design and development, software solutions, and IT consulting &amp; maintenance for growing businesses.',
           image='it-solutions',
           buttons=[('contact.html?service=website-design-dev', 'Request a Quote', 'btn-primary'), ('#pricing', 'Services &amp; Pricing', 'btn-outline')])}

{what_we_offer('What We Offer', 'IT &amp; Digital <em>Solutions</em>', ['Website Designing', 'Website Development', 'Software Solutions', 'IT Consulting'], d)}

{pricing_section(d, 'IT Services &amp; <em>Packages</em>')}

{cta_band('Have a project in mind?', 'Share your requirements and we will prepare a tailored quote.',
          [('contact.html?service=website-design-dev', 'Request a Quote', 'btn-primary')])}
"""
    return page('it-solutions.html', 'IT Solutions &amp; Website Packages | Gysta Global Solutions Pvt. Ltd.',
                'Website design and development, software solutions, IT consulting and website packages with prices for India, the US and Europe.',
                'it-solutions.html', body)


# ---------------------------------------------------------------- Digital marketing
def build_dm():
    d = BY_KEY['dm']
    body = f"""
{page_hero([('services.html', 'Services'), ('digital-marketing.html', 'Digital Marketing')], 'Division 3 &middot; B2B', 'Digital Marketing',
           'SEO, Google &amp; Facebook PPC ads, social media marketing, and branding &amp; identity design.',
           image='digital-marketing',
           buttons=[('contact.html?service=digital-marketing', 'Book Consultation', 'btn-primary'), ('#pricing', 'Services &amp; Pricing', 'btn-outline')])}

{what_we_offer('What We Offer', 'Marketing <em>Services</em>', ['Search Engine Optimization (SEO)', 'Google &amp; Facebook PPC Ads', 'Social Media Marketing', 'Branding &amp; Identity Design'], d)}

{pricing_section(d, 'Marketing Services &amp; <em>Packages</em>')}

{cta_band('Grow your leads with Gysta', 'Book a consultation and we will recommend the right package for your market.',
          [('contact.html?service=digital-marketing', 'Book Consultation', 'btn-primary')])}
"""
    return page('digital-marketing.html', 'Digital Marketing | Gysta Global Solutions Pvt. Ltd.',
                'SEO, Google Ads, Facebook Ads, social media and branding services with packages for India, the US and Europe.',
                'digital-marketing.html', body)


# ---------------------------------------------------------------- Academy
def build_academy():
    d = BY_KEY['academy']
    body = f"""
{page_hero([('services.html', 'Services'), ('transformation-academy.html', 'Transformation Academy')], 'Division 4 &middot; B2C', 'Transformation Academy',
           'Empowering coaches, leaders, couples, and individuals to realign their energy and scale their success thresholds.',
           image='transformation-academy',
           buttons=[('#pricing', 'Programs &amp; Pricing', 'btn-primary'), ('contact.html?service=coaching-academy', 'Enroll Now', 'btn-outline')])}

<section class="section">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Programs</span>
      <h2>Programs for India &amp; <em>Global</em> Clients</h2>
    </div>
    <div class="hl-rows">
      <div><span class="pg-label">India Programs</span>{highlights(['Wealth Alignment', 'Confidence Coaching', 'Conscious Parenting', '1:1 Mentorship'])}</div>
      <div><span class="pg-label">Global Programs</span>{highlights(['Premium Coaching', 'Spiritual Alignment', 'Inner Circle Members', 'High Ticket Mentorship'])}</div>
    </div>
    {sub_nav(d)}
  </div>
</section>

<section class="photo-band" data-photo-band data-no-reveal>
  <div class="pb-media" aria-hidden="true">{pic('transformation-academy', '', sizes='100vw')}</div>
  <div class="container pb-copy">
    <span class="eyebrow">Transformation Academy</span>
    <h2 class="pb-title"><span class="pb-line"><span>Realign your energy.</span></span> <span class="pb-line"><span><em>Scale your success.</em></span></span></h2>
    <a href="#pricing" class="btn btn-primary">Programs &amp; Pricing</a>
  </div>
</section>

{pricing_section(d, 'Programs &amp; <em>Pricing</em>', 'Choose your region to see the programs and prices available to you.')}

{cta_band('Begin your transformation', 'Contact us to schedule an enrollment call for our India or Global programs.',
          [('contact.html?service=coaching-academy', 'Enroll Now', 'btn-primary')])}
"""
    return page('transformation-academy.html', 'Transformation Academy | Gysta Global Solutions Pvt. Ltd.',
                'Coaching and mentorship programs for India, US and Europe clients: wealth alignment, confidence mastery, conscious parenting and Inner Circle mentorship.',
                'transformation-academy.html', body)


# ---------------------------------------------------------------- Gysta Moments
def build_moments():
    d = BY_KEY['moments']
    body = f"""
{page_hero([('services.html', 'Services'), ('gysta-moments.html', 'Gysta Moments &amp; More')], 'Division 5 &middot; B2C', 'Gysta Moments &amp; More',
           'Customized premium gifting collections and luxury packages for grand celebrations and corporate milestones.',
           image='gysta-moments',
           buttons=[('contact.html?service=gifts-gysta-moments', 'Request Catalogue', 'btn-primary'), ('#pricing', 'Collections &amp; Pricing', 'btn-outline')])}

<section class="section-sm pill-sec">
  <div class="container"><p class="pill-text" data-pills>Providing luxury curation <span class="pill-img" style="--pos:20% 40%"><img src="assets/img/gysta-moments-640.webp" alt="" width="640" height="640" loading="lazy" decoding="async"></span> customized hampers and boutique gifting options <span class="pill-img" style="--pos:70% 30%"><img src="assets/img/gysta-moments-640.webp" alt="" width="640" height="640" loading="lazy" decoding="async"></span> for precious ceremonies <span class="pill-img" style="--pos:45% 75%"><img src="assets/img/gysta-moments-640.webp" alt="" width="640" height="640" loading="lazy" decoding="async"></span> and corporate rewards.</p></div>
</section>

{what_we_offer('Collections', 'Gifting for Every <em>Occasion</em>', ['Wedding Gifts', 'Engagement Gifts', 'Corporate Gifts', 'Customized Hampers'], d)}

{pricing_section(d, 'Collections &amp; <em>Pricing</em>')}

{cta_band('Planning a celebration or corporate event?', 'Request our catalogue for bulk and customized orders.',
          [('contact.html?service=gifts-gysta-moments', 'Request Catalogue', 'btn-primary')])}
"""
    return page('gysta-moments.html', 'Gysta Moments &amp; More | Premium Gifting | Gysta Global Solutions',
                'Wedding return gifts, corporate gift hampers and engagement gifts. Bulk orders from 100 pieces, starting from ₹200 per item.',
                'gysta-moments.html', body)


# ---------------------------------------------------------------- Tech support
def build_support():
    d = BY_KEY['support']
    disclaimer = """<div class="notice" style="margin-bottom:28px">
      <strong>IMPORTANT DISCLAIMER:</strong> Gysta Global Solutions is an independent technical support provider. We are not affiliated with, endorsed by, sponsored by, or authorized by Microsoft, Apple, Google, or any other software or hardware manufacturer. Any third-party brand names or product references are used strictly for informational context.
    </div>"""
    body = f"""
{page_hero([('services.html', 'Services'), ('tech-support.html', 'Technical Support Packages')], 'Helpdesk Support', 'Technical Support Packages',
           'Independent technical support for Windows PCs and Macs — one-time fixes or 1, 2 and 3-year plans.',
           image='it-solutions',
           buttons=[('contact.html?service=tech-support', 'Request Support', 'btn-primary'), ('#pricing', 'Plans &amp; Pricing', 'btn-outline')])}

{pricing_section(d, 'Support Plans &amp; <em>Pricing</em>', 'One-time fixes or 1, 2 and 3-year plans. Choose your region to see prices.', two_col=True, lead=disclaimer)}
"""
    return page('tech-support.html', 'Technical Support Packages | Gysta Global Solutions Pvt. Ltd.',
                'Independent Windows PC and macOS technical support packages: one-time, 1-year, 2-year and 3-year plans.',
                'tech-support.html', body)
