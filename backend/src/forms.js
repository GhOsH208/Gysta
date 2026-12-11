'use strict';

/**
 * The two website forms and their fields. The option values match the <select>s in
 * frontend/contact.html and frontend/campaigns.html; the labels are what the email shows.
 */

const SERVICES = {
  'bpo-solutions': 'BPO Solutions',
  'website-design-dev': 'Website Design & Development',
  'digital-marketing': 'Digital Marketing Retainers',
  'coaching-academy': 'Transformation Academy Coaching',
  'gifts-gysta-moments': 'Gysta Moments Gifting',
  'acquire-campaign': 'Acquire Campaigns Support',
  'tech-support': 'Technical Support Packages',
  'general-enquiry': 'General Business Enquiry',
};

const SEATS = {
  '10-25': '10–25 seats',
  '26-50': '26–50 seats',
  '51-100': '51–100 seats',
  '100+': '100+ seats',
};

const CAMPAIGNS = {
  'technical-support': 'Technical Support',
  'website-sales': 'Website Sales',
  'digital-marketing': 'Digital Marketing',
  'domestic-sales': 'Domestic Sales',
};

const FORMS = {
  contact: {
    key: 'contact',
    tag: 'Contact Us',
    badge: 'CONTACT ENQUIRY',
    accent: '#0F9F8C', // teal
    accentSoft: '#E3F6F3',
    title: 'New contact enquiry',
    source: 'Contact Us page',
    fields: [
      { name: 'name', label: 'Full name', required: true, max: 100 },
      { name: 'email', label: 'Email', required: true, type: 'email', max: 254 },
      { name: 'service', label: 'Service interested in', options: SERVICES, fallback: 'general-enquiry' },
      { name: 'message', label: 'Message', required: true, max: 5000, multiline: true },
    ],
    highlights: (d) => [d.serviceLabel],
    subject: (d) => `[Website · Contact Us] ${d.serviceLabel} — ${d.name}`,
    messageField: 'message',
  },

  payment: {
    key: 'payment',
    tag: 'Payment',
    badge: 'PAYMENT CONFIRMATION',
    accent: '#1D4ED8', // blue
    accentSoft: '#E8EFFE',
    title: 'New payment confirmation',
    source: 'payment form',
    fields: [
      { name: 'name', label: 'Full name', required: true, max: 100 },
      { name: 'email', label: 'Email', required: true, type: 'email', max: 254 },
      { name: 'phone', label: 'Phone', required: true, type: 'phone', max: 25 },
      { name: 'currency', label: 'Currency', options: { INR: 'INR', USD: 'USD', GBP: 'GBP', EUR: 'EUR' }, fallback: 'INR', hidden: true },
      { name: 'amount', label: 'Amount paid', required: true, type: 'amount' },
      { name: 'for', label: 'Paid for', max: 160 },
      { name: 'utr', label: 'Transaction ID (UTR)', type: 'utr', max: 40 },
      { name: 'note', label: 'Message', max: 2000, multiline: true },
      { name: 'page', label: 'Sent from', max: 80, hidden: true },
    ],
    // The payment screenshot (multipart field "screenshot") is required; see server.js.
    file: { field: 'screenshot', label: 'payment screenshot', required: true },
    highlights: (d) => [d.amountLabel, d.for, d.utr ? `UTR ${d.utr}` : ''],
    subject: (d) => `[Website · Payment] ${d.amountLabel}${d.for ? ` · ${d.for}` : ''} — ${d.name}`,
    messageField: 'note',
    notice:
      'Screenshots can be edited. Check that this amount has arrived in the UPI account before confirming the payment to the customer.',
  },

  campaign: {
    key: 'campaign',
    tag: 'Acquire Campaign',
    badge: 'ACQUIRE CAMPAIGN',
    accent: '#B8881E', // gold
    accentSoft: '#FBF3E1',
    title: 'New campaign partnership enquiry',
    source: 'Acquire Campaigns page',
    fields: [
      { name: 'name', label: 'Full name', required: true, max: 100 },
      { name: 'email', label: 'Corporate email', required: true, type: 'email', max: 254 },
      { name: 'phone', label: 'Phone', required: true, type: 'phone', max: 25 },
      { name: 'seats', label: 'Seats available', required: true, options: SEATS },
      { name: 'campaign', label: 'Campaign interested in', required: true, options: CAMPAIGNS },
      { name: 'infrastructure', label: 'Infrastructure & calling experience', required: true, max: 5000, multiline: true },
    ],
    highlights: (d) => [d.seatsLabel, d.campaignLabel],
    subject: (d) => `[Website · Acquire Campaign] ${d.seatsLabel} · ${d.campaignLabel} — ${d.name}`,
    messageField: 'infrastructure',
  },
};

