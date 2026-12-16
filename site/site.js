// Replaces the original React runtime: mobile menu toggle + inquiry forms that open the visitor's email app.
document.querySelectorAll('[aria-controls="site-menu"]').forEach((btn) => {
  btn.addEventListener('click', () => {
    const open = btn.getAttribute('aria-expanded') !== 'true';
    btn.setAttribute('aria-expanded', open);
    document.getElementById('site-menu').classList.toggle('hidden', !open);
    btn.querySelector('.sr-only').textContent = open ? 'Close menu' : 'Open menu';
  });
});

const LABELS = { name: 'Name', email: 'Email', phone: 'Phone', method: 'Preferred contact', category: 'Inquiry',
  time: 'Preferred time', organization: 'Organization', role: 'Role', interpreter: 'Interpreter requested',
  language: 'Language', dialect: 'Dialect', message: 'Message' };

document.querySelectorAll('main form, #main form').forEach((form) => {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const data = new FormData(form);
    const body = Object.entries(LABELS)
      .map(([k, label]) => [label, String(data.get(k) || '').trim()])
      .filter(([, v]) => v)
      .map(([label, v]) => `${label}: ${v}`)
      .join('\n');
    const subject = `The Therapy Effect — ${data.get('category') || 'general'}`;
    location.href = `mailto:info@thetherapyeffect.ca?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
});

// Phone sticky booking bar: show it only when no other booking button is on screen,
// so the visitor never sees two "Book" buttons at once.
(() => {
  const bar = document.querySelector('.fixed.inset-x-0.bottom-0');
  if (!bar || !('IntersectionObserver' in window)) return;
  const onScreen = new Set();
  const update = () => bar.classList.toggle('cta-away', onScreen.size > 0);
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => (e.isIntersecting ? onScreen.add(e.target) : onScreen.delete(e.target)));
    update();
  });
  document.querySelectorAll('a.btn[href*="janeapp"]').forEach((b) => { if (!bar.contains(b)) io.observe(b); });
})();
