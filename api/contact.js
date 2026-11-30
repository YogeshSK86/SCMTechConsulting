// Vercel serverless function: receives the website contact form and emails it to info@scmtechconsulting.com
// Set these Environment Variables in Vercel → Project → Settings → Environment Variables:
//   SMTP_HOST   e.g. smtpout.secureserver.net (GoDaddy Workspace) | smtp.titan.email (Titan) | smtp.office365.com (Microsoft 365)
//   SMTP_PORT   465 (SSL) or 587 (STARTTLS)
//   SMTP_USER   the mailbox login, e.g. info@scmtechconsulting.com
//   SMTP_PASS   the mailbox password (or app password)
//   MAIL_TO     info@scmtechconsulting.com   (optional – this is the default)
const nodemailer = require('nodemailer');

const clean = (v, max) => String(v || '').replace(/[\r\n]+/g, ' ').trim().slice(0, max);

module.exports = async (req, res) => {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ ok: false, error: 'Method not allowed' });
  }
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch { b = {}; } }

  // Honeypot: real visitors never fill the hidden "website" field
  if (b.website) return res.status(200).json({ ok: true });

  const name = clean(b.name, 120);
  const email = clean(b.email, 160);
  const company = clean(b.company, 160);
  const phone = clean(b.phone, 40);
  const interest = clean(b.interest, 60);
  const message = String(b.message || '').trim().slice(0, 5000);

  if (!name || !message || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return res.status(400).json({ ok: false, error: 'Please provide name, a valid email and a message.' });
  }

  const port = Number(process.env.SMTP_PORT || 465);
  const transporter = nodemailer.createTransport({
    host: process.env.SMTP_HOST,
    port,
    secure: port === 465,
    auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS }
  });

  const to = process.env.MAIL_TO || 'info@scmtechconsulting.com';
  const text = [
    'New enquiry from scmtechconsulting.com',
    '',
    `Name:      ${name}`,
    `Company:   ${company || '-'}`,
    `Email:     ${email}`,
    `Phone:     ${phone || '-'}`,
    `Interest:  ${interest || '-'}`,
    '',
    'Message:',
    message
  ].join('\n');

  try {
    await transporter.sendMail({
      from: `"SCM Tech Website" <${process.env.SMTP_USER}>`,
      to,
      replyTo: `"${name}" <${email}>`,
      subject: `Website enquiry: ${interest || 'General'} – ${name}${company ? ' (' + company + ')' : ''}`,
      text
    });
    return res.status(200).json({ ok: true });
  } catch (err) {
    console.error('Mail error', err && err.message);
    return res.status(500).json({ ok: false, error: 'Mail could not be sent' });
  }
};
