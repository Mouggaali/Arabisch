// Keuzescherm: welke cursus open je? Verschijnt bij het openen van de app en via het merk linksboven (#/cursus).

import { h, icon, today } from '../core/util.js';
import { COURSES } from '../core/course.js';
import { store, course } from '../core/store.js';
import { content } from '../core/content.js';
import { meter } from '../ui/components.js';

/** Open een cursus. Een andere cursus vraagt om herladen: inhoud, voortgang en vervoeging horen bij de cursus. */
export function openCourse(id, hash = '#/vandaag') {
  sessionStorage.setItem('darb.gekozen', '1');
  store.chooseCourse(id);
  const same = id === course.id;
  if (location.hash !== hash) {
    if (same) { location.hash = hash; return; }
    history.replaceState(null, '', hash);
  }
  if (!same) location.reload();
}

export async function renderChoose(main) {
  const sizes = await Promise.all(Object.keys(COURSES).map((id) => content.courseSize(id).catch(() => null)));
  main.replaceChildren(
    h('div.page-head.choose-head', h('h1', 'Wat wil je leren?'), h('p', 'Elke cursus heeft een eigen leerplan, eigen flashcards en een eigen voortgang. Je kunt altijd wisselen.')),
    h('div.choose-grid', Object.values(COURSES).map((c, i) => card(c, sizes[i]))));
}

function card(c, size) {
  const state = store.peek(c.id);
  const lessen = Object.values(state?.lessen || {});
  const begonnen = lessen.length > 0;
  const af = lessen.filter((l) => l.onderdelen?.toets).length;
  const klaar = Object.values(state?.srs || {})
    .reduce((n, k) => n + (!k.isNew && k.due <= today() ? 1 : 0) + (k.actief && k.actief.due <= today() ? 1 : 0), 0);
  return h('button.panel.glass.choose-card', { type: 'button', dataset: { cursus: c.id }, onclick: () => openCourse(c.id) },
    h('span.choose-ar', { lang: 'ar', dir: 'rtl' }, c.ar),
    h('span.choose-name', c.voluit),
    h('span.soft', c.kort),
    h('span.choose-foot',
      size ? meter(af / size.totaal) : null,
      h('span.small.soft', begonnen && size
        ? `${af} van ${size.totaal} eenheden afgerond` + (klaar ? ` · ${klaar} kaarten klaar` : '')
        : c.doel),
      size && size.klaar < size.totaal ? h('span.small.soft', `In opbouw: ${size.klaar} van ${size.totaal} eenheden te openen`) : null,
      h('span.btn', begonnen ? 'Ga verder' : 'Begin', icon('arrow'))));
}
