"""Renders the price catalogue (catalog.py): region switch, sub-category blocks and pay buttons."""

import re
from urllib.parse import quote

from common import icon, ibox, checklist
from catalog import CATALOG, REGIONS
from payui import pay_dialog, upi_strip

REGION_KEYS = [k for k, _, _ in REGIONS]
ON_REQUEST = 'Price on request'
ON_REQUEST_SHORT = 'On request'


def region_switch():
    btns = ''.join(
        f'<button type="button" class="seg-btn{" active" if i == 0 else ""}" data-region-btn="{k}" '
        f'aria-pressed="{"true" if i == 0 else "false"}">{name}{f" <span class=cur>{sym}</span>" if sym else ""}</button>'
        for i, (k, name, sym) in enumerate(REGIONS))
    return f'<div class="seg region-switch" role="group" aria-label="Show prices for" data-region-switch>{btns}</div>'


def offered(item):
    """Regions where an item is offered (price is not '-')."""
    return [r for r in REGION_KEYS if item['price'].get(r) != '-']


def avail_attr(regions):
    return '' if len(regions) == len(REGION_KEYS) else f' data-avail="{" ".join(regions)}"'


def price_spans(item, short=False):
    out = ''
    for r in REGION_KEYS:
        v = item['price'].get(r)
        if v == '-':
            v_html, cls = '—', ' na'
        elif v is None:
            v_html, cls = (ON_REQUEST_SHORT if short else ON_REQUEST), ' on-request'
        else:
            v_html, cls = v, ''
        out += f'<span class="rp{cls}" data-r="{r}">{v_html}</span>'
    return out


def plain(text):
    return (text.replace('&amp;', '&').replace('&nbsp;', ' ').replace('&ndash;', '–')
            .replace('&rsquo;', '’').replace('&#39;', "'"))


CURRENCY = {'in': 'INR', 'us': 'USD', 'eu': 'EUR'}
SYMBOL_CODE = {'₹': 'INR', '$': 'USD', '€': 'EUR', '£': 'GBP'}
CURRENCY_NAME = {'₹': 'Indian rupees (₹)', '$': 'US dollars ($)', '€': 'euros (€)', '£': 'pounds (£)'}


def price_symbol(price):
    m = re.search(r'[₹$€£]', price or '')
    return m.group(0) if m and price != '-' else None


def fixed_amount(price):
    """Numeric amount for a fixed price like '₹57,999', '$699' or '€650'; None for ranges, 'from' or '+' prices."""
    if not price or price == '-':
        return None
    m = re.fullmatch(r'\s*[₹$€£]\s?([\d,]+(?:\.\d{1,2})?)\s*', price)
    return m.group(1).replace(',', '') if m else None


def esc_attr(text):
    return text.replace('&', '&amp;').replace('"', '&quot;')


def pay_button(division, label, item=None, cls='btn-upi'):
    """'Pay' button shown in every region. It opens the on-page payment window with the item and,
    for fixed prices, the amount in the visitor's currency (works without JS via payments.html)."""
    full = f"{plain(division['name'])} – {label}"
    amounts = {r: (fixed_amount(item['price'].get(r)) if item else None) for r in REGION_KEYS}
    attrs = ''.join(f' data-pay-amount-{r}="{a}"' for r, a in amounts.items() if a)
    for r in REGION_KEYS:
        sym = price_symbol(item['price'].get(r)) if item else None
        if sym and SYMBOL_CODE[sym] != CURRENCY[r]:
            attrs += f' data-pay-cur-{r}="{SYMBOL_CODE[sym]}"'
    regions = offered(item) if item else REGION_KEYS
    spans = ''.join(
        f'<span class="rp" data-r="{r}">{("Pay " + item["price"][r]) if amounts[r] else "Pay now"}</span>'
        for r in REGION_KEYS)
    href = f"payments.html?for={quote(full)}" + (f"&amount={amounts['in']}" if amounts['in'] else '')
    return (f'<a href="{href}" class="btn {cls} btn-sm" data-pay data-pay-for="{esc_attr(full)}"{attrs}'
            f'{avail_attr(regions)}>{icon("qr")}{spans}</a>')


def pay_link(division, item):
    return pay_button(division, plain(item['name']), item)


def quote_link(division, cls='btn-outline', label='Get a quote'):
    return f'<a href="contact.html?service={division["service"]}" class="btn {cls} btn-sm">{label}</a>'


def render_cards(division, sub):
    out = ''
    for item in sub['items']:
        feat = item.get('featured')
        ribbon = '<span class="tag dark ribbon">Best Value</span>' if feat else ''
        out += f'''<div class="card price-card{' featured' if feat else ''}"{avail_attr(offered(item))}>
  {ribbon}
  <div class="plan">{item['name']}</div>
  <div class="price">{price_spans(item)}</div>
  <div style="height:14px"></div>
  {checklist(item.get('features', []), True)}
  <div class="card-foot item-actions">{pay_link(division, item)}{quote_link(division, 'btn-primary' if feat else 'btn-outline')}</div>
</div>'''
    return f'<div class="pkg-grid">{out}</div>'


def render_tiles(division, sub):
    tiles = ''.join(f'<div{avail_attr(offered(it))}><span>{it["name"]}</span><strong>{price_spans(it, short=True)}</strong>'
                    f'{pay_button(division, plain(sub["name"]) + " – " + plain(it["name"]), it, "btn-upi tile-pay")}</div>'
                    for it in sub['items'])
    return (f'<div class="plan-prices">{tiles}</div>'
            f'<div class="item-actions">{quote_link(division, "btn-primary")}</div>')


