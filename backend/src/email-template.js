'use strict';

/**
 * Builds the email the founders receive for a form submission: an HTML version styled
 * for email clients (tables + inline styles) and a plain-text version.
 */

const NAVY = '#0A1628';
const GOLD = '#D4A84B';
const INK = '#16233A';
const MUTED = '#5B6B82';
const LINE = '#E3E8EF';

function esc(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function nl2br(s) {
  return esc(s).replace(/\n/g, '<br>');
}

function formatIST(date) {
  return (
    new Intl.DateTimeFormat('en-IN', {
      timeZone: 'Asia/Kolkata',
      day: 'numeric',
      month: 'short',
      year: 'numeric',
      hour: 'numeric',
      minute: '2-digit',
      hour12: true,
    }).format(date) + ' IST'
  );
}

function valueHtml(field, data) {
  const v = data[field.name];
  if (!v) return `<span style="color:${MUTED}">Not provided</span>`;
  if (field.options || field.type === 'amount') return esc(data[`${field.name}Label`]);
  if (field.type === 'email') return `<a href="mailto:${esc(v)}" style="color:${INK};text-decoration:underline">${esc(v)}</a>`;
  if (field.type === 'phone') return `<a href="tel:${esc(v.replace(/[^\d+]/g, ''))}" style="color:${INK};text-decoration:underline">${esc(v)}</a>`;
  return esc(v);
}

/**
 * @param extras.attachment  { filename, cid, isImage, sizeLabel } for an uploaded file (payment screenshot)
 */
function buildEmail(form, data, submittedAt = new Date(), extras = {}) {
  const when = formatIST(submittedAt);
  const source = data.page || form.source;
  const attachment = extras.attachment;
  const firstName = data.name.split(' ')[0] || data.name;
  const subject = form.subject(data);
  const messageField = form.fields.find((f) => f.name === form.messageField);
  const detailFields = form.fields.filter((f) => f.name !== form.messageField && !f.hidden);
  const message = data[form.messageField] || '';
  const highlights = form.highlights(data).filter(Boolean);

  const replyHref =
    `mailto:${encodeURIComponent(data.email)}` +
    `?subject=${encodeURIComponent('Re: your enquiry to Gysta Global Solutions')}`;
  const phoneHref = data.phone ? `tel:${data.phone.replace(/[^\d+]/g, '')}` : '';

  const rows = detailFields
    .map(
      (f, i) => `
              <tr>
                <td style="padding:14px 16px 12px;width:38%;font:600 13px/1.4 Arial,Helvetica,sans-serif;color:${MUTED};background:#F7F9FC;${i ? `border-top:1px solid ${LINE};` : ''}vertical-align:top">${esc(f.label)}</td>
                <td style="padding:12px 16px;font:15px/1.45 Arial,Helvetica,sans-serif;color:${INK};${i ? `border-top:1px solid ${LINE};` : ''}vertical-align:top">${valueHtml(f, data)}</td>
              </tr>`
    )
    .join('');

  const chips = highlights
    .map(
      (h) =>
        `<span style="display:inline-block;margin:0 6px 6px 0;padding:6px 12px;border-radius:999px;background:${form.accentSoft};color:${form.accent};font:700 13px/1.2 Arial,Helvetica,sans-serif">${esc(h)}</span>`
    )
    .join('');

  const html = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light">
<title>${esc(subject)}</title>
</head>
<body style="margin:0;padding:0;background:#EEF1F6">
<div style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(form.tag)} enquiry from ${esc(data.name)}${highlights.length ? ' · ' + esc(highlights.join(' · ')) : ''}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#EEF1F6">
  <tr>
    <td align="center" style="padding:28px 12px">
      <table role="presentation" width="600" cellpadding="0" cellspacing="0" style="width:100%;max-width:600px;background:#FFFFFF;border-radius:14px;overflow:hidden;border:1px solid ${LINE}">

        <tr>
          <td style="background:${NAVY};padding:20px 28px;border-bottom:3px solid ${form.accent}">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
              <tr>
                <td style="vertical-align:middle">
                  <img src="cid:gysta-logo" width="44" height="45" alt="Gysta" style="display:inline-block;vertical-align:middle;border:0">
                  <span style="display:inline-block;vertical-align:middle;margin-left:10px">
                    <span style="display:block;font:700 18px/1 Georgia,'Times New Roman',serif;letter-spacing:2px;color:#F5F7FB">GYSTA</span>
                    <span style="display:block;margin-top:5px;font:700 9px/1 Arial,Helvetica,sans-serif;letter-spacing:2.5px;color:${GOLD}">GLOBAL SOLUTIONS</span>
                  </span>
                </td>
                <td align="right" style="vertical-align:middle">
                  <span style="display:inline-block;padding:7px 12px;border-radius:6px;background:${form.accent};color:#FFFFFF;font:700 11px/1 Arial,Helvetica,sans-serif;letter-spacing:1.5px">${esc(form.badge)}</span>
                </td>
              </tr>
            </table>
          </td>
        </tr>

        <tr>
          <td style="padding:28px 28px 8px">
            <div style="font:700 22px/1.3 Georgia,'Times New Roman',serif;color:${INK}">${esc(form.title)}</div>
            <div style="margin-top:6px;font:14px/1.5 Arial,Helvetica,sans-serif;color:${MUTED}">From <strong style="color:${INK}">${esc(data.name)}</strong> via the ${esc(source)} &middot; ${esc(when)}</div>
            ${chips ? `<div style="margin-top:16px">${chips}</div>` : ''}
          </td>
        </tr>

        <tr>
          <td style="padding:14px 28px 4px">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid ${LINE};border-radius:10px;border-collapse:separate;overflow:hidden">${rows}
            </table>
          </td>
        </tr>

${message ? `
        <tr>
          <td style="padding:18px 28px 6px">
            <div style="font:700 12px/1 Arial,Helvetica,sans-serif;letter-spacing:1.5px;color:${MUTED};text-transform:uppercase">${esc(messageField.label)}</div>
            <div style="margin-top:10px;padding:16px 18px;background:#F7F9FC;border-left:3px solid ${form.accent};border-radius:0 8px 8px 0;font:15px/1.6 Arial,Helvetica,sans-serif;color:${INK}">${nl2br(message)}</div>
          </td>
        </tr>
` : ''}${attachment ? `
        <tr>
          <td style="padding:18px 28px 6px">
            <div style="font:700 12px/1 Arial,Helvetica,sans-serif;letter-spacing:1.5px;color:${MUTED};text-transform:uppercase">Payment screenshot</div>
            ${attachment.isImage
              ? `<div style="margin-top:10px;padding:10px;background:#F7F9FC;border:1px solid ${LINE};border-radius:10px;text-align:center"><img src="cid:${esc(attachment.cid)}" alt="Payment screenshot" style="display:inline-block;max-width:100%;width:auto;max-height:640px;border-radius:6px;border:0"></div>`
              : ''}
            <div style="margin-top:8px;font:13px/1.5 Arial,Helvetica,sans-serif;color:${MUTED}">Attached: ${esc(attachment.filename)} (${esc(attachment.sizeLabel)})</div>
          </td>
        </tr>
` : ''}${form.notice ? `
        <tr>
          <td style="padding:16px 28px 0">
            <div style="padding:12px 16px;border-radius:8px;background:#FFF7E6;border:1px solid #F5D9A0;font:13px/1.55 Arial,Helvetica,sans-serif;color:#7A4B00"><strong>Before you confirm:</strong> ${esc(form.notice)}</div>
          </td>
        </tr>
` : ''}
        <tr>
          <td style="padding:22px 28px 28px">
            <a href="${replyHref}" style="display:inline-block;padding:12px 22px;border-radius:999px;background:${NAVY};color:#FFFFFF;font:700 14px/1 Arial,Helvetica,sans-serif;text-decoration:none">Reply to ${esc(firstName)}</a>
            ${phoneHref ? `<a href="${esc(phoneHref)}" style="display:inline-block;margin-left:8px;padding:11px 20px;border-radius:999px;border:1px solid ${NAVY};color:${NAVY};font:700 14px/1 Arial,Helvetica,sans-serif;text-decoration:none">Call ${esc(data.phone)}</a>` : ''}
          </td>
        </tr>

        <tr>
          <td style="padding:16px 28px;background:#F7F9FC;border-top:1px solid ${LINE};font:12px/1.6 Arial,Helvetica,sans-serif;color:${MUTED}">
            Sent automatically from the ${esc(source)} on the Gysta Global Solutions website.
            Replying to this email goes straight to ${esc(data.name)} &lt;${esc(data.email)}&gt;.
          </td>
        </tr>

      </table>
    </td>
  </tr>
</table>
</body>
</html>`;

  const width = Math.max(...detailFields.map((f) => f.label.length)) + 2;
  const textRows = detailFields
    .map((f) => {
      const v = f.options || f.type === 'amount' ? data[`${f.name}Label`] : data[f.name];
      return `${(f.label + ':').padEnd(width)} ${v || 'Not provided'}`;
    })
    .join('\n');

  const text = [
    `${form.title.toUpperCase()} — ${form.tag}`,
    `From ${data.name} via the ${source} · ${when}`,
    '',
    textRows,
    '',
    ...(message ? [`${messageField.label}:`, message, ''] : []),
    ...(attachment ? [`Payment screenshot attached: ${attachment.filename} (${attachment.sizeLabel})`, ''] : []),
    ...(form.notice ? [`Before you confirm: ${form.notice}`, ''] : []),
    '—',
    `Reply to this email to answer ${data.name} directly (${data.email}).`,
  ].join('\n');

  return { subject, html, text };
}

module.exports = { buildEmail, formatIST };
