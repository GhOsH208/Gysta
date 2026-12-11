"""
Gysta price catalogue: every division, its sub-categories and their prices by region.

Edit prices HERE and rebuild (python _build/build.py); every page, menu and pay button
updates from this file.

Regions:  'in' = India   'us' = United States   'eu' = Europe (incl. UK)
Prices are written exactly as published, in any currency: ₹, $, £ or €.
Europe currently uses the UK (£) prices where the original price list had them,
otherwise the international ($) price.

Each item's `price` maps a region to:
  - a price string shown as-is, e.g. '₹57,999', '$699', '£40', '$200 – $250', 'From ₹200 / item'
  - None   -> shown as "Price on request" with a "Get a quote" button
  - '-'    -> item is not offered in that region (hidden there)
Every item gets a Pay button. Fixed prices ('₹57,999', '$699', '£40') prefill the amount
and currency in the payment window; ranges and "from" prices open it without an amount.
"""

REGIONS = [
    ('in', 'India', '₹'),
    ('us', 'US', '$'),
    ('eu', 'Europe', ''),   # prices shown as given: £ (UK) where listed, otherwise the international $ price
]

# Largest single UPI payment the "Pay via UPI" buttons are offered for (usual UPI limit).
UPI_MAX = 100000  # usual single-payment UPI limit (the payment window warns above this)


def P(india=None, us=None, eu=None):
    return {'in': india, 'us': us, 'eu': eu}