def render_rows(division, sub):
    rows = ''
    for item in sub['items']:
        tag = f' <span class="tag">{item["tag"]}</span>' if item.get('tag') else ''
        desc = f'<p>{item["desc"]}</p>' if item.get('desc') else ''
        rows += f'''<div class="price-row"{avail_attr(offered(item))}>
  <div class="pr-main"><h4>{item['name']}{tag}</h4>{desc}</div>
  <div class="pr-side"><div class="pr-price">{price_spans(item)}</div><div class="item-actions">{pay_link(division, item)}{quote_link(division)}</div></div>
</div>'''
    return f'<div class="price-rows">{rows}</div>'


def render_quote_only(division, sub):
    """Services without a published price: no online payment, only a Contact us button."""
    return f'''<div class="quote-box">
  <span>{icon('globe')}Priced to your requirements. Contact us to discuss this service and get a quote.</span>
  <div class="item-actions">{quote_link(division, 'btn-primary', 'Contact us')}</div>
</div>'''


def sub_block(division, sub, index):
    if not sub['items']:
        body = render_quote_only(division, sub)
    elif sub.get('layout') == 'cards':
        body = render_cards(division, sub)
    elif sub.get('layout') == 'tiles':
        body = render_tiles(division, sub)
    else:
        body = render_rows(division, sub)
    tag = f'<span class="tag teal">{sub["tag"]}</span>' if sub.get('tag') else ''
    return f'''<article class="card sub-block" id="{sub['id']}">
  <div class="sub-head">
    {ibox(sub['icon'], index % 2 == 1)}
    <div class="sub-title"><span class="sub-num">{index + 1:02d}</span><h3>{sub['name']}</h3><p>{sub['desc']}</p></div>
    {tag}
  </div>
  {body}
</article>'''


def sub_nav(division):
    links = ''.join(f'<a href="#{s["id"]}">{s.get("short", s["name"])}</a>' for s in division['subs'])
    return f'<nav class="sub-nav" aria-label="{division["name"]} services">{links}</nav>'


def region_notes(division):
    """One line per region under the prices, naming the currencies that region's prices are in."""
    out = ''
    for r in REGION_KEYS:
        prices = [it['price'].get(r) for sub in division['subs'] for it in sub['items'] if it['price'].get(r) != '-']
        syms = []
        for p in prices:
            sym = price_symbol(p)
            if sym and sym not in syms:
                syms.append(sym)
        if syms:
            names = [CURRENCY_NAME[x] for x in syms]
            text = 'Prices in ' + (names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]) + '.'
            if any(p is None for p in prices) or any(not sub['items'] for sub in division['subs']):
                text += ' For services without a listed price, contact us for a quote.'
        else:
            text = 'Pricing is quoted per project. Contact us for a quote.'
        if r == 'in':
            text += (' Pay by UPI using the QR code above.' if '₹' in syms or not syms
                     else ' Contact us for the amount in rupees, then pay by UPI using the QR code above.')
        else:
            text += ' Paying from outside India? Contact us for bank transfer details.'
        out += f'<span class="rp" data-r="{r}">{text}</span>'
    return out


def pricing_section(division, title_html, intro='Choose your region to see prices in your currency.', two_col=False, lead=''):
    blocks = ''.join(sub_block(division, s, i) for i, s in enumerate(division['subs']))
    note = f'<p class="pricing-note">{division["pricing_note"]}</p>' if division.get('pricing_note') else ''
    # Payment options only where the division has published prices; otherwise contact only.
    payable = any(sub['items'] for sub in division['subs'])
    switch = f'<div class="seg-wrap">{region_switch()}</div>' if payable else ''
    pay_parts = f'''{upi_strip()}
    <p class="pricing-note">{region_notes(division)}</p>''' if payable else ''
    dialog = pay_dialog(plain(division['name']) + ' page') if payable else ''
    return f'''<section class="section alt" id="pricing">
  <div class="container">
    <div class="section-head center" style="margin-bottom:24px">
      <span class="eyebrow">{'Services &amp; Pricing' if payable else 'Services'}</span>
      <h2>{title_html}</h2>
      <p>{intro}</p>
    </div>
    {switch}
    {lead}
    <div class="sub-list{' two' if two_col else ''}">{blocks}</div>
    {note}
    {pay_parts}
  </div>
</section>
{dialog}'''


def mega_divisions(active):
    """Business Divisions mega menu: each division with its sub-categories."""
    cols = ''
    for d in CATALOG:
        act = d['page'] == active
        subs = ''.join(f'<li><a href="{d["page"]}#{s["id"]}">{s.get("short", s["name"])}</a></li>' for s in d['subs'])
        cur = ' aria-current="page"' if act else ''
        cls = ' active' if act else ''
        cols += (f'<div class="mega-col"><a href="{d["page"]}" class="mega-item{cls}"'
                 f'{cur}><span class="mi-ic">{icon(d["icon"])}</span>'
                 f'<span class="mi-text"><strong>{d.get("short", d["name"])}</strong></span></a>'
                 f'<ul class="mega-subs">{subs}</ul></div>')
    return f'<div class="mega-cols">{cols}</div>'


def division_sub_links(division, limit=None):
    subs = division['subs'][:limit] if limit else division['subs']
    items = ''.join(f'<li><a href="{division["page"]}#{s["id"]}">{s["name"]}</a></li>' for s in subs)
    return f'<ul class="sub-links">{items}</ul>'
