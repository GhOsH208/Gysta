'use strict';

const fs = require('fs');
const path = require('path');
const express = require('express');
const config = require('./config');
const { FORMS, validate } = require('./forms');
const { sendFormEmail, verify, isConfigured, smtpConfigured } = require('./mailer');
const { createRateLimiter } = require('./rate-limit');
const demoInbox = require('./demo-inbox');
const { singleFile, detectType, paymentFileName } = require('./uploads');

const app = express();
app.disable('x-powered-by');
app.set('trust proxy', config.trustProxy);

app.use((req, res, next) => {
  res.set('X-Content-Type-Options', 'nosniff');
  next();
});

// ---------- API ----------
const api = express.Router();

// CORS: only needed when the website is served from another domain (see ALLOWED_ORIGINS).
api.use((req, res, next) => {
  const origin = req.get('Origin');
  if (origin && config.allowedOrigins.includes(origin)) {
    res.set('Access-Control-Allow-Origin', origin);
    res.set('Vary', 'Origin');
    res.set('Access-Control-Allow-Methods', 'POST, OPTIONS');
    res.set('Access-Control-Allow-Headers', 'Content-Type, Accept');
  }
  if (req.method === 'OPTIONS') return res.sendStatus(204);
  next();
});

api.use(express.urlencoded({ extended: false, limit: '32kb' }));
api.use(express.json({ limit: '32kb' }));

api.get('/health', (req, res) => {
  res.json({ ok: true, email: isConfigured() ? 'configured' : 'not configured' });
});

// In demo mode people test the forms over and over, so the limit is relaxed there.
const allow = createRateLimiter(config.demo ? { ...config.rateLimit, max: Math.max(config.rateLimit.max, 100) } : config.rateLimit);
const FALLBACK_CONTACT = `Please email us at ${config.mailTo}.`;

function formHandler(form) {
  return async (req, res) => {
    const body = req.body || {};

    // Honeypot: a hidden "website" field people never see. Bots fill it in; pretend it worked.
    if (body.website) {
      console.log(`[${form.key}] honeypot triggered, submission dropped`);
      return res.json({ ok: true });
    }

    const { data, errors } = validate(form, body);

    // Uploaded file (payment screenshot): required, and must really be an image or PDF.
    let upload = null;
    if (form.file) {
      const file = req.file;
      const type = file ? detectType(file.buffer) : null;
      if (!file) {
        if (form.file.required) errors[form.file.field] = `Please attach your ${form.file.label}.`;
      } else if (!type) {
        errors[form.file.field] = 'Please attach a PNG, JPG, WEBP, HEIC or PDF file.';
      } else {
        upload = { content: file.buffer, filename: paymentFileName(data.name, type.ext), contentType: type.contentType, isImage: type.isImage };
      }
    }

    const errorList = Object.values(errors);
    if (errorList.length) {
      return res.status(422).json({ ok: false, error: errorList[0], errors });
    }

    if (!allow(`${form.key}:${req.ip}`)) {
      return res.status(429).json({
        ok: false,
        error: `You've sent several messages in a short time. Please wait a few minutes and try again, or ${FALLBACK_CONTACT.toLowerCase()}`,
      });
    }

    try {
      const info = await sendFormEmail(form, data, upload);
      console.log(`[${form.key}] sent ${info.messageId || ''}`.trim());
      return res.json({ ok: true });
    } catch (err) {
      console.error(`[${form.key}] email failed: ${err.message}`);
      return res.status(err.code === 'NOT_CONFIGURED' ? 503 : 502).json({
        ok: false,
        error: `Sorry, we couldn't send your message right now. ${FALLBACK_CONTACT}`,
      });
    }
  };
}

api.post('/contact', formHandler(FORMS.contact));
api.post('/campaign', formHandler(FORMS.campaign));
api.post('/payment', singleFile('screenshot'), formHandler(FORMS.payment));

api.use((req, res) => res.status(404).json({ ok: false, error: 'Not found' }));

// Malformed or oversized request bodies.
// eslint-disable-next-line no-unused-vars
api.use((err, req, res, next) => {
  const status = err.status || err.statusCode || 500;
  res.status(status >= 400 && status < 500 ? status : 500).json({ ok: false, error: 'The request could not be processed.' });
});

app.use('/api', api);

if (config.demo) app.use('/demo-inbox', demoInbox.router);

// ---------- Website ----------
if (config.serveFrontend && fs.existsSync(config.frontendDir)) {
  app.use(express.static(config.frontendDir, { extensions: ['html'], index: 'index.html' }));
  const notFound = path.join(config.frontendDir, '404.html');
  app.use((req, res) => {
    if (fs.existsSync(notFound)) res.status(404).sendFile(notFound);
    else res.status(404).send('Not found');
  });
}

function openInBrowser(url) {
  const { exec } = require('child_process');
  const cmd =
    process.platform === 'win32' ? `start "" "${url}"` : process.platform === 'darwin' ? `open "${url}"` : `xdg-open "${url}"`;
  exec(cmd, () => {});
}

if (require.main === module) {
  const server = app.listen(config.port, async () => {
    const base = `http://localhost:${config.port}`;
    console.log(`Gysta backend running at ${base}/`);
    if (config.demo) {
      console.log('');
      console.log('  DEMO MODE: every form email appears in the demo inbox.');
      console.log(`    Website:     ${base}/contact.html  and  ${base}/campaigns.html`);
      console.log(`    Demo inbox:  ${base}/demo-inbox`);
      if (smtpConfigured()) {
        const check = await verify();
        if (check.ok) console.log(`  Real emails: ON. Each submission is also sent to ${config.mailTo} (via ${config.smtp.host}).`);
        else console.log(`  Real emails: NOT WORKING (${check.reason}). Run setup-email.bat to fix the settings.`);
      } else {
        console.log(`  Real emails: OFF. Run setup-email.bat to also send them to ${config.mailTo}.`);
      }
      console.log('  Press Ctrl+C (or close this window) to stop.');
      console.log('');
      if (config.openBrowser) {
        openInBrowser(`${base}/demo-inbox`);
        setTimeout(() => openInBrowser(`${base}/contact.html`), 800);
      }
      return;
    }
    console.log(`Form emails go to ${config.mailTo} (sent as ${config.mailFrom}).`);
    if (config.serveFrontend) console.log(`Serving the website from ${config.frontendDir}`);
    const check = await verify();
    if (check.ok) console.log(`SMTP connection OK (${config.smtp.host}:${config.smtp.port}).`);
    else console.warn(`WARNING: email is not working yet: ${check.reason}. Check the SMTP settings in backend/.env.`);
  });
  server.on('error', (err) => {
    if (err.code === 'EADDRINUSE') {
      console.error(`Port ${config.port} is already in use. Is the Gysta server already running in another window?`);
      console.error('Close that window, or set a different PORT in backend/.env.');
    } else {
      console.error(err);
    }
    process.exit(1);
  });
}

module.exports = app;