CATALOG = [
    # ------------------------------------------------------------------ BPO
    {
        'key': 'bpo', 'page': 'bpo-solutions.html', 'name': 'BPO Solutions', 'icon': 'headset',
        'service': 'bpo-solutions',
        'pricing_note': 'BPO engagements are priced per process, volume and region. Share your requirement for a tailored quote.',
        'subs': [
            {'id': 'bpo-outsourcing', 'name': 'BPO Outsourcing', 'icon': 'briefcase',
             'desc': 'Empower your operations with our asset-light BPO support setup, reducing overheads while keeping service quality high.',
             'items': []},
            {'id': 'customer-support', 'name': 'Customer Support', 'icon': 'headset',
             'desc': '24/7 client relations management. Multilingual operations across voice, email, chat, and CRM ticket resolutions.',
             'items': []},
            {'id': 'domestic-sales', 'name': 'Domestic Sales Campaigns', 'icon': 'phone',
             'desc': 'Comprehensive calling lists, customer profiling, lead nurturing, and daily conversion tracking reports.',
             'items': []},
        ],
    },

    # ------------------------------------------------------------------ IT
    {
        'key': 'it', 'page': 'it-solutions.html', 'name': 'IT Solutions', 'icon': 'code',
        'service': 'website-design-dev',
        'subs': [
            {'id': 'website-development', 'name': 'Website Design &amp; Development', 'icon': 'code',
             'desc': 'Stunning UI/UX with responsive framework. Built for swift load times, robust SEO foundation, and optimized conversion pathways.',
             'layout': 'cards',
             'items': [
                 {'name': 'Starter Website', 'price': P('₹57,999', '$699', '$699'),
                  'features': ['5 Custom Pages', 'Standard UX Layout', 'Responsive Mobile Design', 'Contact Form Integration']},
                 {'name': 'Business Website', 'price': P('₹1,24,999', '$1,499', '$1,499'),
                  'features': ['Up to 10 Pages', 'Custom Premium Theme', 'Lead Generation Features', 'Basic SEO Setup']},
                 {'name': 'Professional Website', 'price': P('₹2,49,999', '$2,999', '$2,999'), 'featured': True,
                  'features': ['Unlimited Custom Pages', 'Tailored Premium UI Design', 'Smooth Interactive Elements',
                               'Advanced SEO &amp; Speed Hookup', '1st Year Domain &amp; Hosting']},
                 {'name': 'Ecommerce Website', 'price': P('₹4,15,999', '$4,999', '$4,999'),
                  'features': ['Online Store &amp; Checkout', 'Secure Payment Gateways', 'Inventory Dashboard', 'Invoices &amp; Coupon Codes']},
                 {'name': 'Custom Portal', 'price': P('₹6,24,999+', '$7,500+', '$7,500+'),
                  'features': ['Custom Web Apps &amp; SaaS', 'Database Custom Architectures', 'Tailored API Integrations', 'Enterprise-grade security']},
             ]},
            {'id': 'software-solutions', 'name': 'Software Solutions', 'icon': 'database',
             'desc': 'Custom backend architecture, dashboard management systems, SaaS configurations, and secure database frameworks.',
             'items': []},
            {'id': 'it-consulting', 'name': 'IT Consulting &amp; Maintenance', 'icon': 'settings',
             'desc': 'Strategic technology architecture consulting, cybersecurity reviews, hosting management, and ongoing software maintenance.',
             'items': []},
        ],
    },

    # ------------------------------------------------------------------ Digital marketing
    {
        'key': 'dm', 'page': 'digital-marketing.html', 'name': 'Digital Marketing', 'icon': 'megaphone',
        'service': 'digital-marketing',
        'pricing_note': 'Advertising budgets are separate and controlled by the client.',
        'subs': [
            {'id': 'seo', 'name': 'Search Engine Optimization (SEO)', 'short': 'SEO', 'icon': 'search',
             'desc': 'Technical SEO structure, localized rank growth, and authoritative backlinks generation.',
             'items': [
                 {'name': 'SEO Retainer', 'desc': 'Monthly retainer. Final price depends on scope, agreed after a consultation.',
                  'price': P('From ₹15,000 / month', 'From $500 / month', 'From $500 / month')},
             ]},
            {'id': 'google-ads', 'name': 'Google Ads (PPC)', 'short': 'Google Ads', 'icon': 'target',
             'desc': 'High-intent keyword bids, ROI-driven PPC structures, and optimized ad copy iterations.',
             'items': [
                 {'name': 'Google Growth', 'desc': '30-day lead generation campaign. Excludes ad budget.',
                  'price': P('₹12,999', '$200 – $250', '$200 – $250')},
             ]},
            {'id': 'facebook-ads', 'name': 'Facebook &amp; Instagram Ads', 'short': 'Facebook &amp; Instagram Ads', 'icon': 'trend',
             'desc': 'Custom retargeting loops, lookalike scaling, and high-performance visual advertisements.',
             'items': [
                 {'name': 'FB &amp; Insta Lead Booster', 'desc': 'Lead forms and target auditing. Excludes ad budget.',
                  'price': P('₹24,999', '$280 – $350', '$280 – $350')},
             ]},
            {'id': 'growth-campaign', 'name': 'Complete Growth Campaign', 'short': 'Complete Growth Campaign', 'icon': 'chart',
             'desc': 'An all-in-one campaign combining SEO with Google and Facebook PPC.',
             'items': [
                 {'name': 'Complete Growth Campaign', 'desc': 'Omnichannel SEO, Google &amp; FB PPC. Excludes ad budget.',
                  'price': P('₹44,999', '$500 – $555', '$500 – $555')},
             ]},
            {'id': 'social-media', 'name': 'Social Media Marketing', 'short': 'Social Media', 'icon': 'share',
             'desc': 'Content calendar schedules, custom graphics creation, and direct audience interaction.',
             'items': [
                 {'name': 'Social Media Retainer', 'desc': 'Monthly retainer. Final price depends on scope, agreed after a consultation.',
                  'price': P('From ₹15,000 / month', 'From $500 / month', 'From $500 / month')},
             ]},
            {'id': 'branding', 'name': 'Branding &amp; Identity Design', 'short': 'Branding', 'icon': 'pen',
             'desc': 'Full visual guidelines, corporate stationery design, and values alignments.',
             'items': []},
        ],
    },

    # ------------------------------------------------------------------ Academy
    {
        'key': 'academy', 'page': 'transformation-academy.html', 'name': 'Transformation Academy', 'icon': 'cap',
        'service': 'coaching-academy',
        'subs': [
            {'id': 'wealth-alignment', 'name': 'Wealth &amp; Energy Alignment', 'icon': 'star',
             'desc': 'Numerology, Vastu and energy-alignment programs, from a first check to an 8-week program.',
             'items': [
                 {'name': 'Entry Level: Wealth &amp; Energy Alignment',
                  'desc': 'Professional Numerology Report, energy remedies, Basic Kundli + Wealth analysis, and the 21-Day Wealth Mantra Challenge.',
                  'price': P('₹1,999', '$50', '£40')},
                 {'name': 'Mid-Level: 8-Week Wealth Alignment',
                  'desc': 'Direct 1:1 Energy Call, detailed Vastu audit + Numerology profiling, and weekly audio guidance modules.',
                  'price': P('₹9,999', '$280', '£210')},
             ]},
            {'id': 'confidence-mastery', 'name': 'Confidence Mastery', 'icon': 'users',
             'desc': 'Personal brand articulation, speech fluency, leadership presence and interview mastery.',
             'items': [
                 {'name': 'Confidence Mastery (4 Weeks)',
                  'desc': 'Personal brand articulation, speech fluency, leadership presentation, public speaking and interview mastery.',
                  'price': P('₹14,999', '$499', '£369')},
             ]},
            {'id': 'conscious-parenting', 'name': 'Conscious Parenting', 'icon': 'heart',
             'desc': 'Raising confident children with academic strategy, screen-time control and emotional IQ.',
             'items': [
                 {'name': 'Conscious Parenting (3 Months)',
                  'desc': 'Raising confident children, screen addiction control methods, academic strategy maps, and emotional IQ blueprints.',
                  'price': P('₹29,999', '$1,099', '£799')},
             ]},
            {'id': 'mentorship', 'name': '1:1 Mentorship', 'icon': 'award',
             'desc': 'Inner Circle and Elite mentorship with personal strategy, wealth alignment and private 1:1 calls.',
             'items': [
                 {'name': 'Inner Circle Mentorship (6 Months)', 'tag': 'Inner Circle',
                  'desc': 'Exclusive 1:1 mentorship covering customized business strategy, wealth alignment, celebrity fame positioning, and a personalized life blueprint.',
                  'price': P('₹39,999', '-', '-')},
                 {'name': 'Inner Circle (1 Year)', 'tag': 'Inner Circle',
                  'desc': 'Full business &amp; wealth alignment strategy, celebrity energy coaching, custom roadmap, energy remedies, weekly private 1:1 calls, and 6 tarot integrations.',
                  'price': P('-', '$1,399', '£1,099')},
                 {'name': 'Elite Mentorship (6 Months)', 'tag': 'Elite Class',
                  'desc': 'Full private 1:1 coaching with the founders, custom family growth and kids academic success blueprints, and lifetime academy access.',
                  'price': P('-', '$2,499', '£1,899')},
             ]},
        ],
    },

    # ------------------------------------------------------------------ Gysta Moments
    {
        'key': 'moments', 'page': 'gysta-moments.html', 'name': 'Gysta Moments &amp; More', 'icon': 'gift',
        'service': 'gifts-gysta-moments',
        'pricing_note': 'Bulk orders only (minimum 100 pieces). Customized corporate stamping and name branding available.',
        'subs': [
            {'id': 'wedding-gifts', 'name': 'Wedding Return Gifts', 'icon': 'gift',
             'desc': 'Fine curated dry-fruit boxes, silver plating artifacts, custom-labeled premium chocolates, and bespoke packaging boxes.',
             'items': [{'name': 'Wedding return gifts', 'desc': 'Minimum 100 pieces.', 'price': P('From ₹200 / item', 'From ₹200 / item', 'From ₹200 / item')}]},
            {'id': 'corporate-hampers', 'name': 'Corporate Gift Hampers', 'icon': 'briefcase',
             'desc': 'Corporate diary setups, custom power-banks, luxury pen containers, brand-matching mugs, and gourmet basket curations.',
             'items': [{'name': 'Corporate gift hampers', 'desc': 'Minimum 100 pieces.', 'price': P('From ₹200 / item', 'From ₹200 / item', 'From ₹200 / item')}]},
            {'id': 'engagement-gifts', 'name': 'Engagement Gifts', 'icon': 'ring',
             'desc': 'Aesthetic candle containers, perfume vials, custom greeting placards, and high-gloss celebratory boxes.',
             'items': [{'name': 'Engagement gifts', 'desc': 'Minimum 100 pieces.', 'price': P('From ₹200 / item', 'From ₹200 / item', 'From ₹200 / item')}]},
        ],
    },

    # ------------------------------------------------------------------ Tech support
    {
        'key': 'support', 'page': 'tech-support.html', 'name': 'Technical Support Packages', 'short': 'Technical Support', 'icon': 'monitor',
        'service': 'tech-support',
        'subs': [
            {'id': 'windows-support', 'name': 'Windows PC Support', 'icon': 'monitor', 'layout': 'tiles', 'tag': 'Popular Support',
             'desc': 'Slow performance tuning, startup failures, OS update issues, printer setup, Wi-Fi connectivity, email client diagnostics, malware &amp; virus removal, browser crashes, file cleanup, password help, driver updates, external devices, backup &amp; restore and full PC health checks.',
             'items': [
                 {'name': 'One-Time', 'price': P('$59', '$59', '$59')},
                 {'name': '1 Year', 'price': P('$199', '$199', '$199')},
                 {'name': '2 Years', 'price': P('$399', '$399', '$399')},
                 {'name': '3 Years', 'price': P('$499', '$499', '$499')},
             ]},
            {'id': 'macos-support', 'name': 'macOS Support', 'icon': 'laptop', 'layout': 'tiles', 'tag': 'Independent Support',
             'desc': 'Mac speed tuning, macOS update diagnostics, Apple ID sync errors, Wi-Fi networking, printer configuration, Mail setup, storage cleaning, security auditing, Time Machine backups, external SSDs, system settings, remote desktop and home office setup.',
             'items': [
                 {'name': 'One-Time', 'price': P('$59', '$59', '$59')},
                 {'name': '1 Year', 'price': P('$199', '$199', '$199')},
                 {'name': '2 Years', 'price': P('$399', '$399', '$399')},
                 {'name': '3 Years', 'price': P('$499', '$499', '$499')},
             ]},
        ],
    },
]

BY_KEY = {d['key']: d for d in CATALOG}
BY_PAGE = {d['page']: d for d in CATALOG}
