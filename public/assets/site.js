{
  const btn = document.querySelector('.menu');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  const y = document.getElementById('yr');
  if (y) y.textContent = new Date().getFullYear();

  // Pre-select the interest from ?interest= in the URL (used by "Request a demo" buttons)
  const sel = document.getElementById('interest');
  const q = new URLSearchParams(location.search).get('interest');
  if (sel && q) {
    for (const o of sel.options) if (o.value === q) o.selected = true;
  }

  const form = document.getElementById('contact-form');
  if (form) {
    const msg = document.getElementById('form-msg');
    const show = (cls, text) => { msg.className = 'msg ' + cls; msg.textContent = text; };
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const data = Object.fromEntries(new FormData(form).entries());
      if (!data.name || !data.email || !data.message) {
        show('err', 'Please fill in your name, email and message.');
        return;
      }
      const b = form.querySelector('button[type=submit]');
      b.disabled = true; b.textContent = 'Sending…';
      try {
        const r = await fetch('/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(data)
        });
        const j = await r.json().catch(() => ({}));
        if (!r.ok || !j.ok) throw new Error(j.error || 'failed');
        form.reset();
        show('ok', 'Thank you. Your request has reached our team – we will reply within one working day.');
      } catch (err) {
        show('err', 'Sorry, the form could not be sent. Please email us at info@scmtechconsulting.com.');
      }
      b.disabled = false; b.textContent = 'Send request';
    });
  }
}
