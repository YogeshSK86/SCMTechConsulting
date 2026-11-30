// Builds every page of the website from content.json.
// Vercel runs this automatically on each deploy (see vercel.json → buildCommand).
// You normally never edit this file – change content.json instead.
const fs = require('fs');
const path = require('path');

const C = JSON.parse(fs.readFileSync(path.join(__dirname, 'content.json'), 'utf8'));
const S = C.settings;
const OUT = path.join(__dirname, 'public');

const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// Allows **bold** and [text](/link) inside content.json text
const fmt = (v) => esc(v)
  .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
  .replace(/\[(.+?)\]\(((?:\/|https:\/\/)[^)\s]*)\)/g, '<a href="$2">$1</a>');
const imgUrl = (u) => (!u ? '' : /^https?:\/\//.test(u) ? u : S.siteUrl + u);

const ICONS = {
  truck: '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
  tower: '<path d="M12 3v4M8 7h8l-1 4H9zM10 11l-2 10M14 11l2 10M7 21h10"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
  rail: '<rect x="5" y="3" width="14" height="13" rx="3"/><path d="M5 10h14M8 20l2-4M16 20l-2-4"/>',
  ship: '<path d="M3 17l2 4h14l2-4zM6 17V9h12v8M9 9V5h6v4"/>',
  chart: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  car: '<path d="M5 16l1.5-5h11L19 16M3 16h18v3H3zM7 19v2M17 19v2"/>',
  db: '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
  file: '<path d="M14 3H6v18h12V7zM14 3v4h4M9 13h6M9 17h6"/>',
  bell: '<path d="M6 16V11a6 6 0 1112 0v5l2 2H4zM10 20h4"/>',
  map: '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14"/>',
  cog: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/>'
};
const icon = (k) => (k && ICONS[k] ? `<div class="ico" aria-hidden="true"><svg viewBox="0 0 24 24">${ICONS[k]}</svg></div>` : '');
const LOGO = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="8" fill="#e6f5c8"/><path d="M7 22c5-9 10 4 20-8" stroke="#00463c" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="7" cy="22" r="3" fill="#ff6f59"/><circle cx="27" cy="14" r="3" fill="#00463c"/></svg>';

const secOpen = (s, inner) => `<section class="sec${s.style ? ' ' + s.style : ''}"${s.id ? ` id="${esc(s.id)}"` : ''}><div class="wrap">${inner}</div></section>`;
const heading = (s) => (s.heading ? `<h2>${fmt(s.heading)}</h2>` : '') + (s.intro ? `<p class="intro">${fmt(s.intro)}</p>` : '');
const ticks = (list) => `<ul class="ticks">${(list || []).map((t) => `<li>${fmt(t)}</li>`).join('')}</ul>`;
const btn = (b, cls = 'd') => (b ? `<a class="btn ${b.style || cls}" href="${esc(b.href)}">${esc(b.text)}</a>` : '');

const R = {
  hero: (s) => `<section class="hero"><div class="wrap"><div class="hgrid"><div>
<h1>${fmt(s.heading)}</h1><p class="lead">${fmt(s.text)}</p>
<div class="acts">${(s.buttons || []).map((b) => btn(b, 'p')).join('')}</div></div>
${s.tracker ? `<div class="track" aria-label="Example of a shipment timeline in the control tower"><p class="tk-h"><b>${esc(s.tracker.title)}</b><span>${esc(s.tracker.note || '')}</span></p><ol>${s.tracker.steps.map((t) => `<li class="${t.state === 'done' ? 'd' : t.state === 'alert' ? 'a' : ''}"><b>${esc(t.title)}</b><span>${esc(t.text)}</span></li>`).join('')}</ol></div>` : ''}
</div></div>${S.heroImage ? `<img class="hero-img" src="${esc(S.heroImage)}" alt="${esc(S.heroImageAlt)}" style="display:block;width:100%;height:auto" fetchpriority="high">` : '<div class="hero-pad"></div>'}</section>`,

  cards: (s) => secOpen(s, heading(s) + `<div class="g${s.cols || 3}" style="margin-top:26px">${s.items.map((c) => `<div class="card">${icon(c.icon)}<h3>${fmt(c.title)}</h3><p>${fmt(c.text)}</p>${c.link ? `<a class="more" href="${esc(c.link)}">${esc(c.linkText || 'Learn more →')}</a>` : ''}</div>`).join('')}</div>` + (s.note ? `<p class="intro" style="margin-top:22px">${fmt(s.note)}</p>` : '')),

  data: (s) => secOpen(s, heading(s) + `<div class="data" style="margin-top:26px">${C.datasets.map((d) => `<div><b>${esc(d.title)}</b><span>${fmt(d.text)}</span></div>`).join('')}</div>` + (s.button ? `<p style="margin-top:20px">${btn(s.button, 'p')}</p>` : '')),

  flow: (s) => secOpen(s, heading(s) + `<ol class="flow">${s.steps.map((t) => `<li><b>${esc(t.title)}</b>${fmt(t.text)}</li>`).join('')}</ol>`),

  industries: (s) => {
    const list = s.limit ? C.industries.slice(0, s.limit) : C.industries;
    return secOpen(s, heading(s) + `<div class="ind" style="margin-top:${s.heading ? 24 : 0}px">${list.map((i) => `<div><b>${esc(i.title)}</b><span>${fmt(i.text)}</span></div>`).join('')}</div>` + (s.link ? `<p style="margin-top:18px"><a class="more" href="${esc(s.link.href)}" style="font-weight:700">${esc(s.link.text)}</a></p>` : ''));
  },

  split: (s) => secOpen(s, `<div class="g2"><div>${icon(s.icon)}${heading(s)}${(s.paragraphs || []).map((p) => `<p>${fmt(p)}</p>`).join('')}${btn(s.button)}</div>
<div class="card">${s.cardTitle ? `<h3>${esc(s.cardTitle)}</h3>` : ''}${ticks(s.ticks)}${s.cardLink ? `<a class="more" href="${esc(s.cardLink.href)}">${esc(s.cardLink.text)}</a>` : ''}</div></div>`),

  table: (s) => secOpen(s, heading(s) + `<div class="scroll" style="margin-top:18px"><table><tr>${s.head.map((h) => `<th>${esc(h)}</th>`).join('')}</tr>${s.rows.map((r) => `<tr>${r.map((c) => `<td>${fmt(c)}</td>`).join('')}</tr>`).join('')}</table></div>`),

  founders: (s) => secOpen(s, heading(s) + `<div class="people" style="margin-top:22px">${C.founders.map((f) => `<div class="card person"><div class="avatar" aria-hidden="true">${esc(f.initials)}</div><div><h3>${esc(f.name)}</h3><p style="color:var(--mute);margin:0 0 6px">${esc(f.role)}</p><p>${fmt(f.bio)}</p></div></div>`).join('')}</div>`),

  office: (s) => secOpen(s, `<div class="g2"><div><h2>${esc(s.heading)}</h2><p class="intro">${esc(S.company)}<br>${esc(S.city)}, ${esc(S.state)}, ${esc(S.country)}</p><p>${fmt(s.text || '')}</p></div>
<div class="card"><h3>Write to us</h3><p>For demos, data samples, partnerships or careers:</p><p><a href="mailto:${esc(S.email)}" style="font-weight:700">${esc(S.email)}</a></p>${btn({ text: 'Contact form', href: '/contact' })}</div></div>`),

  contact: (s) => secOpen(s, `<div class="g2"><div class="card"><form class="cf" id="contact-form" novalidate>
<div><label for="name">Your name *</label><input id="name" name="name" autocomplete="name" required></div>
<div><label for="company">Company</label><input id="company" name="company" autocomplete="organization"></div>
<div><label for="email">Email *</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
<div class="w"><label for="interest">I am interested in</label><select id="interest" name="interest">${s.interests.map((i) => `<option>${esc(i)}</option>`).join('')}</select></div>
<div class="w"><label for="message">Message *</label><textarea id="message" name="message" required placeholder="Lanes, volumes, data you need or questions"></textarea></div>
<div class="hp" aria-hidden="true"><label for="website">Leave this empty</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
<div class="w"><button class="btn p" type="submit">Send request</button></div>
<div class="w msg" id="form-msg" role="status" aria-live="polite"></div>
</form></div>
<div><h2>Other ways to reach us</h2><p class="intro">Email: <a href="mailto:${esc(S.email)}" style="font-weight:700">${esc(S.email)}</a></p><p class="intro">Office: ${esc(S.company)}, ${esc(S.city)}, ${esc(S.state)}, ${esc(S.country)}</p>
<div class="card" style="margin-top:20px"><h3>${esc(s.nextTitle)}</h3>${ticks(s.next)}</div></div></div>`),

  cta: (s) => {
    const d = S.cta;
    const q = s.interest ? '?interest=' + encodeURIComponent(s.interest) : '';
    return `<section class="band-cta"><div class="wrap"><div><h2>${fmt(s.heading || d.heading)}</h2><p>${fmt(s.text || d.text)}</p></div><a class="btn d" href="/contact${q}">${esc(d.button)}</a></div></section>`;
  }
};

const org = {
  '@context': 'https://schema.org', '@type': 'ProfessionalService', name: S.company, alternateName: S.shortName,
  url: S.siteUrl, email: S.email, ...(S.heroImage ? { image: imgUrl(S.heroImage) } : {}), description: S.seoDescription,
  address: { '@type': 'PostalAddress', addressLocality: S.city, addressRegion: S.state, addressCountry: 'IN' },
  areaServed: 'IN', founder: C.founders.map((f) => ({ '@type': 'Person', name: f.name.replace(/^Mr\.?\s*/, '') })),
  knowsAbout: S.keywords
};

function render(p) {
  const url = S.siteUrl + (p.path === '/' ? '/' : p.path);
  const ld = [org];
  if (p.path === '/') ld.push({ '@context': 'https://schema.org', '@type': 'WebSite', name: S.company, url: S.siteUrl });
  if (p.crumb) ld.push({ '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: [
    { '@type': 'ListItem', position: 1, name: 'Home', item: S.siteUrl + '/' },
    { '@type': 'ListItem', position: 2, name: p.crumb, item: url }] });
  const lds = ld.map((x) => `<script type="application/ld+json">${JSON.stringify(x).replace(/</g, '\\u003c')}</script>`).join('');
  const nav = S.nav.map((n) => `<a href="${esc(n.href)}"${n.href === p.path ? ' aria-current="page"' : ''}>${esc(n.label)}</a>`).join('');
  const pimg = p.image || S.heroImage, palt = p.imageAlt || S.heroImageAlt;
  const head = p.pageHeading ? `<section class="phead"><div class="wrap"><div class="crumb"><a href="/">Home</a> / ${esc(p.crumb || '')}</div><h1>${fmt(p.pageHeading)}</h1><p>${fmt(p.pageLead || '')}</p></div></section>${pimg ? `<img class="strip" src="${esc(pimg)}" alt="${esc(palt)}" style="display:block;width:100%;height:auto">` : ''}` : '';
  const body = (p.sections || []).map((s) => (R[s.type] ? R[s.type](s) : '')).join('\n');
  const year = new Date().getFullYear();
  return `<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(p.title)}</title>
<meta name="description" content="${esc(p.description)}">
<link rel="canonical" href="${url}">
<meta name="robots" content="${p.noindex ? 'noindex' : 'index,follow'}">
<meta name="theme-color" content="#00463c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="${esc(S.company)}">
<meta property="og:title" content="${esc(p.title)}">
<meta property="og:description" content="${esc(p.description)}">
<meta property="og:url" content="${url}">
${imgUrl(p.image || S.heroImage) ? `<meta property="og:image" content="${esc(imgUrl(p.image || S.heroImage))}">` : ''}
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(p.title)}">
<meta name="twitter:description" content="${esc(p.description)}">
${imgUrl(p.image || S.heroImage) ? `<meta name="twitter:image" content="${esc(imgUrl(p.image || S.heroImage))}">` : ''}
<meta name="geo.region" content="IN-MH"><meta name="geo.placename" content="${esc(S.city)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
${lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr"><div class="wrap">
<a class="logo" href="/" aria-label="${esc(S.company)} home">${LOGO}<span>${esc(S.shortName)}<small>${esc(S.tagline)}</small></span></a>
<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">${nav}<a class="cta" href="/contact"${p.path === '/contact' ? ' aria-current="page"' : ''}>Contact us</a></nav>
</div></header>
<main id="main">
${head}
${body}
</main>
<footer class="ftr"><div class="wrap">
<div><a class="logo" href="/">${LOGO}<span>${esc(S.company)}</span></a><p style="margin-top:14px">${fmt(S.footerAbout)}</p></div>
<div><h3>Solutions</h3><ul>${S.footerSolutions.map((l) => `<li><a href="${esc(l.href)}">${esc(l.label)}</a></li>`).join('')}</ul></div>
<div><h3>Company</h3><ul><li><a href="/about">About &amp; founders</a></li><li><a href="/industries">Industries</a></li><li><a href="/contact">Contact</a></li><li><a href="/sitemap.xml">Sitemap</a></li></ul></div>
<div><h3>Office</h3><p style="margin:0">${esc(S.company)}<br>${esc(S.city)}, ${esc(S.state)}, ${esc(S.country)}<br><a href="mailto:${esc(S.email)}">${esc(S.email)}</a></p></div>
<div class="base">© ${year} ${esc(S.company)}, ${esc(S.city)}, ${esc(S.state)}. All rights reserved.</div>
</div></footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
`;
}

for (const p of C.pages) fs.writeFileSync(path.join(OUT, p.file), render(p));
fs.writeFileSync(path.join(OUT, '404.html'), render({ path: '/404', noindex: true, title: 'Page not found | ' + S.shortName, description: 'The page you are looking for does not exist.', pageHeading: 'Page not found', pageLead: 'The page may have moved. Go back to the [home page](/) or see [our solutions](/solutions).', crumb: 'Not found', sections: [] }));

const today = new Date().toISOString().slice(0, 10);
fs.writeFileSync(path.join(OUT, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  C.pages.map((p) => `  <url><loc>${S.siteUrl}${p.path === '/' ? '/' : p.path}</loc><lastmod>${today}</lastmod><priority>${p.path === '/' ? '1.0' : '0.8'}</priority></url>\n`).join('') + '</urlset>\n');
fs.writeFileSync(path.join(OUT, 'robots.txt'), `User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: ${S.siteUrl}/sitemap.xml\n`);
fs.writeFileSync(path.join(OUT, 'favicon.svg'), LOGO.replace('width="34" height="34" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''));
console.log('Built', C.pages.length + 1, 'pages from content.json');
