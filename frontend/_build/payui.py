"""UPI payment pieces shared by the pricing sections and the Make a Payment page."""

from common import icon, API_BASE, UPI_ID, UPI_NAME, UPI_URI, WHATSAPP_NUMBER

SUCCESS_MSG = ('Thank you — your payment confirmation has been sent. '
               'We will check the payment and confirm by email.')


def upi_card(summary=True, eager=False):
    """QR code, payee name, UPI ID with copy button and a phone 'pay' link."""
    load = '' if eager else ' loading="lazy"'
    top = '''<div class="pay-summary" data-pay-summary hidden>
  <span class="eyebrow">You are paying for</span>
  <strong data-pay-for-text></strong>
  <span class="pay-amount" data-pay-amount-text></span>
</div>''' if summary else ''
    notes = f'''<div class="pay-note intl" data-intl-note hidden>
  <strong>Paying from outside India?</strong>
  <span>UPI works only with Indian bank accounts. Message us and we&rsquo;ll send bank transfer details, then upload your payment receipt here.</span>
  <a class="btn btn-wa btn-sm" href="https://wa.me/{WHATSAPP_NUMBER}?text=Hello%20Gysta%2C%20please%20share%20international%20payment%20details." target="_blank" rel="noopener noreferrer">Ask on WhatsApp</a>
</div>
<p class="pay-note" data-limit-note hidden>UPI apps usually allow up to &#8377;1,00,000 per payment. Pay in parts, or <a href="contact.html">contact us</a> for bank transfer details.</p>'''
    return f'''{top}
{notes}
<div class="qr-box"><img src="assets/img/upi-qr.svg" width="240" height="240" alt="UPI QR code to pay {UPI_NAME}"{load}></div>
<p class="qr-cap">{icon('qr')} Scan with any UPI app</p>
<dl class="pay-details">
  <div><dt>Payee name</dt><dd>{UPI_NAME} <span class="muted small">(Founder &amp; Director)</span></dd></div>
  <div><dt>UPI ID</dt><dd><code>{UPI_ID}</code><button type="button" class="copy-btn" data-copy="{UPI_ID}">{icon('copy')}<span>Copy</span></button></dd></div>
</dl>
<a class="btn btn-primary btn-block upi-app" data-upi-app href="{UPI_URI}" data-base="{UPI_URI}">Pay with a UPI app</a>
<p class="small muted upi-app-note">Opens Google Pay, PhonePe, Paytm or your bank&rsquo;s UPI app on this phone.</p>'''


