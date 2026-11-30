# scmtechconsulting.com

Website of **SCM Tech Consulting LLP**, Nashik, Maharashtra.

## You only manage two things

| What you want to change | Edit this |
|---|---|
| Any text: headings, services, founders, industries, data sets, email, SEO titles/descriptions, menu | **`content.json`** |
| Domain, redirects, build settings | **`vercel.json`** (rarely needed) |
| Pictures | replace a file in **`public/assets/`** with the same name (see table below) |

You never add or delete page files. When you save `content.json` on GitHub, Vercel rebuilds every page automatically in about a minute.

### Editing content.json on GitHub
1. Open the repository → click `content.json` → pencil icon (Edit).
2. Change the text between the quotes. Keep the quotes, commas and brackets as they are.
3. `**word**` makes **bold** text; `[text](/page)` makes a link.
4. Click **Commit changes**. The site updates after the Vercel deploy finishes.

If a commit breaks the JSON (e.g. a missing comma), Vercel shows the build as failed and the previous version stays online – just fix the line and commit again.

### Images (public/assets/)
| File | Used on |
|---|---|
| `hero.jpg` | Home page banner and About page; default share image |
| `port-connected.jpg` | Solutions |
| `port-aerial.jpg` | Logistics Data |
| `control-room.jpg` | Auto Data & Analytics |
| `ship-tracking.jpg` | Industries and Contact |

To swap a picture, upload a new file with the **same name** (wide shape, about 1900 × 830 px).
To use a different picture on a page, change that page's `"image"` line in `content.json`.

### Using your own image
Download any free photo (e.g. from pexels.com or unsplash.com – search "container ship", "port", "logistics"),
resize to about **2400 × 1050 px**, save as **hero.jpg**, and upload it to `public/assets/` (GitHub → Add file → Upload, same name replaces the old one).
Alternatively put a full image web address in `content.json` → `settings.heroImage`.

## Folder structure
```
content.json        ← all website text
vercel.json         ← Vercel settings (build runs build.js)
build.js            ← turns content.json into the pages (do not edit)
api/contact.js      ← emails contact-form enquiries to info@scmtechconsulting.com
public/assets/      ← hero.jpg, site.css, site.js
```

## One-time setup
1. **GitHub:** upload all files and folders of this project to a repository.
2. **Vercel:** Add New → Project → import the repository → Deploy (framework preset "Other").
3. **Contact form email:** Vercel → Settings → Environment Variables:
   `SMTP_HOST` (GoDaddy email: `smtpout.secureserver.net` · Titan: `smtp.titan.email` · Microsoft 365: `smtp.office365.com`),
   `SMTP_PORT` = `465`, `SMTP_USER` = `info@scmtechconsulting.com`, `SMTP_PASS` = mailbox password,
   `MAIL_TO` = `info@scmtechconsulting.com`. Then Redeploy and test `/contact`.
4. **GoDaddy domain:** Vercel → Settings → Domains → add `scmtechconsulting.com` and `www.scmtechconsulting.com`.
   In GoDaddy DNS: `A` record `@` → `76.76.21.21`; `CNAME` `www` → `cname.vercel-dns.com`. Do not change MX (email) records.

## SEO after launch
- Google Search Console: verify the domain (TXT record in GoDaddy) and submit `/sitemap.xml`.
- Google Business Profile for SCM Tech Consulting LLP, Nashik.
- Link the site from LinkedIn, IndiaMART/JustDial and email signatures.
