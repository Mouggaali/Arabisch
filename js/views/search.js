// Zoeken en woordenboek: alle woorden, grammaticaonderwerpen, lessen en werkwoorden.
// Route: #/zoeken  of  #/zoeken/<zoekterm>. Werkt met content/zoekindex.json (tools/build-search-index.mjs).
// Woordfamilie: #/wortel/<letters> (renderRoot) toont alle woorden met die wortel, met hun patroon (wazn).
// Arabisch zoekt zonder harakat (alif-, hamza-, ى- en ة-varianten gelijk), transliteratie en Nederlands
// zonder hoofdletters en accenten.

import { h, icon, rich, bidi } from '../core/util.js';
import { content } from '../core/content.js';
import { course } from '../core/store.js';
import { isArabic, searchKeyAr, searchKeyLat, rootKey, looksLikeRoot } from '../core/arabic.js';
import { ar, tr, playButton, reviewFlag, rootChip, rootLetters } from '../ui/components.js';
import { unitStatus } from './progress-model.js';
import { keyboard } from '../ui/keyboard.js';
import { lightPart } from '../ui/world.js';

const MAX = { woorden: 60, grammatica: 20, lessen: 12, werkwoorden: 10 };
let prepared = null;

/** Zoeksleutels één keer per sessie voorbereiden. */
async function prepare() {
  if (prepared) return prepared;
  const idx = await content.searchIndex();
  prepared = {
    woorden: idx.woorden.map(([a, t, nl, soort, unit, code, id, review, root = '', pat = '']) => ({
      a, t, nl, soort, unit, code, id, review, root, pat,
      ka: searchKeyAr(a), kt: searchKeyLat(t), kn: searchKeyLat(nl),
    })),
    grammatica: idx.grammatica.map(([titel, unit, code, i]) => ({ titel, unit, code, i, k: searchKeyLat(titel), ka: searchKeyAr(titel) })),
    lessen: idx.lessen.map(([titel, thema, unit, code, type]) => ({ titel, thema, unit, code, type, k: searchKeyLat(`${code} ${titel} ${thema}`) })),
    werkwoorden: idx.werkwoorden.map(([a, t, nl, id, soort, root = '']) => ({ a, t, nl, id, soort, root, ka: searchKeyAr(a), kt: searchKeyLat(t), kn: searchKeyLat(nl) })),
  };
  return prepared;
}

