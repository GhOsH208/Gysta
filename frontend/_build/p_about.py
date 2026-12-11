from common import *


INTRO = """<div class="about-intro" aria-hidden="true">
  <span class="ai-bar"></span>
  <span class="ai-mark">
    <svg class="ai-ring" viewBox="0 0 120 120"><circle cx="60" cy="60" r="56" pathLength="1"/></svg>
    <img class="ai-logo" src="assets/img/gysta-logo-160.webp" alt="" width="160" height="160">
  </span>
</div>
<script>(function(){var d=document.documentElement;try{if(d.classList.contains('motion')&&!sessionStorage.getItem('gysta-intro')){d.classList.add('intro-on');sessionStorage.setItem('gysta-intro','1');}}catch(e){}})();</script>
"""


def build_about():
    milestones = [
        ('2017', 'Foundation', 'Gysta founded by Tanay Sau &amp; Sutapa Mondal with a vision to build a values-driven BPO organization.'),
        ('2018', 'Global Expansion', 'Opening overseas delivery campaigns and building robust training facilities in strategic locations.'),
        ('2020', 'Growth', 'Expanded operations to 200+ team members, serving 100+ clients across banking, sales and telecom.'),
        ('2022', 'Innovation', 'Launched IT solutions and personal development divisions, widening our global service portfolio.'),
        ('2024', 'Scale', 'Crossed 1000+ clients milestone with 500+ professionals, 99% CSAT and rebranding to Gysta Global Solutions.'),
    ]
    tl = ''.join(f'<li><span class="year">{y}</span><div><h4>{t}</h4><p>{d}</p></div></li>' for y, t, d in milestones)

    values = [
        ('shield', 'Integrity', 'Transparent, honest, and ethical in every interaction'),
        ('bulb', 'Innovation', 'Continuously evolving to stay ahead of the curve'),
        ('users', 'People First', 'Empowering every team member to reach their potential'),
        ('star', 'Excellence', 'Relentless pursuit of quality in everything we do'),
    ]
    tilts = ['-3deg', '2deg', '-2deg', '3deg']
    vals = ''.join(f'<div class="card tilt-in" style="--r:{tilts[n]};--i:{n}">{ibox(i)}<h3>{t}</h3><p>{d}</p></div>'
                   for n, (i, t, d) in enumerate(values))

    facts = [
        ('globe', 'Global Presence', 'Serving clients across 15+ countries', '-7deg', '0.10'),
        ('users', '500+ Professionals', 'Highly trained, multilingual workforce', '-2deg', '0.04'),
        ('badge', 'MSME Registered', 'Govt. of India Certified Organization', '-6deg', '0.08'),
    ]
    fact_cards = ''.join(f'<div class="tilt-card" style="--r:{r};--i:{n}" data-depth="{d}">{ibox(i, True)}<div><h3>{t}</h3><p>{x}</p></div></div>'
                         for n, (i, t, x, r, d) in enumerate(facts))

    mesh = '<div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'

    # Closing panel: division cards that slide in from both sides
    side = {'left': [('bpo-solutions.html', 'BPO Solutions', 'bpo-operations', '-13deg', '1.4'),
                     ('it-solutions.html', 'IT Solutions', 'it-solutions', '-5deg', '1'),
                     ('digital-marketing.html', 'Digital Marketing', 'digital-marketing', '-10deg', '1.2')],
            'right': [('transformation-academy.html', 'Transformation Academy', 'transformation-academy', '9deg', '1.3'),
                      ('gysta-moments.html', 'Gysta Moments &amp; More', 'gysta-moments', '4deg', '1')]}
    def fcards(where):
        return ''.join(f'<a class="fcard" href="{h}" style="--r:{r};--k:{k}">{pic(img, "", sizes="240px")}<span>{name}</span></a>'
                       for h, name, img, r, k in side[where])

    body = f"""
<div class="stack" data-stack>
<section class="about-hero stack-pin" data-no-reveal>
  {mesh}
  <div class="ah-inner" data-cover>
    <figure class="ah-person left" style="--d:.25">{pic('sutapa-mondal', '', sizes='(max-width: 900px) 46vw, 30vw', eager=True)}
      <figcaption>Sutapa Mondal<small>Founder &amp; Director</small></figcaption></figure>
    <figure class="ah-person right" style="--d:.35">{pic('tanay-sau', '', sizes='(max-width: 900px) 46vw, 30vw', eager=True)}
      <figcaption>Tanay Sau<small>Founder &amp; Director</small></figcaption></figure>
    <div class="container ah-copy">
      <nav class="breadcrumb ah-fade" style="--d:0" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span>About Us</nav>
      <span class="eyebrow ah-fade" style="--d:.05">Who We Are</span>
      <h1 class="ah-title"><span class="ah-line" style="--d:.1">Built on values.</span> <span class="ah-line" style="--d:.24">Driven by integrity.</span> <span class="ah-line" style="--d:.38"><em class="hl-sweep">Committed to excellence.</em></span></h1>
      <p class="ah-intro ah-fade" style="--d:.55">Discover the story, values, and vision behind one of India&rsquo;s most trusted BPO &amp; business solutions partners.</p>
      <div class="btn-row ah-fade" style="--d:.68"><a href="#our-story" class="btn btn-primary">Our Story</a><a href="directors.html" class="btn btn-outline">Meet Our Directors</a></div>
    </div>
    <span class="ah-fade ah-badge" style="--d:.9">{scroll_badge('#intro')}</span>
  </div>
</section>

<section class="about-panel stack-over" id="intro" data-no-reveal>
  <div class="container">
    <div class="ap-split">
      <h2 class="ap-lead">A values-driven <em>BPO &amp; business solutions</em> partner.</h2>
      <figure class="ap-quote">
        <blockquote>&ldquo;True success is measured not by what we achieve alone, but by the opportunities we create for others.&rdquo;</blockquote>
        <cite>Tanay Sau &middot; Founder &amp; Director</cite>
      </figure>
    </div>
    <p class="scrub-text" data-scrub>We strive to be the bridge between businesses and their customers, ensuring every interaction reflects the highest standards of professionalism, empathy, and efficiency.</p>
  </div>
</section>
</div>

<section class="section alt story-show" id="our-story">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Our Story</span>
      <h2>Building Excellence Since Day One</h2>
    </div>
    <div class="show-grid">
      <div class="show-text">
        {ibox('globe', True)}
        <h3>Who we are</h3>
        <p>Gysta Global Solutions Pvt. Ltd. is a global Business Process Outsourcing (BPO) company dedicated to delivering measurable business outcomes through deep industry expertise, a comprehensive portfolio of services, operational excellence, and an unwavering commitment to ethical business practices and sustainability.</p>
        <p>We remain agile, cost-efficient, and highly responsive to the evolving needs of our clients. Founded by visionary leaders Tanay Sau and Sutapa Mondal, Gysta was built with one basic idea &mdash; to create a BPO organization deeply committed to Values, integrity, and excellence.</p>
      </div>
      <div class="show-visual" data-no-reveal>
        <span class="show-disc" data-depth="0.06" aria-hidden="true"></span>
        <div class="show-photo" data-depth="-0.04">{pic('bpo-operations', 'Gysta operations centre', sizes='(max-width: 900px) 70vw, 360px')}</div>
      </div>
      <div class="show-cards" data-no-reveal>{fact_cards}</div>
    </div>
    <div class="show-more">
      <p>As an asset-light organization, Gysta leverages technology, talent, strategic partnerships, and scalable business models rather than heavy capital-intensive infrastructure. This enables us to remain agile, cost-efficient, and highly responsive to the evolving needs of our clients while maintaining world-class service standards.</p>
      <p>Today, we proudly serve 1000+ clients across 15+ industries with a team of 500+ dedicated professionals, maintaining a 99% client satisfaction score while fostering a culture of innovation, integrity, and continuous improvement.</p>
    </div>
  </div>
</section>

<div class="stack" data-stack>
<section class="founders-band stack-pin" data-no-reveal>
  {mesh}
  <div class="fb-inner" data-cover>
    <div class="container fb-grid">
      <div class="fb-people">
        <figure class="fb-face" style="--r:-4deg"><img src="assets/img/sutapa-mondal-face.webp" alt="Sutapa Mondal" width="200" height="200" loading="lazy" decoding="async"><figcaption>Sutapa Mondal</figcaption></figure>
        <figure class="fb-face" style="--r:4deg"><img src="assets/img/tanay-sau-face.webp" alt="Tanay Sau" width="200" height="200" loading="lazy" decoding="async"><figcaption>Tanay Sau</figcaption></figure>
        <p class="fb-caption">Founders &amp; Directors, Gysta Global Solutions Pvt. Ltd.</p>
      </div>
      <div class="fb-copy">
        <span class="eyebrow">Leadership</span>
        <h2>Guided by our founders. <span>Tanay Sau &amp; Sutapa Mondal.</span></h2>
        <p>Tanay Sau &amp; Sutapa Mondal jointly founded Gysta Global Solutions Pvt. Ltd. with one basic idea &mdash; to build a BPO and multi-disciplinary organization deeply committed to Values.</p>
        <figure class="fb-quote">
          <blockquote>&ldquo;I am someone who honours my past, celebrates my present and imagines my future.&rdquo;</blockquote>
          <cite>Sutapa Mondal (Sau)</cite>
        </figure>
        <a href="directors.html" class="btn btn-primary">Meet Our Directors</a>
      </div>
    </div>
  </div>
</section>

<section class="section stack-over foundation" id="foundation">
  <div class="container">
    <div class="section-head center" data-no-reveal>
      <span class="eyebrow">Our Foundation</span>
      <h2 class="scrub-lines" data-scrub-lines><span>Our mission,</span> <span>our vision</span> <span>&amp; our philosophy.</span></h2>
    </div>
    <div class="grid grid-3">
      <article class="card">
        {ibox('target')}
        <h3>Our Mission</h3>
        <p>Our mission is to deliver superior, measurable business value to our clients through quality-driven outsourcing solutions. We are dedicated to continuous improvement, process excellence, and fostering long-term partnerships that create mutual success.</p>
        <p>We strive to be the bridge between businesses and their customers, ensuring every interaction reflects the highest standards of professionalism, empathy, and efficiency.</p>
        <p style="color:var(--ink);font-weight:600;margin-bottom:6px">We are guided by our values:</p>
        <div class="pill-list"><span>Intensity to Win</span><span>Act with Sensitivity</span><span>Unyielding Integrity</span></div>
      </article>
      <article class="card">
        {ibox('globe')}
        <h3>Our Vision</h3>
        <p class="subhead">The Spirit of Never Letting Go.</p>
        <p>Our vision is to be the most trusted and innovative BPO partner globally. We aspire to set new benchmarks in customer experience excellence, build a culture of empowerment and innovation, and create lasting value for all stakeholders.</p>
        <div class="pill-list"><span>Make Customers Successful</span><span>Team, Innovate, Excel</span><span>Grow &amp; Transform</span></div>
      </article>
      <article class="card">
        {ibox('heart')}
        <h3>Our Philosophy</h3>
        <p class="subhead">The Philosophy to Always Be the Best.</p>
        <p>Respect for the individual. Thoughtful and responsible behaviour towards every individual is the cornerstone of everything we do. We believe in the power of people &mdash; their potential, creativity, and commitment to excellence.</p>
        <p>We foster an environment where innovation flourishes, every team member is empowered to contribute their best, and client success is our ultimate measure of achievement.</p>
        <div class="pill-list"><span>Respect for the Individual</span><span>Highest Ethical Standards</span><span>Innovation &amp; Empowerment</span><span>Client Success First</span></div>
      </article>
    </div>
  </div>
</section>
</div>

<section class="section alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Our Journey</span>
      <h2>Milestones That Define Us</h2>
    </div>
    <ol class="timeline tl-draw" data-timeline data-no-reveal>{tl}</ol>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">What Drives Us</span>
      <h2>Our Core Values</h2>
    </div>
    <div class="grid grid-4 values-tilt" data-no-reveal>{vals}</div>
  </div>
</section>

<section class="finale" data-finale data-no-reveal>
  {mesh}
  <div class="finale-cards left">{fcards('left')}</div>
  <div class="finale-copy">
    <img class="finale-logo" src="assets/img/gysta-logo-160.webp" alt="" width="160" height="160" loading="lazy">
    <span class="eyebrow">Get Started Today</span>
    <h2>Join the <em>Gysta Family</em></h2>
    <p>Partner with us and experience the difference that values-driven outsourcing makes.</p>
    <div class="btn-row"><a href="contact.html" class="btn btn-primary">Get in Touch</a><a href="directors.html" class="btn btn-outline">Meet Our Directors</a></div>
  </div>
  <div class="finale-cards right">{fcards('right')}</div>
</section>
"""
    return page('about.html', 'About Us | Gysta Global Solutions Pvt. Ltd.',
                'The story, values, mission and vision behind Gysta Global Solutions Pvt. Ltd., a values-driven BPO and business solutions partner.',
                'about', body, pre_body=INTRO)


