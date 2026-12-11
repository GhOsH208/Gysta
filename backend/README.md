# Backend

A small Node.js server that turns the website's forms (Contact Us, Acquire Campaign and UPI payment confirmations) into emails for the founders, and serves the website itself.

| Form | Page | API endpoint | Email subject starts with | Badge in the email |
| --- | --- | --- | --- | --- |
| Contact Us | `contact.html` | `POST /api/contact` | `[Website · Contact Us]` | teal **CONTACT ENQUIRY** |
| Acquire Campaign | `campaigns.html` | `POST /api/campaign` | `[Website · Acquire Campaign]` | gold **ACQUIRE CAMPAIGN** |
| Payment confirmation | payment window on every pricing section, and `payments.html` | `POST /api/payment` | `[Website · Payment]` | blue **PAYMENT CONFIRMATION** |

Every email goes to **info@gystaglobalsolutions.com** (`MAIL_TO`) and contains a formatted summary of the submission. Payment confirmations also carry the customer's payment screenshot, shown inside the email and attached, plus a reminder to check that the money has arrived before confirming: highlights, a details table, the customer's message, a **Reply** button and, for campaign enquiries, a **Call** button. Each email also carries an `X-Gysta-Form: contact` or `X-Gysta-Form: campaign` header, so the inbox can label or filter the two forms separately (for example a Gmail filter on the subject `[Website · Acquire Campaign]`).

## Who the email is "from"

In the inbox each email shows the customer's name, for example **Ravi Kumar via Gysta Website**, and pressing **Reply** answers the customer directly.

Technically the email is sent from your own mailbox (`MAIL_FROM`) with the customer's address in `Reply-To`. A server can't send mail as someone else's address (say `ravi@gmail.com`): Gmail, Outlook and other providers check that the sender owns the domain, and such messages are rejected or sent to spam. Sending from your own mailbox with `Reply-To` set to the customer is the reliable way to get the same result.

## Run it