/** 3 = exact, 2 = begint ermee (of heel woord), 1 = komt erin voor, 0 = geen treffer. */
function rank(hay, q) {
  if (!hay || !q) return 0;
  if (hay === q) return 3;
  if (hay.startsWith(q)) return 2;
  const i = hay.indexOf(q);
  if (i < 0) return 0;
  return /[\s·,;(/]/.test(hay[i - 1]) ? 2 : 1;
}

function search(data, raw) {
  const arabic = isArabic(raw);
  const q = arabic ? searchKeyAr(raw) : searchKeyLat(raw);
  if (!q) return null;
  const pick = (list, score, max) => list
    .map((x) => [score(x), x]).filter(([s]) => s > 0)
    .sort((a, b) => b[0] - a[0]).slice(0, max).map(([, x]) => x);
  const wordScore = (w) => (arabic ? rank(w.ka, q) : Math.max(rank(w.kt, q), rank(w.kn, q)));
  return {
    q, arabic,
    woorden: pick(data.woorden, wordScore, MAX.woorden),
    werkwoorden: pick(data.werkwoorden, wordScore, MAX.werkwoorden),
    grammatica: pick(data.grammatica, (g) => (arabic ? rank(g.ka, q) : rank(g.k, q)), MAX.grammatica),
    lessen: arabic ? [] : pick(data.lessen, (l) => rank(l.k, q), MAX.lessen),
    totaalWoorden: data.woorden.filter((w) => wordScore(w) > 0).length,
  };
}

export async function renderSearch(main, [term = '']) {
  const data = await prepare();
  const initial = decodeURIComponent(term);

  const input = h('input', {
    type: 'search', value: initial, dir: 'auto', autocomplete: 'off', spellcheck: 'false',
    placeholder: 'Zoek in het Arabisch, de transliteratie of het Nederlands…', 'aria-label': 'Zoekterm',
  });
  const kbBtn = h('button.icon-btn', { type: 'button', title: 'Arabisch toetsenbord', 'aria-label': 'Arabisch toetsenbord', onmousedown: (e) => e.preventDefault(), onclick: () => keyboard.toggle(input) }, icon('kbd'));
  const field = h('div.answer-field.search-field', icon('search'), input, kbBtn);
  const results = h('div');

  main.replaceChildren(
    h('div.page-head', h('h1', 'Zoeken'),
      h('p', `Woordenboek van de hele cursus: ${data.woorden.length} woorden, ${data.grammatica.length} grammaticaonderwerpen, ${data.lessen.length} eenheden en ${data.werkwoorden.length} werkwoorden.`)),
    h('section.panel.glass', { style: { marginBottom: '18px' } }, field),
    results);
  requestAnimationFrame(() => lightPart('woordenschat', results));

  let timer = null;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      // Zoekterm in de adresbalk zonder de pagina opnieuw op te bouwen.
      history.replaceState(null, '', '#/zoeken/' + encodeURIComponent(input.value.trim()));
      show();
    }, 150);
  });

  function show() {
    const r = search(data, input.value);
    if (!r) {
      results.replaceChildren(h('section.panel.glass', h('div.empty',
        h('p', 'Typ een woord om te zoeken. Voorbeelden:'),
        h('div.btn-row', { style: { justifyContent: 'center' } },
          (course.id === 'darija' ? ['لاباس', 'smiyti', 'goed', 'begroeten'] : ['كتاب', 'kitāb', 'huis', 'iḍāfa', 'gebiedende wijs']).map((v) =>
            h('button.btn.btn--ghost.btn--small', { type: 'button', onclick: () => { input.value = v; input.dispatchEvent(new Event('input')); } }, isArabic(v) ? ar(v) : v))))));
      return;
    }
    const sections = [];
    if (looksLikeRoot(input.value)) {
      const key = rootKey(input.value);
      const fam = family(data, key);
      sections.push(h('section.panel.glass.root-card',
        h('div', h('h2', { style: { margin: 0 } }, 'Wortel ', ar(rootLetters(key))),
          h('p.soft.small', { style: { margin: '4px 0 0' } }, fam.total ? `${fam.total} woorden in de cursus met deze wortel.` : 'Geen woorden met deze wortel in de cursus.')),
        fam.total ? h('a.btn', { href: '#/wortel/' + encodeURIComponent(key) }, 'Woordfamilie', icon('arrow')) : ''));
    }
    if (r.woorden.length) {
      sections.push(h('section.panel.glass',
        h('h2', r.totaalWoorden > r.woorden.length ? `Woorden (${r.woorden.length} van ${r.totaalWoorden})` : `Woorden (${r.woorden.length})`),
        h('ul.list.rows', r.woorden.map(wordRow))));
    }
    if (r.werkwoorden.length) {
      sections.push(h('section.panel.glass',
        h('h2', `In de vervoegingstrainer (${r.werkwoorden.length})`),
        h('ul.list.rows', r.werkwoorden.map((v) => h('li.kv',
          h('div', { style: { display: 'flex', gap: '10px', alignItems: 'center' } }, ar(v.a), tr(v.t)),
          h('span.soft', `${v.nl} · ${v.soort}`),
          h('a.btn.btn--ghost.btn--small', { href: '#/trainer/' + v.id }, icon('verb'), 'Oefenen'))))));
    }
    if (r.grammatica.length) {
      sections.push(h('section.panel.glass',
        h('h2', `Grammatica (${r.grammatica.length})`),
        h('ul.list.rows', r.grammatica.map((g) => h('li',
          h('a.result-link', { href: `#/les/${g.unit}/grammatica/${g.i}` },
            h('span.code', g.code), h('span', { html: bidi(g.titel) })))))));
    }
    if (r.lessen.length) {
      sections.push(h('section.panel.glass',
        h('h2', `Lessen (${r.lessen.length})`),
        h('ul.list.rows', r.lessen.map((l) => h('li',
          h('a.result-link', { href: `#/les/${l.unit}` },
            h('span.code', l.code), h('span', h('b', l.titel), l.thema ? h('span.soft', { html: ' · ' + rich(l.thema) }) : null)))))));
    }
    results.replaceChildren(...(sections.length ? sections
      : [h('section.panel.glass', h('div.empty', h('p', 'Niets gevonden voor ', h('b', input.value.trim()), '.'),
        h('p.small', r.arabic ? 'Zoek eventueel op een deel van het woord of zonder lidwoord (ال).' : 'Probeer een ander woord, of zoek in het Arabisch of de transliteratie.')))]));
  }

  show();
  input.focus();
}

function wordRow(w) {
  return h('li.word-row.row-hit',
    playButton(w.a),
    h('div', { style: { textAlign: 'right' } }, ar(w.a, 'lg'), h('div', tr(w.t))),
    h('div.nl-wrap',
      h('span.nl', w.nl),
      h('a.note', { href: `#/les/${w.unit}/woorden/${w.id}` }, `${w.code} · ${w.soort}`),
      w.root ? rootChip(w.root) : null),
    h('div', w.review ? reviewFlag({ note: 'Zie de controlelijst' }) : ''));
}


/* ------------------------------------------------------------------ woordfamilie (wortel) -- */

