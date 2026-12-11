from common import *

TESTIMONIALS = [
    ('Clients', "Gysta transformed our customer support operations. Their team's professionalism and dedication to quality have made them an invaluable partner.", 'Rajesh Kumar', 'CEO', 'TechVista Solutions'),
    ('Clients', 'The BFSI outsourcing services from Gysta have significantly reduced our operational costs while maintaining strict regulatory compliance.', 'Priya Sharma', 'COO', 'FinServe Global'),
    ('Business Owners', 'Their website optimization and digital marketing strategy doubled our conversion rate in three months. The IT support is top-notch.', 'Michael Chen', 'CTO', 'CloudNine Inc.'),
    ('Business Owners', 'Gysta scaled our back-office operations in under 48 hours during our peak season. Their flexibility and quality are unmatched in the industry.', 'Amanda Torres', 'VP Operations', 'DataPrime'),
    ('Call Centres', "Acquiring Gysta's domestic sales and technical support campaigns allowed us to double our center's size. Their CRM onboarding and daily QA feedback are incredible.", 'Vivek Patel', 'Director', 'V-Connect Call Center'),
    ('Call Centres', 'As a BPO partner, the ready-to-run campaigns and training modules supplied by Gysta saved us months of client acquisition overhead.', 'Sarah Jenkins', 'Operations Head', 'Global Dial Group'),
    ('Students', 'The Inner Circle Mentorship at the Transformation Academy completely realigned my business vision. I went from struggling to aligning with high-ticket clients.', 'Rahul Sen', 'Business Owner &amp; Academy Graduate', ''),
    ('Students', 'Conscious Parenting coaching gave me practical strategies to help my children succeed academically while controlling screen time. Life-changing.', 'Emily Watson', 'Global Program Member', ''),
]


def testimonials_html():
    panels, tabs = '', ''
    for i, (cat, text, name, role, org) in enumerate(TESTIMONIALS):
        who = f'{role}, {org}' if org else role
        panels += f'''<figure class="quote-panel{' is-active' if i == 0 else ''}" id="q{i}" aria-hidden="{'false' if i == 0 else 'true'}">
  <blockquote>{text}</blockquote>
  <figcaption class="who"><strong>{name}</strong> &nbsp;·&nbsp; {who}</figcaption>
</figure>'''
        tabs += (f'<button type="button" class="quote-tab{" active" if i == 0 else ""}" data-target="q{i}" '
                 f'aria-pressed="{"true" if i == 0 else "false"}">{name}<small>{cat}</small></button>')
    return f'''<div class="quote-stage"><div class="quote-mark" aria-hidden="true">&ldquo;</div>{panels}</div>
<div class="quote-tabs" data-quote-tabs>{tabs}</div>'''


def dcard(num, tag, tag_cls, title, href, img, alt, inner, foot):
    return f'''<article class="dcard">
  <a class="dcard-media" href="{href}" aria-label="{title}">
    {pic(img, alt, sizes="(max-width: 640px) 100vw, (max-width: 1080px) 50vw, 400px")}
    <span class="tag {tag_cls}">{tag}</span><span class="num">{num}</span>
  </a>
  <div class="dcard-body">
    <h3>{title}</h3>
    {inner}
    <div class="dcard-foot">{foot}</div>
  </div>
</article>'''