def build_directors():
    body = f'''
{page_hero([('about.html', 'About'), ('directors.html', 'Leadership')], 'Leadership', 'Meet Our Directors',
           'The visionary leaders who built Gysta Global Solutions into a globally trusted BPO &amp; business solutions partner.')}

<section class="section">
  <div class="container split">
    <div class="grid" style="gap:16px">
      <div class="card leader"><img class="avatar avatar-photo" src="assets/img/tanay-sau-face.webp" alt="" width="200" height="200" loading="lazy" decoding="async"><div><h3>Tanay Sau</h3><p>Founder &amp; Director</p></div></div>
      <div class="card leader"><img class="avatar avatar-photo" src="assets/img/sutapa-mondal-face.webp" alt="" width="200" height="200" loading="lazy" decoding="async"><div><h3>Sutapa Mondal</h3><p>Founder &amp; Director</p></div></div>
    </div>
    <div>
      <span class="eyebrow">Leadership</span>
      <h2>Our Founders</h2>
      <p>Tanay Sau &amp; Sutapa Mondal jointly founded Gysta Global Solutions Pvt. Ltd. with one basic idea — to build a BPO and multi-disciplinary organization deeply committed to Values.</p>
      <p>They envisioned creating a company where excellence isn&rsquo;t just a goal but a way of life. With combined expertise spanning business process management, operations excellence, digital technology, coaching, and client relationship building, they have transformed Gysta into a trusted global solutions partner.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Individual Profiles</span>
      <h2>Leadership Profiles</h2>
    </div>
    <div class="profile-list">
      <article class="card profile-card">
        <div class="profile-photo">{pic('tanay-sau', 'Tanay Sau, Founder and Director of Gysta Global Solutions', sizes='(max-width: 900px) 92vw, 440px')}</div>
        <div class="profile-body">
        <div class="leader" style="margin-bottom:22px"><div><h3>Tanay Sau</h3><p>Founder &amp; Director</p></div></div>
        <p>Tanay Sau brings over a decade of experience in business process outsourcing and operations management. His strategic vision has been instrumental in positioning Gysta as a leader in BPO and IT digital services.</p>
        <p>With deep expertise in customer experience optimization, technology integration, and operational excellence, Tanay drives the company's innovation agenda and ensures every client receives world-class service delivery.</p>
        <h4 style="margin-top:8px">Areas of Expertise</h4>
        {checklist(['Business Strategy &amp; Growth', 'Operations Excellence', 'Technology &amp; AI Integration', 'Client Relationship Management'], compact=True)}
        <blockquote>&ldquo;True success is measured not by what we achieve alone, but by the opportunities we create for others.&rdquo;<cite>— Tanay Sau</cite></blockquote>
        </div>
      </article>
      <article class="card profile-card reverse">
        <div class="profile-photo">{pic('sutapa-mondal', 'Sutapa Mondal, Founder and Director of Gysta Global Solutions', sizes='(max-width: 900px) 92vw, 440px')}</div>
        <div class="profile-body">
        <div class="leader" style="margin-bottom:22px"><div><h3>Sutapa Mondal</h3><p>Founder &amp; Director</p></div></div>
        <p>Sutapa Mondal is a seasoned professional with extensive experience in people management, quality assurance, and organizational development. Her leadership style emphasizes empowerment, inclusivity, and continuous learning.</p>
        <p>Sutapa's dedication to building a values-driven culture has earned Gysta recognition as one of the best workplaces in the business, with industry-leading employee retention rates and satisfaction scores.</p>
        <h4 style="margin-top:8px">Areas of Expertise</h4>
        {checklist(['People &amp; Culture', 'Quality Assurance &amp; Compliance', 'Organizational Development', 'Training &amp; Knowledge Management'], compact=True)}
        <blockquote>&ldquo;I am someone who honours my past, celebrates my present and imagines my future. As a capable leader who has a long track record of driving operational efficiency.&rdquo;<cite>— Sutapa Mondal</cite></blockquote>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Our Approach</span>
      <h2>Leadership Philosophy</h2>
    </div>
    <ol class="glow-steps" data-glow-steps data-no-reveal>
      <li>{ibox('shield')}<div><h3>Values-Driven Culture</h3><p>Every decision is rooted in our core values of integrity, respect, and excellence. We believe that a strong ethical foundation creates lasting business success.</p></div></li>
      <li>{ibox('users')}<div><h3>People Empowerment</h3><p>We invest heavily in our team's growth. From continuous training to leadership development, we ensure every team member reaches their full potential.</p></div></li>
      <li>{ibox('bulb')}<div><h3>Innovation First</h3><p>We embrace cutting-edge technology and innovative processes to stay ahead. Our leaders champion a culture where creative solutions to complex challenges are celebrated.</p></div></li>
    </ol>
  </div>
</section>

{cta_band('Connect With Our Leaders', 'Schedule a meeting with our founders to discuss how Gysta can transform your business.',
          [('contact.html', 'Schedule a Meeting', 'btn-primary')])}
'''
    return page('directors.html', 'Leadership | Gysta Global Solutions Pvt. Ltd.',
                'Meet Tanay Sau and Sutapa Mondal, the founders and directors of Gysta Global Solutions Pvt. Ltd.',
                'directors', body)
