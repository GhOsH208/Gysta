'use strict';

/**
 * Payment screenshot uploads: kept in memory only (never written to disk), at most one
 * file of 5 MB. The file type is read from the file's own bytes, not from its name.
 */

const multer = require('multer');

const MAX_BYTES = 5 * 1024 * 1024;

const parser = multer({
  storage: multer.memoryStorage(),
  limits: { fileSize: MAX_BYTES, files: 1, fields: 30, fieldSize: 16 * 1024, parts: 40 },
});

/** Express middleware for a single optional file field; answers JSON on upload errors. */
function singleFile(field) {
  const handle = parser.single(field);
  return (req, res, next) =>
    handle(req, res, (err) => {
      if (!err) return next();
      const tooBig = err.code === 'LIMIT_FILE_SIZE';
      const msg = tooBig
        ? 'The screenshot is too large. Please upload a file under 5 MB.'
        : 'The file could not be uploaded. Please attach one PNG, JPG or PDF file under 5 MB.';
      res.status(tooBig ? 413 : 400).json({ ok: false, error: msg, errors: { [field]: msg } });
    });
}

const TYPES = [
  { ext: 'png', contentType: 'image/png', isImage: true, test: (b) => b.slice(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a])) },
  { ext: 'jpg', contentType: 'image/jpeg', isImage: true, test: (b) => b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff },
  { ext: 'webp', contentType: 'image/webp', isImage: false, test: (b) => b.toString('latin1', 0, 4) === 'RIFF' && b.toString('latin1', 8, 12) === 'WEBP' },
  { ext: 'pdf', contentType: 'application/pdf', isImage: false, test: (b) => b.toString('latin1', 0, 5) === '%PDF-' },
  {
    ext: 'heic', contentType: 'image/heic', isImage: false,
    test: (b) => b.toString('latin1', 4, 8) === 'ftyp' && ['heic', 'heix', 'hevc', 'heim', 'heis', 'mif1', 'msf1'].includes(b.toString('latin1', 8, 12)),
  },
];

/** Returns { ext, contentType, isImage } for a supported file, or null. */
function detectType(buffer) {
  if (!buffer || buffer.length < 12) return null;
  const t = TYPES.find((type) => type.test(buffer));
  return t ? { ext: t.ext, contentType: t.contentType, isImage: t.isImage } : null;
}

function slug(text) {
  return String(text || '')
    .normalize('NFKD')
    .replace(/[^\w\s-]/g, '')
    .trim()
    .replace(/[\s_]+/g, '-')
    .toLowerCase()
    .slice(0, 40) || 'customer';
}

/** Builds a safe file name such as payment-20261211-1830-ravi-kumar.png. */
function paymentFileName(name, ext, date = new Date()) {
  const p = new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Asia/Kolkata', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hour12: false,
  }).formatToParts(date).reduce((o, x) => ((o[x.type] = x.value), o), {});
  return `payment-${p.year}${p.month}${p.day}-${p.hour}${p.minute}-${slug(name)}.${ext}`;
}

module.exports = { singleFile, detectType, paymentFileName, MAX_BYTES };