You need [Node.js](https://nodejs.org/) 20 or newer.

```bash
cd backend
npm install
cp .env.example .env      # on Windows: copy .env.example .env
# edit .env and fill in the SMTP settings (see below)
npm start
```

Then open <http://localhost:3000/>. The server shows the website from `../frontend`, and both forms send real emails. The startup log says whether the SMTP login worked.

## SMTP settings

The quickest way is the setup helper: double-click `setup-email.bat` in the top folder (or run `npm run setup-email`). It asks for the sending mailbox and its app password, saves them to `.env`, checks the login and can send a test email.

**info@gystaglobalsolutions.com is hosted by Google Workspace** (the domain's mail goes to Google), so use `smtp.gmail.com`, port `465`, with a Google **app password**:

1. Sign in to the Google account of the sending mailbox.
2. Turn on 2-Step Verification (Google Account → Security).
3. Open <https://myaccount.google.com/apppasswords>, create an app password called "Gysta website" and copy the 16 letters.
4. Enter it in `setup-email.bat` (or as `SMTP_PASS` in `.env`).

If the app passwords page isn't available, the Google Workspace admin may need to allow 2-Step Verification for the account.

Other providers, for reference (most need an app password rather than your normal password):

| Provider | `SMTP_HOST` | `SMTP_PORT` | `SMTP_SECURE` |
| --- | --- | --- | --- |
| Google Workspace / Gmail | `smtp.gmail.com` | `465` | `true` |
| Zoho Mail (India accounts) | `smtp.zoho.in` | `465` | `true` |
| Microsoft 365 / Outlook | `smtp.office365.com` | `587` | `false` |
| Hostinger | `smtp.hostinger.com` | `465` | `true` |
| GoDaddy | `smtpout.secureserver.net` | `465` | `true` |

Check your provider's help pages if the login fails. Microsoft 365 also needs "Authenticated SMTP" turned on for the mailbox.

## Settings (`.env`)

| Variable | Default | What it does |
| --- | --- | --- |
| `MAIL_TO` | `info@gystaglobalsolutions.com` | Where submissions are delivered |
| `MAIL_FROM` | `SMTP_USER` | Mailbox the emails are sent from |
| `MAIL_FROM_LABEL` | `Gysta Website` | Text after the customer's name in the inbox |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_SECURE`, `SMTP_USER`, `SMTP_PASS` | | SMTP login |
| `PORT` | `3000` | Port the server listens on |
| `SERVE_FRONTEND` | `true` | Also serve the website from `../frontend` |
| `ALLOWED_ORIGINS` | empty | Website addresses allowed to call the API when it runs on a different domain |
| `TRUST_PROXY` | `false` | Set to `true` behind a hosting proxy so visitor IPs are read correctly |
| `RATE_LIMIT_MAX`, `RATE_LIMIT_WINDOW_MINUTES` | `5`, `10` | Submissions allowed per visitor per form in the window |

Keep `.env` private: it holds the email password and is excluded from Git.

## Protection built in

- Every field is checked on the server (required fields, email and phone format, allowed dropdown values, length limits).
- A hidden "website" field catches spam bots; anything that fills it in is quietly dropped.
- Each visitor can send at most 5 submissions per form every 10 minutes.
- Payment screenshots: one file, up to 5 MB, PNG, JPG, WEBP, HEIC or PDF. The type is checked from the file's contents (a renamed text file is refused), the file is renamed (for example `payment-20261211-1830-ravi-kumar.png`) and it is only held in memory long enough to email it; nothing is saved on the server.
- Names and messages are cleaned before they go into the email, so they can't add extra recipients or break the layout.

## Demo mode and testing

**Demo mode** runs the whole site with the real forms and validation, and shows each email in a demo inbox. If SMTP is set up (see above), each email is *also* delivered for real and the demo inbox shows "Also sent to …"; without SMTP, nothing leaves the computer.

- Windows: double-click `start-demo.bat` in the repository's top folder.
- Any system: `npm run demo`, then open <http://localhost:3000/contact.html> and <http://localhost:3000/demo-inbox>.

The demo inbox keeps emails in memory on that computer; they disappear from it when the server stops (emails already delivered for real stay in the real inbox). The demo inbox only exists in demo mode; never run the live site with `npm run demo`.

Other options:

- `npm run preview-emails` writes sample emails for both forms to `previews/` (open the `.html` files in a browser).
- To test the full flow, run a local test mail server such as [MailDev](https://github.com/maildev/maildev) (`npx maildev`), set `SMTP_HOST=127.0.0.1`, `SMTP_PORT=1025`, `SMTP_SECURE=false` and leave `SMTP_USER` empty. Submitted forms then land in MailDev instead of a real inbox.

## API

Both endpoints accept `application/x-www-form-urlencoded` or JSON and return JSON.

**`POST /api/contact`**: `name` (required), `email` (required), `service` (one of `bpo-solutions`, `website-design-dev`, `digital-marketing`, `coaching-academy`, `gifts-gysta-moments`, `acquire-campaign`, `tech-support`, `general-enquiry`; default `general-enquiry`), `message` (required).

**`POST /api/campaign`**: `name`, `email`, `phone`, `seats` (`10-25`, `26-50`, `51-100`, `100+`), `campaign` (`technical-support`, `website-sales`, `digital-marketing`, `domestic-sales`), `infrastructure`. All required.

**`POST /api/payment`** (`multipart/form-data`): `name`, `email`, `phone`, `amount` (e.g. `1999` or `1,999`) and the file `screenshot` are required; `currency` is `INR` (default), `USD`, `GBP` or `EUR`; `for` (what was paid for), `utr` (UPI transaction ID), `note` and `page` (which page it was sent from) are optional.

| Response | Meaning |
| --- | --- |
| `200 {"ok": true}` | Email sent |
| `422 {"ok": false, "error": "...", "errors": {field: message}}` | A field is missing or invalid |
| `429 {"ok": false, "error": "..."}` | Too many submissions from this visitor |
| `502` / `503 {"ok": false, "error": "..."}` | Email could not be sent / SMTP not configured |

`GET /api/health` reports whether email is configured.

## Hosting

The simplest setup runs this server on any Node.js host (Render, Railway, a VPS, or a hosting plan with Node.js support). It serves the website and the API together, so nothing else needs configuring.

If the website is hosted separately (as static files), set `API_BASE` in `frontend/_build/common.py` to this server's address, rebuild the pages, and list the website's address in `ALLOWED_ORIGINS`.

## Files

```
backend/
├── src/
│   ├── server.js          Express app: API routes and website hosting
│   ├── config.js          settings from .env
│   ├── forms.js           the two forms: fields, labels, validation
│   ├── email-template.js  the HTML and plain-text email layout
│   ├── mailer.js          sending through SMTP (Nodemailer)
│   ├── uploads.js         payment screenshot upload checks
│   ├── rate-limit.js      per-visitor submission limit
│   └── demo-inbox.js      the demo inbox (demo mode only)
├── scripts/
│   ├── setup-email.js     asks for the mailbox + app password and writes .env
│   └── preview-emails.js  writes sample emails to previews/
├── assets/email-logo.png  logo shown at the top of each email
└── .env.example
```
