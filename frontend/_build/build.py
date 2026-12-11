import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from p_home import build as build_home
from p_about import build_about, build_directors
from p_services import build_services, build_bpo, build_it, build_dm, build_academy, build_moments, build_support
from p_other import build_campaigns, build_contact, build_faq, build_legal, build_404, build_payments

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)  # the frontend/ folder
LEGAL_SRC = os.path.join(HERE, 'legal')

pages = {
    'index.html': build_home(),
    'about.html': build_about(),
    'directors.html': build_directors(),
    'services.html': build_services(),
    'bpo-solutions.html': build_bpo(),
    'it-solutions.html': build_it(),
    'digital-marketing.html': build_dm(),
    'transformation-academy.html': build_academy(),
    'gysta-moments.html': build_moments(),
    'tech-support.html': build_support(),
    'campaigns.html': build_campaigns(),
    'contact.html': build_contact(),
    'faq.html': build_faq(),
    'payments.html': build_payments(),
    '404.html': build_404(),
    'privacy.html': build_legal('privacy.html', 'Privacy Policy', open(f'{LEGAL_SRC}/privacy_clean.html', encoding='utf-8').read().strip(),
                                'How Gysta Global Solutions Pvt. Ltd. collects, uses, shares and protects your personal information.'),
    'terms.html': build_legal('terms.html', 'Terms of Service', open(f'{LEGAL_SRC}/terms_clean.html', encoding='utf-8').read().strip(),
                              'The terms that govern use of the Gysta Global Solutions website and services.'),
}
for name, html in pages.items():
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(html)
    print(name, len(html))
