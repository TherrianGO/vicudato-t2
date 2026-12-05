const navigation = document.querySelector('.story-nav');
const entries = Array.from(navigation.querySelectorAll('a'), (link) => ({
  link,
  heading: document.getElementById(link.hash.slice(1)),
}));
const page = document.documentElement;
let current = entries[0];
let framePending = false;

function updateNavigation() {
  framePending = false;
  const scrollRange = page.scrollHeight - page.clientHeight;
  const progress = scrollRange > 0 ? Math.min(1, Math.max(0, window.scrollY / scrollRange)) : 0;
  navigation.style.setProperty('--story-progress', progress);

  const readingLine = navigation.getBoundingClientRect().bottom + 32;
  let active = entries[0];
  for (const entry of entries) {
    if (entry.heading.getBoundingClientRect().top <= readingLine) {
      active = entry;
    }
  }
  if (scrollRange > 0 && window.scrollY >= scrollRange - 1) {
    active = entries[entries.length - 1];
  }
  if (active !== current) {
    current.link.removeAttribute('aria-current');
    active.link.setAttribute('aria-current', 'location');
    current = active;
  }
}

function scheduleNavigationUpdate() {
  if (!framePending) {
    framePending = true;
    requestAnimationFrame(updateNavigation);
  }
}

window.addEventListener('scroll', scheduleNavigationUpdate, { passive: true });
window.addEventListener('resize', scheduleNavigationUpdate);
window.addEventListener('pageshow', scheduleNavigationUpdate);
updateNavigation();

const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
if ('IntersectionObserver' in window && !motionPreference.matches) {
  const reveal = new IntersectionObserver((items) => {
    for (const item of items) {
      if (item.isIntersecting) {
        reveal.unobserve(item.target);
        if (!motionPreference.matches) {
          item.target.animate(
            [{ opacity: .72, transform: 'translateY(12px)' }, { opacity: 1, transform: 'translateY(0)' }],
            { duration: 320, easing: 'ease-out' },
          );
        }
      }
    }
  }, { threshold: .12 });

  document.querySelectorAll('.story-details, .storyboard-scene, .story-notes dl').forEach((element) => {
    if (element.getBoundingClientRect().top >= page.clientHeight) {
      reveal.observe(element);
    }
  });
}
