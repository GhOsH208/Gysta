'use strict';

const path = require('path');
const nodemailer = require('nodemailer');
const config = require('./config');
const { buildEmail } = require('./email-template');
const demoInbox = require('./demo-inbox');

const LOGO_PATH = path.join(__dirname, '..', 'assets', 'email-logo.png');

let transporter = null;

/** True when an SMTP server is set up, i.e. emails really get sent. */
function smtpConfigured() {
  return Boolean(config.smtp.host);
}

/** True when a form submission can be handled (sent for real, or caught by demo mode). */
function isConfigured() {
  return config.demo || smtpConfigured();
}

function getTransporter() {
  if (!transporter) {
    const { host, port, secure, user, pass } = config.smtp;
    transporter = nodemailer.createTransport({
      host,
      port,
      secure,
      auth: user ? { user, pass } : undefined,
    });
  }
  return transporter;
}

/** Checks the SMTP login at startup so a wrong password shows up in the logs straight away. */
async function verify() {
  if (!smtpConfigured()) {
    return config.demo ? { ok: true, demoOnly: true } : { ok: false, reason: 'SMTP_HOST is not set' };
  }
  try {
    await getTransporter().verify();
    return { ok: true };
  } catch (err) {
    return { ok: false, reason: err.message };
  }
}

function dataUrl(upload) {
  return `data:${upload.contentType};base64,${upload.content.toString('base64')}`;
}

// Names go into the From / Reply-To display names, so strip anything that could break a header.
function displayName(name) {
  return String(name).replace(/[\r\n"<>]/g, ' ').replace(/\s{2,}/g, ' ').trim().slice(0, 80);
}

/**
 * Emails one form submission to the founders.
 * From:     "<Customer> via Gysta Website" <MAIL_FROM>   (your own mailbox, so it is delivered reliably)
 * Reply-To: "<Customer>" <customer's email>               (so pressing Reply answers the customer)
 *
 * Demo mode: the email also appears in the demo inbox. It is sent for real too when SMTP is set up.
 */
function sizeLabel(bytes) {
  return bytes >= 1024 * 1024 ? `${(bytes / 1024 / 1024).toFixed(1)} MB` : `${Math.max(1, Math.round(bytes / 1024))} KB`;
}

/**
 * @param upload  optional uploaded file: { content: Buffer, filename, contentType, isImage }
 */
async function sendFormEmail(form, data, upload = null) {
  if (!isConfigured()) {
    const err = new Error('Email sending is not configured (SMTP_HOST is empty).');
    err.code = 'NOT_CONFIGURED';
    throw err;
  }

  const attachment = upload
    ? { filename: upload.filename, cid: 'payment-shot', isImage: upload.isImage, sizeLabel: sizeLabel(upload.content.length) }
    : null;
  const { subject, html, text } = buildEmail(form, data, new Date(), { attachment });
  const name = displayName(data.name);
  const message = {
    from: { name: `${name} via ${config.mailFromLabel}`, address: config.mailFrom },
    to: config.mailTo,
    replyTo: { name, address: data.email },
    subject,
    text,
    html,
    headers: {
      // Lets the inbox filter or label the two forms separately.
      'X-Gysta-Form': form.key,
    },
    attachments: [{ filename: 'gysta-logo.png', path: LOGO_PATH, cid: 'gysta-logo' }],
  };
  if (upload) {
    message.attachments.push({
      filename: upload.filename,
      content: upload.content,
      contentType: upload.contentType,
      // Images are shown inside the email as well as attached.
      ...(upload.isImage ? { cid: 'payment-shot' } : {}),
    });
  }

  if (!config.demo) return getTransporter().sendMail(message);

  let delivery = { status: 'demo-only' };
  let info = { messageId: 'demo' };
  if (smtpConfigured()) {
    try {
      info = await getTransporter().sendMail(message);
      delivery = { status: 'sent', to: config.mailTo };
    } catch (err) {
      console.error(`[${form.key}] real email failed: ${err.message}`);
      delivery = { status: 'failed', error: err.message };
    }
  }
  demoInbox.record({
    form: form.key,
    tag: form.tag,
    from: `${name} via ${config.mailFromLabel} <${config.mailFrom}>`,
    replyTo: `${name} <${data.email}>`,
    to: config.mailTo,
    subject,
    html: html
      .replace(/cid:gysta-logo/g, '/demo-inbox/logo.png')
      .replace(/cid:payment-shot/g, upload && upload.isImage ? dataUrl(upload) : ''),
    text,
    delivery,
    attachments: upload
      ? [{ filename: upload.filename, size: sizeLabel(upload.content.length), href: dataUrl(upload) }]
      : [],
  });
  return info;
}

module.exports = { sendFormEmail, verify, isConfigured, smtpConfigured };