def dots(items):
    return '<ul class="dot-list">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def build():
    support_card = f'''<article class="dcard">
  <a class="dcard-plan" href="tech-support.html" aria-label="Technical Support Packages">
    <span class="tag gold">Helpdesk</span>
    <div class="rows">
      <div class="row"><span>One-Time</span><strong>$59</strong></div>
      <div class="row"><span>1 Year</span><strong>$199</strong></div>
      <div class="row"><span>2 Years</span><strong>$399</strong></div>
      <div class="row"><span>3 Years</span><strong>$499</strong></div>
    </div>
  </a>
  <div class="dcard-body">
    <h3>Technical Support</h3>
    {dots(['Windows PC Support', 'macOS Support', 'One-time, 1, 2 &amp; 3-year plans', 'Independent support provider'])}
    <div class="dcard-foot"><a href="tech-support.html" class="link-arrow">View packages</a></div>
  </div>
</article>'''

    cards = ''.join([
        dcard('01', 'B2B', '', 'BPO Solutions', 'bpo-solutions.html', 'bpo-operations', 'Gysta BPO operations floor',
              dots(['Technical Support (Tier I)', 'Website Sales Process', 'Digital Marketing Sales', 'Domestic Sales Campaigns']),
              '<a href="campaigns.html" class="link-arrow">Acquire a Campaign</a>'),
        dcard('02', 'B2B', '', 'IT &amp; Digital Solutions', 'it-solutions.html', 'it-solutions', 'Developer workstation',
              dots(['Website Designing', 'Website Development', 'Software Solutions', 'IT Consulting']),
              '<a href="contact.html?service=website-design-dev" class="link-arrow">Request a Quote</a>'),
        dcard('03', 'B2B', '', 'Digital Marketing', 'digital-marketing.html', 'digital-marketing', 'Marketing performance dashboard',
              dots(['Search Engine Optimization (SEO)', 'Google &amp; Facebook PPC Ads', 'Social Media Marketing', 'Branding &amp; Identity Design']),
              '<a href="contact.html?service=digital-marketing" class="link-arrow">Book Consultation</a>'),
        dcard('04', 'B2C', 'teal', 'Transformation Academy', 'transformation-academy.html', 'transformation-academy', 'Coach presenting at a workshop',
              dots(['Wealth Alignment', 'Confidence Coaching', 'Conscious Parenting', '1:1 &amp; Inner Circle Mentorship']),
              '<a href="transformation-academy.html#pricing" class="link-arrow">Programs &amp; pricing</a>'),
        dcard('05', 'B2C', 'teal', 'Gysta Moments &amp; More', 'gysta-moments.html', 'gysta-moments', 'Premium gift hampers',
              dots(['Wedding Gifts', 'Engagement Gifts', 'Corporate Gifts', 'Customized Hampers']),
              '<a href="gysta-moments.html" class="link-arrow">Shop Now</a>'),
    ]) + support_card

    audiences = [
        ('briefcase', 'Business Owner', 'We help you with BPO outsourcing, custom high-performance websites, and digital marketing setups.', 'contact.html', 'Grow My Business'),
        ('headset', 'Call Centre', 'We supply ready outbound/inbound campaigns, advanced agents training, CRMs, QA templates, and live support.', 'campaigns.html', 'Acquire Campaign'),
        ('user', 'Individual', 'Jumpstart your journey with our personal transformation programs, mentorships, and energy alignment checks.', 'transformation-academy.html', 'Join Now'),
        ('heart', 'Couples &amp; Families', 'Discover premium wedding and celebratory gift hampers, parental consulting, and household Vastu/astrology coaching.', 'gysta-moments.html', 'Explore'),
    ]
    aud_html = ''.join(f'''<article class="card acard">
  <span class="no">0{n}</span>
  {ibox(i, n % 2 == 0)}
  <h3>{t}</h3>
  <p>{d}</p>
  <div class="card-foot"><a href="{h}" class="link-arrow">{c}</a></div>
</article>''' for n, (i, t, d, h, c) in enumerate(audiences, 1))

    why = [
        ('layers', 'Multiple Industries', 'Providing versatile solutions across Healthcare, E-Commerce, Retail, BFSI, and Coaching.'),
        ('users', 'Experienced Team', 'Led by seasoned managers and visionaries Tanay Sau and Sutapa Mondal.'),
        ('settings', 'End-to-End Support', 'Comprehensive discovery, setup, training, daily CRM analytics, and operational support.'),
        ('globe', 'Global Presence', 'Leveraging global operational resources and delivering overseas campaigns.'),
        ('target', 'Customized Solutions', 'Tailored setups, customized packages, and bespoke services for unique requirements.'),
        ('trend', 'Scalable Operations', 'Agile framework allowing quick resource scaling from 10 to hundreds of seats easily.'),
    ]
    why_html = ''.join(f'<div class="feature-item"><div class="ic">{icon(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)

    industries = ['Healthcare', 'E-commerce', 'Coaching', 'Real Estate', 'Education', 'Retail', 'Technology', 'Finance']
    ind = ''.join(f'<li>{i}</li>' for i in industries)

    hub_nodes = [(12, 20), (12, 50), (12, 80), (88, 20), (88, 50), (88, 80)]
    hub_paths = ''.join(f'<path d="M500 180 C {400 if x < 50 else 600} 180, {300 if x < 50 else 700} {y * 3.6:.0f}, {x * 10 + (90 if x < 50 else -90)} {y * 3.6:.0f}" pathLength="1" style="--i:{n}"/>'
                        for n, (x, y) in enumerate(hub_nodes))
    hub_items = ''.join(f'<span class="hub-node{" r" if x > 50 else ""}" style="left:{x}%;top:{y}%;--i:{n}">{icon(ic)}<b>{name}</b></span>'
                        for n, ((x, y), (href, name, ic, desc)) in enumerate(zip(hub_nodes, DIV_INFO)))
    hub = (f'<div class="hub" data-hub aria-hidden="true"><svg class="hub-lines" viewBox="0 0 1000 360" preserveAspectRatio="none">{hub_paths}</svg>'
           f'<span class="hub-core"><img src="assets/img/gysta-logo-160.webp" alt="" width="160" height="160" loading="lazy"><b>Gysta</b></span>{hub_items}</div>')

    body = f'''
<section class="hero glow">
  <div class="hero-floor" aria-hidden="true"><div class="hf-plane"><i style="--x:3;--y:1;--t:0s"></i><i style="--x:9;--y:2;--t:1.6s"></i><i style="--x:15;--y:1;--t:3.1s"></i><i style="--x:6;--y:3;--t:2.3s"></i><i style="--x:12;--y:4;--t:0.8s"></i><i style="--x:18;--y:3;--t:3.8s"></i><i style="--x:21;--y:1;--t:1.1s"></i><i style="--x:1;--y:4;--t:4.4s"></i><i style="--x:16;--y:5;--t:2.7s"></i></div></div>
  <div class="container hero-grid">
    <div>
      <span class="eyebrow teal">BPO Services Worldwide</span>
      <h1>Creating Global Opportunities for <em class="hl-sweep">Individuals &amp; Businesses</em></h1>
      <p class="tagline">Your Growth Partner in BPO, IT, Digital Transformation &amp; Business Solutions</p>
      <p class="desc">From outsourcing campaigns to digital services, coaching programs, e-commerce solutions, and technology — we help businesses and individuals grow worldwide.</p>
      <div class="btn-row">
        <a href="campaigns.html" class="btn btn-primary">Acquire a Campaign</a>
        <a href="services.html" class="btn btn-outline">Explore Our Services</a>
      </div>
      <div class="hero-links">
        <a href="{WHATSAPP}" class="btn-wa" target="_blank" rel="noopener noreferrer">{WA_SVG}<span>Chat on WhatsApp</span></a>
        <a href="campaigns.html#partnership-form" class="link-arrow">Become Our Partner</a>
        <a href="contact.html" class="link-arrow">Contact Us</a>
      </div>
    </div>
    <div class="hero-visual">
      <div class="frame" data-parallax="0.05">{pic('bpo-operations', 'Gysta customer support operations floor', sizes='(max-width: 1080px) 90vw, 520px', eager=True)}</div>
      <div class="float f1" data-parallax="-0.04"><span class="ic">{icon('shield')}</span><div><strong>MSME Registered</strong><span>Govt. of India Certified Organization</span></div></div>
      <div class="float f2" data-parallax="-0.09"><span class="big" data-count>99%</span><span>Client satisfaction rate</span></div>
      <div class="float f3" data-parallax="-0.13"><span class="big" data-count>500+</span><span>Dedicated professionals</span></div>
    </div>
  </div>
</section>

<section class="industry-band" id="industries" aria-label="Industries we serve">
  <div class="container">
    <span class="label">Industries We Serve</span>
    <div class="marquee">
      <div class="marquee-track">
        <ul>{ind}</ul>
        <ul class="marquee-dup" aria-hidden="true">{ind}</ul>
      </div>
    </div>
  </div>
</section>

<section class="section" id="about">
  <div class="container split split-7-5 top">
    <div>
      <span class="eyebrow">About Us</span>
      <h2>Who Is <em>Gysta?</em></h2>
      <p class="lead" data-scrub>Gysta Global Solutions is a diversified business solutions company specializing in BPO outsourcing, IT services, Digital Marketing, E-Commerce, Business Consulting, and Personal Transformation Programs.</p>
      <p>Our mission is to build long-term partnerships with businesses, entrepreneurs, and individuals by delivering scalable solutions that create measurable growth.</p>
      <ul class="hl-grid">
        <li>{icon('check')}<span>Global BPO company focused on <strong>measurable business outcomes</strong></span></li>
        <li>{icon('check')}<span><strong>Asset-light</strong> — technology, talent and strategic partnerships</span></li>
        <li>{icon('check')}<span>Agile, cost-efficient and <strong>responsive</strong> to evolving needs</span></li>
        <li>{icon('check')}<span>Founded by <strong>Tanay Sau</strong> &amp; <strong>Sutapa Mondal</strong> on values, integrity and excellence</span></li>
      </ul>
      <div class="btn-row" style="margin-top:28px"><a href="about.html" class="btn btn-outline">More about Gysta</a><a href="directors.html" class="link-arrow" style="margin-left:10px">Meet the founders</a></div>
    </div>
    <aside class="overview-panel">
      <h3>Company Overview</h3>
      <div class="ov-grid">
        <div><div class="num" data-count>500+</div><strong>Professionals</strong><span>Dedicated subject matter experts</span></div>
        <div><div class="num" data-count>1,000+</div><strong>Happy Clients</strong><span>Across 15+ varied global industries</span></div>
        <div><div class="num" data-count>99%</div><strong>Client Satisfaction Rate</strong></div>
        <div><div class="num" data-count>15+</div><strong>Industries</strong><span>Including Healthcare, E-Commerce, Retail &amp; BFSI</span></div>
      </div>
      <div class="ov-badge">{ibox('badge', True)}<div><strong>MSME Registered</strong><br><span class="muted small">Govt. of India Certified Organization</span></div></div>
    </aside>
  </div>
</section>

<section class="section alt" id="divisions">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Our Core Scope</span>
      <h2>Our Business <em>Divisions</em></h2>
      <p>Delivering multi-disciplinary excellence across outsourcing, technology, training, and retail.</p>
    </div>
    {hub}
    <div class="div-grid">{cards}</div>
  </div>
</section>

<section class="section" id="how-we-work">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">End-to-End Support</span>
      <h2>How We <em>Work</em></h2>
      <p>Comprehensive discovery, setup, training, daily CRM analytics, and operational support.</p>
    </div>
    <ol class="process">
      <li style="--n:1"><span class="step-no">1</span><h3>Discovery</h3><p>Understanding your goals, industry and requirements.</p></li>
      <li style="--n:2"><span class="step-no">2</span><h3>Setup</h3><p>Tailored setups, customized packages and bespoke services.</p></li>
      <li style="--n:3"><span class="step-no">3</span><h3>Training</h3><p>Complete webinars, pitch recordings and coaching.</p></li>
      <li style="--n:4"><span class="step-no">4</span><h3>Daily CRM Analytics</h3><p>Integrated dashboards, lead metrics and daily QA feedback.</p></li>
      <li style="--n:5"><span class="step-no">5</span><h3>Operational Support</h3><p>Dedicated manager access and ongoing expert guidance.</p></li>
    </ol>
  </div>
</section>

<section class="section alt" id="solutions-selector">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Customized Audiences</span>
      <h2>I&rsquo;m a&hellip;</h2>
      <p>Select who you are to discover how Gysta aligns with your specific growth objectives.</p>
    </div>
    <div class="grid grid-4">{aud_html}</div>
  </div>
</section>

<section class="section deep glow" id="why-choose-gysta">
  <div class="ghost-word" data-drift aria-hidden="true">Core Strengths</div>
  <div class="container why-grid">
    <div>
      <span class="eyebrow">Core Strengths</span>
      <h2>Why Choose <em>Gysta</em></h2>
      <p class="lead">We leverage technology, robust processes, and a global team of experts to deliver customized strategies. We build scalable structures that ensure sustainable long-term success.</p>
      <div class="gold-stats">
        <div><div class="num" data-count>48 hrs</div><div class="label">to scale operations up or down</div></div>
        <div><div class="num" data-count>10+</div><div class="label">languages supported by our multilingual team</div></div>
        <div><div class="num">24/7</div><div class="label">BPO operations, depending on the engagement</div></div>
        <div><div class="num">10–100+</div><div class="label">seats supported for campaign partners</div></div>
      </div>
    </div>
    <div class="feature-list">{why_html}</div>
  </div>
</section>

<section class="section alt" id="testimonials">
  <div class="container">
    <div class="section-head center" style="margin-bottom:36px">
      <span class="eyebrow">Testimonials</span>
      <h2>What Our Clients <em>Say</em></h2>
    </div>
    {testimonials_html()}
  </div>
</section>

<section class="big-marquee" data-big-marquee aria-hidden="true"><div class="bm-track"><div class="bm-run"><span>BPO Solutions</span><i>&#10022;</i><span>IT Solutions</span><i>&#10022;</i><span>Digital Marketing</span><i>&#10022;</i><span>Transformation Academy</span><i>&#10022;</i><span>Gysta Moments &amp; More</span><i>&#10022;</i><span>Technical Support</span><i>&#10022;</i></div><div class="bm-run"><span>BPO Solutions</span><i>&#10022;</i><span>IT Solutions</span><i>&#10022;</i><span>Digital Marketing</span><i>&#10022;</i><span>Transformation Academy</span><i>&#10022;</i><span>Gysta Moments &amp; More</span><i>&#10022;</i><span>Technical Support</span><i>&#10022;</i></div></div></section>

{cta_band('Ready to Transform Your Business?',
          "Let's discuss how Gysta can help you achieve operational excellence, digital transformation, and drive measurable growth.",
          [('campaigns.html', 'Acquire a Campaign', 'btn-primary'), ('services.html', 'Explore Services', 'btn-outline')])}
'''
    return page('index.html',
                'Gysta Global Solutions Pvt. Ltd. | BPO, IT, Marketing &amp; Business Solutions',
                'Gysta Global Solutions Pvt. Ltd. is a global Business Process Outsourcing (BPO) company offering customer support, technical helpdesk, IT design &amp; development, digital marketing, coaching, and e-commerce gifts.',
                'home', body)