def payment_form(page_label, prefix):
    """Payment confirmation form: details + screenshot, emailed to the founders by the backend."""
    p = prefix

    def field(name, label, typ='text', required=True, extra='', full=False, pinned=False):
        cls = 'field float-label' + (' pinned' if pinned else '') + (' full' if full else '')
        req = ' required' if required else ''
        return (f'<div class="{cls}"><label for="{p}-{name}">{label}</label>'
                f'<input type="{typ}" id="{p}-{name}" name="{name}"{req}{extra} placeholder=" "></div>')

    return f'''<form id="{p}" class="pay-form" action="{API_BASE}/api/payment" method="POST" enctype="multipart/form-data" data-ajax data-success="{SUCCESS_MSG}">
  <div class="hp" aria-hidden="true"><label for="{p}-website">Leave this field empty</label><input type="text" id="{p}-website" name="website" tabindex="-1" autocomplete="off"></div>
  <input type="hidden" name="page" value="{page_label}">
  <div class="form-grid">
    {field('name', 'Full Name', extra=' autocomplete="name" maxlength="100"')}
    {field('email', 'Email Address', 'email', extra=' autocomplete="email" maxlength="254"')}
    {field('phone', 'Phone Number', 'tel', extra=' autocomplete="tel" maxlength="25"')}
    <div class="field float-label pinned"><label for="{p}-currency">Currency</label>
      <select id="{p}-currency" name="currency"><option value="INR">INR &#8377; (India)</option><option value="USD">USD $ (US)</option><option value="GBP">GBP &pound; (UK)</option><option value="EUR">EUR &euro; (Europe)</option></select></div>
    {field('amount', 'Amount Paid', extra=' inputmode="decimal" maxlength="14"')}
    {field('utr', 'Transaction ID / UTR (optional)', required=False, extra=' maxlength="40" autocomplete="off"')}
    {field('for', 'Paid For (package or invoice)', required=False, extra=' maxlength="160"', full=True)}
    <div class="full file-drop" data-file-drop>
      <input type="file" id="{p}-screenshot" name="screenshot" accept="image/png,image/jpeg,image/webp,image/heic,image/heif,.heic,.heif,application/pdf" required>
      <label for="{p}-screenshot" class="fd-zone">
        <span class="fd-ic">{icon('upload')}</span>
        <span class="fd-text"><strong>Attach payment screenshot or receipt</strong><small>PNG, JPG, HEIC or PDF &middot; up to 5 MB</small></span>
      </label>
      <div class="fd-preview" hidden>
        <img alt="" class="fd-thumb" hidden>
        <span class="fd-file">{icon('file')}</span>
        <span class="fd-name"></span>
        <button type="button" class="fd-remove">Remove</button>
      </div>
    </div>
    <div class="field float-label full"><label for="{p}-note">Message (optional)</label><textarea id="{p}-note" name="note" maxlength="2000" placeholder=" " rows="3"></textarea></div>
    <div class="full"><button type="submit" class="btn btn-primary btn-block">Send Payment Confirmation</button>
      <p class="form-status" role="status" aria-live="polite"></p></div>
  </div>
</form>'''


def pay_dialog(page_label):
    """On-page payment window opened by the 'Pay via UPI' buttons."""
    return f'''<dialog class="pay-dialog" id="pay-dialog" aria-labelledby="pay-dialog-title">
  <div class="pd-head">
    <div><span class="eyebrow">Pay by UPI</span><h2 id="pay-dialog-title">Make a Payment</h2></div>
    <button type="button" class="pd-close" data-close-dialog aria-label="Close">&times;</button>
  </div>
  <div class="pd-grid">
    <div class="pd-pay">{upi_card()}</div>
    <div class="pd-confirm">
      <h3>After paying, send us the confirmation</h3>
      <p class="muted small">Attach the payment screenshot so we can match your payment. It goes straight to our founders by email.</p>
      {payment_form(page_label, 'pay-dialog-form')}
    </div>
  </div>
</dialog>'''


def upi_strip():
    """'Pay' panel under the prices, shown in every region (wording adapts to the region)."""
    return f'''<div class="upi-strip">
  <img src="assets/img/upi-qr.svg" width="104" height="104" alt="UPI QR code to pay {UPI_NAME}" loading="lazy" class="us-qr">
  <div class="us-text">
    <span class="eyebrow">Make a Payment</span>
    <strong>Scan the QR or pay by UPI to <code>{UPI_ID}</code></strong>
    <span class="muted small"><span class="rp" data-r="in">Payee: {UPI_NAME}. After paying, upload the screenshot so we can confirm.</span><span class="rp" data-r="us">UPI works with Indian bank accounts. Paying from the US? <a href="contact.html">Contact us</a> for bank transfer details, then upload your receipt here.</span><span class="rp" data-r="eu">UPI works with Indian bank accounts. Paying from Europe? <a href="contact.html">Contact us</a> for bank transfer details, then upload your receipt here.</span></span>
  </div>
  <div class="us-actions">
    <button type="button" class="copy-btn" data-copy="{UPI_ID}">{icon('copy')}<span>Copy UPI ID</span></button>
    <button type="button" class="btn btn-upi" data-open-pay>{icon('upload')}Upload payment proof</button>
  </div>
</div>'''
