'use strict';

const path = require('path');

// Load backend/.env (if present) before reading any settings.
require('dotenv').config({ path: path.join(__dirname, '..', '.env'), quiet: true });

function bool(value, fallback) {
  if (value === undefined || value === '') return fallback;
  return ['1', 'true', 'yes', 'on'].includes(String(value).trim().toLowerCase());
}

function list(value) {
  return String(value || '')
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean);
}

const smtpPort = Number(process.env.SMTP_PORT || 465);

const args = process.argv.slice(2);

const config = {
  port: Number(process.env.PORT || 3000),

  // Demo mode (npm run demo): emails are NOT sent. They are kept in memory and shown at
  // /demo-inbox so you can try the forms without an email account. Never use it on the live site.
  demo: bool(process.env.DEMO_MODE, false) || args.includes('--demo'),
  // Open the website and the demo inbox in the browser on start (used by start-demo.bat).
  openBrowser: args.includes('--open'),

  // Where form submissions are delivered.
  mailTo: process.env.MAIL_TO || 'info@gystaglobalsolutions.com',

  // The mailbox the emails are sent *from*. It must be an address your SMTP account
  // is allowed to send as (usually the SMTP login itself).
  mailFrom: process.env.MAIL_FROM || process.env.SMTP_USER || 'info@gystaglobalsolutions.com',
  // Shown after the customer's name in the inbox, e.g. "Ravi Kumar via Gysta Website".
  mailFromLabel: process.env.MAIL_FROM_LABEL || 'Gysta Website',

  smtp: {
    host: process.env.SMTP_HOST || '',
    port: smtpPort,
    secure: bool(process.env.SMTP_SECURE, smtpPort === 465),
    user: process.env.SMTP_USER || '',
    pass: process.env.SMTP_PASS || '',
  },

  // Serve the website from ../frontend so one server runs everything.
  serveFrontend: bool(process.env.SERVE_FRONTEND, true),
  frontendDir: path.resolve(__dirname, '..', '..', 'frontend'),

  // Only needed when the website is hosted on a different domain from this backend.
  allowedOrigins: list(process.env.ALLOWED_ORIGINS),

  // Set to true when running behind a proxy or load balancer (Render, Railway, Nginx...).
  trustProxy: bool(process.env.TRUST_PROXY, false),

  // Basic abuse protection: submissions allowed per visitor per form in the window.
  rateLimit: {
    max: Number(process.env.RATE_LIMIT_MAX || 5),
    windowMinutes: Number(process.env.RATE_LIMIT_WINDOW_MINUTES || 10),
  },
};

module.exports = config;
