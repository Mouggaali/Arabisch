// Thema (licht/donker) en sfeer (per cursus) op <html>: data-theme en data-cursus. css/app.css hangt daar alle kleuren aan.
// 'auto' volgt het systeem (prefers-color-scheme), ook als dat tijdens het gebruik verandert.

import { store, course } from '../core/store.js';

const dark = window.matchMedia('(prefers-color-scheme: dark)');

export function applyTheme() {
  const t = store.settings.thema;
  const root = document.documentElement;
  root.dataset.cursus = course.id;
  root.dataset.theme = t === 'donker' || (t !== 'licht' && dark.matches) ? 'dark' : 'light';
  // De balk van de telefoon in de kleur van de pagina.
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', getComputedStyle(root).getPropertyValue('--sc-canvas').trim());
}

dark.addEventListener('change', applyTheme);
