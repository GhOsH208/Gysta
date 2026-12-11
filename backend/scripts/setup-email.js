'use strict';

/**
 * Email setup (npm run setup-email, or setup-email.bat on Windows).
 * Asks for the mailbox that sends the form emails and its app password, saves them to
 * backend/.env on this computer only, checks the login and can send a test email.
 */

const fs = require('fs');
const path = require('path');
const readline = require('readline');
const nodemailer = require('nodemailer');

const ENV_PATH = path.join(__dirname, '..', '.env');
const EXAMPLE_PATH = path.join(__dirname, '..', '.env.example');
const DEFAULT_MAILBOX = 'info@gystaglobalsolutions.com';

const isTTY = Boolean(process.stdin.isTTY && process.stdout.isTTY);
const rl = readline.createInterface({ input: process.stdin, output: process.stdout, terminal: isTTY });
let muted = false;
const writeOut = rl._writeToOutput.bind(rl);
rl._writeToOutput = (s) => {
  if (!muted) writeOut(s);
};
const lines = rl[Symbol.asyncIterator]();

async function ask(question, { def = '', hidden = false } = {}) {
  rl.setPrompt(`${question}${def ? ` [${def}]` : ''}: `);
  rl.prompt();
  muted = hidden && isTTY;
  const { value, done } = await lines.next();
  if (muted) {
    muted = false;
    process.stdout.write('\n');
  }
  return (done ? '' : String(value)).trim() || def;
}

async function askEmail(question, def) {
  for (let i = 0; i < 3; i++) {
    const v = await ask(question, { def });
    if (/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return v;
    console.log('  That does not look like an email address, please try again.');
  }
  throw new Error('No valid email address entered.');
}

async function yes(question, def = true) {
  const a = (await ask(`${question} (${def ? 'Y/n' : 'y/N'})`)).toLowerCase();
  return a ? a.startsWith('y') : def;
}

function readEnv() {
  if (fs.existsSync(ENV_PATH)) return fs.readFileSync(ENV_PATH, 'utf8');
  if (fs.existsSync(EXAMPLE_PATH)) return fs.readFileSync(EXAMPLE_PATH, 'utf8');
  return '';
}

function currentValue(content, key) {
  const m = content.match(new RegExp(`^${key}=(.*)$`, 'm'));
  if (!m) return '';
  return m[1].trim().replace(/^(['"])(.*)\1$/, '$2');
}

function quote(value) {
  if (/^[\w@.+\-:/]*$/.test(value)) return value;
  return value.includes("'") ? `"${value.replace(/(["\\])/g, '\\$1')}"` : `'${value}'`;
}

function setValue(content, key, value) {
  const line = `${key}=${quote(value)}`;
  const re = new RegExp(`^${key}=.*$`, 'm');
  return re.test(content) ? content.replace(re, () => line) : `${content.replace(/\s*$/, '\n')}${line}\n`;
}

function explain(err, google) {
  const msg = String(err && err.message);
  if (/535|auth|Username and Password not accepted|Invalid login/i.test(msg) || (err && err.code === 'EAUTH')) {
    if (google) {
      return [
        'Google did not accept the login. Google needs an *app password* here, not the normal password:',
        '  1. Sign in to the Google account of the sending mailbox.',
        '  2. Turn on 2-Step Verification (myaccount.google.com/security).',
        '  3. Open myaccount.google.com/apppasswords, create one called "Gysta website" and copy the 16 letters.',
        '  4. Run setup-email.bat again and paste it when asked.',
        'If the app passwords page is not available, the Google Workspace admin may need to allow 2-Step Verification.',
      ].join('\n');
    }
    return 'The email provider did not accept the login. Check the address and (app) password.';
  }
  if (/ETIMEDOUT|ECONNREFUSED|ECONNECTION|ENOTFOUND|EAI_AGAIN|ESOCKET/i.test(msg)) {
    return 'Could not reach the email server. Check the internet connection, or try port 587 with SSL off (some networks block port 465).';
  }
  return '';
}

async function main() {
  console.log('');
  console.log('  Gysta website: email setup');
  console.log('  ---------------------------');
  console.log('  Connects the website to a real mailbox so form emails are delivered.');
  console.log('  Your password is saved only in backend/.env on this computer.');
  console.log('');

  let env = readEnv();
  const prevUser = currentValue(env, 'SMTP_USER');
  const prevTo = currentValue(env, 'MAIL_TO');

  const user = await askEmail('Mailbox that sends the emails', prevUser && !/example\.com$/.test(prevUser) ? prevUser : DEFAULT_MAILBOX);
  const to = await askEmail('Deliver the form emails to', prevTo || DEFAULT_MAILBOX);

  // gystaglobalsolutions.com mail is hosted by Google Workspace, so Google is the default.
  const google = await yes('Is the sending mailbox on Google (Gmail or Google Workspace)?', true);

  let host = 'smtp.gmail.com';
  let port = '465';
  let secure = 'true';
  if (!google) {
    host = await ask('SMTP server (for example smtp.zoho.in)', { def: currentValue(env, 'SMTP_HOST').replace(/^smtp\.example\.com$/, '') });
    port = await ask('Port', { def: currentValue(env, 'SMTP_PORT') || '465' });
    secure = port === '465' ? 'true' : 'false';
  }

  console.log('');
  if (google) console.log('  Use a Google app password (16 letters), not the normal password.');
  let pass = await ask(`App password for ${user} (typing is hidden)`, { hidden: true });
  if (google) pass = pass.replace(/\s+/g, '');
  if (!pass) {
    console.log('\n  No password entered, nothing was changed.');
    return 1;
  }

  env = setValue(env, 'MAIL_TO', to);
  env = setValue(env, 'MAIL_FROM', user);
  env = setValue(env, 'SMTP_HOST', host);
  env = setValue(env, 'SMTP_PORT', port);
  env = setValue(env, 'SMTP_SECURE', secure);
  env = setValue(env, 'SMTP_USER', user);
  env = setValue(env, 'SMTP_PASS', pass);
  fs.writeFileSync(ENV_PATH, env);
  console.log(`\n  Saved to ${path.relative(process.cwd(), ENV_PATH) || '.env'}.`);

  const transporter = nodemailer.createTransport({
    host,
    port: Number(port),
    secure: secure === 'true',
    auth: { user, pass },
  });

  process.stdout.write('  Checking the login... ');
  try {
    await transporter.verify();
    console.log('OK');
  } catch (err) {
    console.log('failed');
    console.log(`\n  ${err.message}`);
    const hint = explain(err, google);
    if (hint) console.log(`\n${hint.replace(/^/gm, '  ')}`);
    return 1;
  }

  if (await yes(`Send a test email to ${to} now?`, true)) {
    try {
      await transporter.sendMail({
        from: { name: 'Gysta Website', address: user },
        to,
        subject: 'Gysta website: email is connected',
        text:
          'This is a test from the Gysta website email setup.\n\n' +
          'Contact Us and Acquire Campaign form submissions will now arrive at this address.',
      });
      console.log(`  Test email sent to ${to}. Check the inbox (and the spam folder the first time).`);
    } catch (err) {
      console.log(`  The test email failed: ${err.message}`);
      const hint = explain(err, google);
      if (hint) console.log(`\n${hint.replace(/^/gm, '  ')}`);
      return 1;
    }
  }

  console.log(`\n  All set. Form emails will now also be delivered to ${to}.`);
  return 0;
}

main()
  .then((code) => {
    rl.close();
    process.exitCode = code;
  })
  .catch((err) => {
    rl.close();
    console.error(err);
    process.exitCode = 1;
  });
