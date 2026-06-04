const express = require('express');
const cors = require('cors');
const nodemailer = require('nodemailer');

const app = express();
app.use(cors());
app.use(express.json());

const smtpUser = process.env.SMTP_USERNAME;
const smtpPass = process.env.SMTP_PASSWORD;

if (!smtpUser || !smtpPass) {
  console.error('CRITICAL: SMTP_USERNAME and SMTP_PASSWORD environment variables are required.');
  process.exit(1);
}

const transporter = nodemailer.createTransport({
  host: 'smtp.gmail.com',
  port: 587,
  secure: false,
  auth: {
    user: smtpUser,
    pass: smtpPass,
  },
});

app.post('/send-email', async (req, res) => {
  try {
    const { to, subject, body } = req.body;

    if (!to || !subject || !body) {
      return res.status(400).json({ success: false, error: 'Missing required fields: to, subject, body' });
    }

    await transporter.sendMail({
      from: '"Ghar Ka Khana" <gharkakhanasupport@gmail.com>',
      to,
      subject,
      text: body,
    });

    console.log(`Email sent to ${to}`);
    res.json({ success: true, message: `Email sent to ${to}` });
  } catch (error) {
    console.error('Email error:', error);
    res.status(500).json({ success: false, error: error.message });
  }
});

app.listen(3001, () => {
  console.log('GKK Email Server running on http://localhost:3001');
});
