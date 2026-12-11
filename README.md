# Gysta Global Solutions — Website

Website for **Gysta Global Solutions Pvt. Ltd.**: BPO, IT solutions, digital marketing, the Transformation Academy and Gysta Moments.

## Repository layout

| Folder | What it holds |
| --- | --- |
| [`frontend/`](frontend/) | The public website: 17 static HTML pages, styles, scripts, fonts, images and company documents. Ready to host as-is on any static host. |
| [`backend/`](backend/) | Node.js server that emails Contact Us, Acquire Campaign and UPI payment confirmations (with the payment screenshot) to info@gystaglobalsolutions.com, and serves the website. |

## Try the forms (demo mode)

On Windows, double-click **`start-demo.bat`**. It installs what's needed on the first run, starts the website at <http://localhost:3000/> and opens a **demo inbox** at <http://localhost:3000/demo-inbox>. Fill in the Contact Us or Acquire Campaign form, or send a payment confirmation with a screenshot, and the email the founders would receive appears in the demo inbox within a few seconds. It needs [Node.js](https://nodejs.org/) (the LTS version); if it's missing, the script opens the download page.

**Real delivery to info@gystaglobalsolutions.com:** on the first run, `start-demo.bat` asks whether demo emails should also be delivered to the real inbox. Answer **Y** and enter the sending mailbox's app password (or run **`setup-email.bat`** any time). The password is saved only in `backend/.env` on that computer. From then on, every form you submit in the demo is shown in the demo inbox *and* delivered to the founders' inbox; the demo inbox shows "Also sent to …" for each one.

On Mac or Linux: `cd backend && npm install && npm run setup-email` (optional) and `npm run demo`.

## Run the website locally

**With working forms:** install [Node.js](https://nodejs.org/) 20+, then `cd backend`, `npm install`, copy `.env.example` to `.env` and add the email (SMTP) settings, and run `npm start`. Open <http://localhost:3000/>. See [`backend/README.md`](backend/README.md).

**Pages only** (forms won't send):

- **Windows:** double-click `frontend/start-local-server.bat`. It serves the site at <http://localhost:8000/> and opens it in your browser.
- **Any system with Python:** `cd frontend && python -m http.server 8000`, then open <http://localhost:8000/>.

You can also open `frontend/index.html` directly in a browser, but a local server is closer to how the live site behaves.

See [`frontend/README.md`](frontend/README.md) for how the pages are generated and what still needs real details before launch.
