// Oefenen: alles wat je los van de les kunt doen, op één plek.

import { h, icon, bidi } from '../core/util.js';
import { content } from '../core/content.js';
import { store } from '../core/store.js';
import { dueToday } from '../core/srs.js';
import { weakTags, unitStatus } from './progress-model.js';

export async function renderPractice(main) {
  const [c, texts, verbs] = await Promise.all([content.curriculum(), content.texts().catch(() => []), content.verbs()]);
  const herkennen = dueToday().length;
  const actief = dueToday({ dir: 'actief' }).length;
  const weak = weakTags(3);
  const af = (t) => { const u = c.index.get(t.naLes); return u && unitStatus(u).key === 'afgerond'; };
  const tekst = texts.find((t) => !store.state.teksten?.[t.id] && af(t));

  main.replaceChildren(
    h('div.page-head', h('h1', 'Oefenen'), h('p', 'Extra oefening naast je les. Je mag hier alles in elke volgorde doen.')),
    h('ul.practice',
      row('#/kaarten', 'cards', 'Flashcards',
        herkennen + actief ? `${herkennen} om te herkennen, ${actief} om zelf te geven` : 'Niets te herhalen. Nieuwe woorden komen uit je lessen.',
        herkennen + actief || null),
      row('#/trainer', 'verb', 'Werkwoorden', `Vervoeg ${verbs.werkwoorden.length} werkwoorden in alle personen`),
      texts.length ? row(tekst ? `#/lezen/${tekst.id}` : '#/lezen', 'read', 'Leesteksten',
        tekst ? `Nieuw voor jou: ${tekst.titel}` : `${texts.length} teksten met alleen woorden uit de lessen`, null, tekst ? ['#/lezen', 'Alle teksten'] : null) : null,
      row('#/herhalen', 'dumbbell', 'Zwakke plekken',
        weak.length ? weak.map((t) => content.tagLabel(t.tag)).join(', ') : 'Nog geen duidelijke zwakke punten', weak.length || null),
      row('#/zoeken', 'search', 'Woordenboek', 'Zoek een woord, een wortel of een stuk uitleg')));
}

function row(href, ic, titel, kort, badge, extra) {
  return h('li',
    h('a.practice-row', { href }, h('span.practice-icon', icon(ic)),
      h('span', h('b', titel), h('small', { html: bidi(kort) })),
      badge ? h('span.badge', String(badge > 99 ? '99+' : badge)) : icon('arrow')),
    extra ? h('a.practice-extra', { href: extra[0] }, extra[1]) : null);
}
