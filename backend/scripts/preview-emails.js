'use strict';

/**
 * Writes sample emails for both forms to backend/previews/ so you can open them in a
 * browser and check the layout without sending anything:  npm run preview-emails
 */

const fs = require('fs');
const path = require('path');
const { FORMS, validate } = require('../src/forms');
const { buildEmail } = require('../src/email-template');

const samples = {
  contact: {
    name: 'Ravi Kumar',
    email: 'ravi.kumar@example.com',
    service: 'bpo-solutions',
    message:
      'Hello,\n\nWe are a mid-sized e-commerce company looking to outsource our customer support (chat and email) for around 3,000 tickets a month.\n\nCould you share your pricing and how quickly you could start?\n\nThanks,\nRavi',
  },
  campaign: {
    name: 'Ananya Sharma',
    email: 'ananya@brightcallcentre.example',
    phone: '+91 98300 12345',
    seats: '26-50',
    campaign: 'technical-support',
    infrastructure:
      '40 seats in Salt Lake Sector V, Kolkata. Predictive dialer (Vicidial), dual ISP with 1 Gbps failover, UPS + generator backup.\nAgents have 3+ years of international tech-support calling experience.',
  },
};

const outDir = path.join(__dirname, '..', 'previews');
fs.mkdirSync(outDir, { recursive: true });

for (const [key, body] of Object.entries(samples)) {
  const form = FORMS[key];
  const { data, errors } = validate(form, body);
  if (Object.keys(errors).length) throw new Error(`Sample for ${key} is invalid: ${JSON.stringify(errors)}`);
  const { subject, html, text } = buildEmail(form, data);
  const file = path.join(outDir, `${key}-email.html`);
  fs.writeFileSync(file, html.replace('cid:gysta-logo', '../assets/email-logo.png'));
  fs.writeFileSync(path.join(outDir, `${key}-email.txt`), `Subject: ${subject}\n\n${text}\n`);
  console.log(`${subject}\n  -> ${path.relative(process.cwd(), file)}`);
}