const AMOUNT_RE = /^\d{1,8}(\.\d{1,2})?$/;
const UTR_RE = /^[A-Za-z0-9-]{4,40}$/;

const SYMBOL = { INR: '₹', USD: '$', GBP: '£', EUR: '€' };

function formatMoney(n, currency = 'INR') {
  const digits = { minimumFractionDigits: Number.isInteger(n) ? 0 : 2, maximumFractionDigits: 2 };
  const locale = { INR: 'en-IN', GBP: 'en-GB' }[currency] || 'en-US';
  return (SYMBOL[currency] || '₹') + n.toLocaleString(locale, digits);
}

const EMAIL_RE = /^[^\s@<>()",;:]+@[^\s@<>()",;:]+\.[a-z]{2,}$/i;
const PHONE_RE = /^[+()\-.\s\d]{7,25}$/;

function clean(value, multiline) {
  let s = typeof value === 'string' ? value : Array.isArray(value) ? String(value[0] ?? '') : '';
  s = s.replace(/\r\n?/g, '\n');
  // Drop control characters; keep line breaks and tabs only in multi-line fields.
  s = multiline ? s.replace(/[\u0000-\u0008\u000B-\u001F\u007F]/g, '') : s.replace(/[\u0000-\u001F\u007F]+/g, ' ');
  s = s.trim();
  return multiline ? s.replace(/\n{3,}/g, '\n\n') : s.replace(/\s{2,}/g, ' ');
}

/**
 * Validate a submission. Returns { data, errors } where data holds clean values plus
 * "<field>Label" entries for the select fields.
 */
function validate(form, body) {
  const data = {};
  const errors = {};

  for (const f of form.fields) {
    let v = clean(body[f.name], f.multiline);

    if (f.options) {
      if (!v && f.fallback) v = f.fallback;
      if (v && !Object.prototype.hasOwnProperty.call(f.options, v)) {
        errors[f.name] = `Please choose a valid option for ${f.label.toLowerCase()}.`;
        continue;
      }
    }

    if (!v) {
      if (f.required) errors[f.name] = `Please enter your ${f.label.toLowerCase()}.`;
      data[f.name] = '';
      continue;
    }

    if (f.max && v.length > f.max) {
      errors[f.name] = `${f.label} is too long (maximum ${f.max} characters).`;
      continue;
    }
    if (f.type === 'email' && !EMAIL_RE.test(v)) {
      errors[f.name] = 'Please enter a valid email address.';
      continue;
    }
    if (f.type === 'phone' && (!PHONE_RE.test(v) || v.replace(/\D/g, '').length < 7)) {
      errors[f.name] = 'Please enter a valid phone number.';
      continue;
    }
    if (f.type === 'amount') {
      const n = v.replace(/₹|\$|€|£|rs\.?|inr|usd|eur|gbp|,|\s/gi, '');
      const amount = AMOUNT_RE.test(n) ? Number(n) : 0;
      if (!(amount > 0)) {
        errors[f.name] = 'Please enter the amount you paid, for example 1999.';
        continue;
      }
      data[f.name] = String(amount);
      data[`${f.name}Label`] = formatMoney(amount, data.currency || 'INR');
      continue;
    }
    if (f.type === 'utr' && !UTR_RE.test(v.replace(/\s/g, ''))) {
      errors[f.name] = 'Please enter the transaction ID (UTR) as shown in your UPI app, or leave it empty.';
      continue;
    }
    if (f.type === 'utr') v = v.replace(/\s/g, '');

    data[f.name] = v;
    if (f.options) data[`${f.name}Label`] = f.options[v];
  }

  return { data, errors };
}

module.exports = { FORMS, validate };
