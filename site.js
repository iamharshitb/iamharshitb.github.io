// Animations for both pages. Without this file, or if the visitor's device asks for less motion, everything simply shows in place.
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.documentElement.classList.add('moves');
  addEventListener('DOMContentLoaded', () => {
    const targets = '.pill, .card, h1 .switch, .talk h2, .linkedin';
    // Each part moves once, the first time it is scrolled into view.
    const seen = new IntersectionObserver(entries => {
      for (const e of entries) if (e.isIntersecting) { e.target.classList.add('seen'); seen.unobserve(e.target); }
    }, { rootMargin: '0px 0px -12% 0px', threshold: .15 });
    const watch = root => root.querySelectorAll(targets).forEach(el => {
      el.style.setProperty('--i', [...el.parentNode.children].indexOf(el) % 4);
      seen.observe(el);
    });
    watch(document);
    // The contact card plays again each time the visitor comes back to it.
    const talk = document.querySelector('.talk');
    if (talk) new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) { talk.querySelectorAll('.seen').forEach(el => el.classList.remove('seen')); watch(talk); }
    }).observe(talk);
    // The video cards arrive a moment later, from videos.json.
    const list = document.querySelector('#reel, #list');
    if (list) new MutationObserver(() => watch(list)).observe(list, { childList: true });
  });
}
