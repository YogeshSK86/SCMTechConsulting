# scmtechconsulting.com – website

Website of **SCM Tech Consulting LLP**, Nashik, Maharashtra.
Static pages (fast, SEO-friendly) in `public/`, contact form API in `api/` – deploys on **Vercel** from GitHub.

## Structure

```
public/
  index.html              Home
  solutions.html          TMS, Export Control Tower, EXIM Control Tower
  logistics-data.html     Rail, ocean, road, customs and registration data sets
  auto-data-analytics.html Auto data, Power BI, Excel, SQL reporting
  industries.html         Industries served
  about.html              Company, founders, Nashik office
  contact.html            Contact form → info@scmtechconsulting.com
  404.html, sitemap.xml, robots.txt, favicon.svg
  assets/hero.jpg         ← THE ONE KEY IMAGE used on every page and in social shares
  assets/site.css         Design (colours, fonts, layout)
  assets/site.js          Menu + contact form
api/contact.js            Sends contact-form enquiries by email
build.py                  Optional: regenerates all pages from one file
vercel.json, package.json
```

## Change the main image

Replace `public/assets/hero.jpg` with your own picture **using the same file name**
(landscape, about 1600 × 700 px, under 300 KB). Every page updates automatically.

## Edit text

Either edit the `.html` files in `public/` directly, or edit `build.py` and run `python3 build.py`
(this keeps header, footer and SEO tags identical on every page).

## Deploy (GitHub → Vercel → GoDaddy)

1. **GitHub:** create a new repository (e.g. `scmtech-website`) and upload all files and folders
   (`api`, `public`, `README.md`, `build.py`, `package.json`, `vercel.json`).
2. **Vercel:** *Add New → Project → Import* the repository. Framework preset: **Other**. Click Deploy.
3. **Contact form email:** Vercel → Project → *Settings → Environment Variables*, add:

   | Name | Example value |
   |---|---|
   | `SMTP_HOST` | `smtpout.secureserver.net` (GoDaddy email) · `smtp.titan.email` (Titan) · `smtp.office365.com` (Microsoft 365) |
   | `SMTP_PORT` | `465` (or `587`) |
   | `SMTP_USER` | `info@scmtechconsulting.com` |
   | `SMTP_PASS` | mailbox password / app password |
   | `MAIL_TO`   | `info@scmtechconsulting.com` |

   Then *Deployments → Redeploy*. Test the form on `/contact`.
4. **Domain (GoDaddy):** Vercel → Project → *Settings → Domains* → add `scmtechconsulting.com` and
   `www.scmtechconsulting.com`. In GoDaddy → *DNS*, add the records Vercel shows, usually:
   - `A` record, Name `@`, Value `76.76.21.21`
   - `CNAME` record, Name `www`, Value `cname.vercel-dns.com`

   Keep the existing **MX** records (email) unchanged. SSL is issued automatically.

## After going live (SEO)

1. Add the site to **Google Search Console** (verify the domain via a GoDaddy DNS TXT record) and submit `https://scmtechconsulting.com/sitemap.xml`.
2. Create a **Google Business Profile** for SCM Tech Consulting LLP, Nashik – the strongest signal for local searches.
3. Add the website link to LinkedIn company page, IndiaMART/JustDial listings and email signatures.
4. Publish a short article every month (e.g. "How to reduce container detention", "Rail vs road from Nashik to JNPT").