const GROUPS = [
  ['Werkwoorden', (s) => /^werkwoord/.test(s)],
  ['Maṣdars (naamwoord van de handeling)', (s) => /maṣdar/.test(s)],
  ['Deelwoorden', (s) => /deelwoord/.test(s)],
  ['Bijvoeglijke naamwoorden', (s) => /bijvoeglijk|trap/.test(s) && !/zelfstandig/.test(s)],
  ['Meervouden', (s) => /meervoud|\(mv/.test(s)],
  ['Zelfstandige naamwoorden en overige', () => true],
];

/** Alle woorden en trainer-werkwoorden met een wortel. */
function family(data, key) {
  const woorden = data.woorden.filter((w) => w.root === key);
  const werkwoorden = data.werkwoorden.filter((v) => v.root === key);
  return { woorden, werkwoorden, total: woorden.length };
}

/** Woorden met een wortel (voor de selftest): sleutel → aantal. */
export async function rootCounts() {
  const data = await prepare();
  const out = {};
  data.woorden.forEach((w) => { if (w.root) out[w.root] = (out[w.root] || 0) + 1; });
  return out;
}

export async function renderRoot(main, [param = '']) {
  const [data, cur] = await Promise.all([prepare(), content.curriculum()]);
  const key = rootKey(decodeURIComponent(param));
  const fam = family(data, key);
  const letters = rootLetters(key);
  if (!fam.total && !fam.werkwoorden.length) {
    main.replaceChildren(h('section.panel.glass',
      h('h1', 'Woordfamilie ', ar(letters)),
      h('p.soft', 'Er zijn geen woorden met deze wortel in de cursus. Schrijf de wortel zonder harakat, bijvoorbeeld ', ar('ك ت ب'), '.'),
      h('a.btn', { href: '#/zoeken' }, icon('search'), 'Zoeken')));
    return;
  }
  // Basisbetekenis: het werkwoord van vorm I uit de trainer, anders het eerste werkwoord uit de lessen.
  const v1 = fam.werkwoorden.find((v) => v.soort === 'vorm 1') || fam.werkwoorden[0];
  const verbWord = fam.woorden.find((w) => /^werkwoord/.test(w.soort));
  const meaning = v1 ? v1.nl : verbWord ? verbWord.nl.split(' · ')[0] : '';
  const later = (w) => {
    const u = cur.index.get(w.unit);
    return Boolean(u) && unitStatus(u).key === 'nieuw';
  };
  const groups = [];
  const rest = [...fam.woorden];
  for (const [label, test] of GROUPS) {
    const list = rest.filter((w) => test(w.soort || ''));
    list.forEach((w) => rest.splice(rest.indexOf(w), 1));
    if (list.length) groups.push([label, list]);
  }
  const list = h('div');
  main.replaceChildren(
    h('header.panel.glass.lesson-head',
      h('div',
        h('div.code', 'Woordfamilie'),
        h('h1', { style: { marginTop: '4px' } }, ar(letters.split(' ').join(' ـ '), 'xl')),
        meaning ? h('p.soft', { style: { margin: '4px 0 0' } }, `Basisbetekenis: ${meaning}`) : null,
        h('p.soft.small', { style: { margin: '6px 0 0' }, html: rich(
          `${fam.total} ${fam.total === 1 ? 'woord' : 'woorden'} in de cursus. Het patroon toont de vorm van een woord met {ar|ف ع ل} in plaats van de wortelletters.`) }))),
    fam.werkwoorden.length ? h('section.panel.glass', { style: { marginTop: '18px' } },
      h('h2', 'In de vervoegingstrainer'),
      h('ul.list.rows', fam.werkwoorden.map((v) => h('li.kv',
        h('div', { style: { display: 'flex', gap: '10px', alignItems: 'center' } }, ar(v.a), tr(v.t)),
        h('span.soft', `${v.nl} · ${v.soort}`),
        h('a.btn.btn--ghost.btn--small', { href: '#/trainer/' + v.id }, icon('verb'), 'Vervoegen'))))) : '',
    list);
  list.append(...groups.map(([label, words]) => h('section.panel.glass', { style: { marginTop: '18px' } },
    h('h2', `${label} (${words.length})`),
    h('ul.list.rows', words.map((w) => familyRow(w, later(w)))))));
  requestAnimationFrame(() => lightPart('woordenschat', list));
}

function familyRow(w, notYet) {
  return h('li.word-row.row-hit' + (notYet ? '.is-later' : ''), { dataset: { root: w.root } },
    playButton(w.a),
    h('div', { style: { textAlign: 'right' } }, ar(w.a, 'lg'), h('div', tr(w.t))),
    h('div.nl-wrap',
      h('span.nl', w.nl),
      h('a.note', { href: `#/les/${w.unit}/woorden/${w.id}` }, `${w.code} · ${w.soort}${notYet ? ' · nog niet gehad' : ''}`)),
    h('div', w.pat ? h('span.pattern', { lang: 'ar', dir: 'rtl', title: 'Patroon (wazn)' }, w.pat) : '', w.review ? reviewFlag({ note: 'Zie de controlelijst' }) : ''));
}
