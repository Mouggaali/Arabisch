// Bouwt content/zoekindex.json: een compacte index van alle woorden, grammaticaonderwerpen,
// lessen en werkwoorden, voor de zoekpagina (#/zoeken). Zo hoeft de app niet alle 228 lesbestanden
// (± 3,6 MB) te laden om te zoeken.  Gebruik:  node tools/build-search-index.mjs
// Wordt ook aangeroepen door tools/build-dist.mjs. Draai het opnieuw na het wijzigen van lesinhoud.

import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { pattern, rootKey } from '../js/core/arabic.js';
import { COURSES } from '../js/core/course.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const read = (p) => JSON.parse(readFileSync(join(root, p), 'utf8'));

export function buildSearchIndex({ base, id } = COURSES.fusha) {
  const cur = read(base + 'curriculum.json');
  const units = cur.jaren.flatMap((j) => j.periodes.flatMap((p) => p.eenheden)).filter((u) => u.bestand);
  const woorden = [], grammatica = [], lessen = [];
  for (const u of units) {
    const d = read(base + u.bestand);
    lessen.push([d.titel, d.thema || '', u.id, d.code, d.type]);
    for (const w of d.woorden) woorden.push([w.ar, w.tr, w.nl.join(' · '), w.soort || '', u.id, d.code, w.id, w.review ? 1 : 0, (w.wortel || []).join('')]);
    d.grammatica.forEach((g, i) => grammatica.push([g.titel, u.id, d.code, i]));
  }
  // Patroon (wazn) per woord met een wortel. Alleen patronen die minstens 3 keer voorkomen: een zeldzaam
  // patroon is bijna altijd een randgeval (assimilatie, uitgang, zwakke letter) en eerder verwarrend dan nuttig.
  const pats = woorden.map((w) => (w[8] && id === 'fusha' ? pattern(w[0], w[8]) : null));
  const freq = {};
  pats.forEach((p) => { if (p) freq[p] = (freq[p] || 0) + 1; });
  woorden.forEach((w, i) => w.push(pats[i] && freq[pats[i]] >= 3 ? pats[i] : ''));
  const werkwoorden = read(base + 'werkwoorden.json').werkwoorden.map((v) => [v.ar, v.tr, v.nl, v.id, v.groep || v.zwak || `vorm ${v.vorm || 1}`, rootKey((v.wortel || []).join(''))]);
  const index = {
    uitleg: 'GEGENEREERD door tools/build-search-index.mjs; niet met de hand bewerken.',
    velden: {
      woorden: ['ar', 'tr', 'nl', 'soort', 'eenheid', 'code', 'woordId', 'review', 'wortel', 'patroon'],
      grammatica: ['titel', 'eenheid', 'code', 'index'],
      lessen: ['titel', 'thema', 'eenheid', 'code', 'type'],
      werkwoorden: ['ar', 'tr', 'nl', 'id', 'soort', 'wortel'],
    },
    woorden, grammatica, lessen, werkwoorden,
  };
  writeFileSync(join(root, base, 'zoekindex.json'), JSON.stringify(index) + '\n');
  return { patronen: woorden.filter((w) => w[9]).length, woorden: woorden.length, grammatica: grammatica.length, lessen: lessen.length, werkwoorden: werkwoorden.length };
}

// ── Zinnen voor zinskaarten (cloze) ──────────────────────────────────────────────────────────────
// Bouwt content/zinnen.json: per woord hooguit 4 echte zinnen uit de voorbeelden van de grammatica en uit de
// leesteksten, waarin het woord voorkomt. De app laat een zin alleen zien als de les waar hij uit komt begonnen is.
//   { zinnen: [[ar, tr, nl, lesId]], woorden: { "<woord-id>": [[zinIndex, begin, lengte]] } }
// begin/lengte wijzen in `ar` het stuk aan dat je moet invullen (zonder voorvoegsel en leestekens).

// Voorvoegsels vóór de kern: وَ/فَ, dan بِ/كَ met lidwoord, of لِ (لِلْ = لِ + lidwoord).
const PREFIX_OK = /^[وف]?(?:[بك]?(?:ال)?|ل|لل)$/;
const DEFINITE = /(?:ال|لل)$/;
const MARK = /[ؐ-ًؚ-ٰٟۖ-ۭ]/;
const VOWEL = /[َُِْ]/g; // fatḥa, ḍamma, kasra, sukūn
const SHADDA = 'ّ';
const PUNCT = /[،؛؟.,!?:"«»()\-–—]/;

/** Een woord als rij eenheden { l: letter, m: tekens, v: klinkers, s: shadda, a: begin in de tekst }. */
function units(s) {
  const out = [];
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (ch === 'ـ') continue; // tatwīl
    if (MARK.test(ch)) {
      const u = out.at(-1);
      if (u) u.m += ch;
      continue;
    }
    out.push({ l: ch === 'ٱ' ? 'ا' : ch, m: '', a: i }); // alif waṣla telt als alif
  }
  for (const u of out) { u.v = (u.m.match(VOWEL) || []).join(''); u.s = u.m.includes(SHADDA); }
  return out;
}

/**
 * Kern van een woordkaart: eenheden zonder lidwoord, en of het woord bepaald is.
 * Null als het geen los woord is of te kort.
 */
function wordCore(ar) {
  const w = ar.replace(/[؟?!.،]/g, '').trim();
  if (!w || /\s/.test(w)) return null;
  let u = units(w);
  const def = u.length > 2 && u[0].l === 'ا' && u[1].l === 'ل';
  if (def) u = u.slice(2);
  return u.length >= 2 ? { u, def } : null;
}

/**
 * Past de kern op deze eenheden? Letters gelijk (hamzavormen tellen als verschillend); klinkers en shadda in de stam
 * moeten kloppen waar beide gevocaliseerd zijn. De laatste letter van de kern (naamvalsuitgang, of de klinker vóór ة)
 * en de shadda op de eerste letter (zonneletter na het lidwoord) tellen niet. Een vrouwelijke uitgang (ة) mag erachter.
 */
function sameCore(rest, core) {
  const n = core.length;
  if (rest.length !== n && !(rest.length === n + 1 && rest[n].l === 'ة')) return false;
  for (let i = 0; i < n; i++) {
    const a = rest[i], b = core[i];
    if (a.l !== b.l) return false;
    if (i === n - 1) continue;
    if (a.v && b.v && a.v !== b.v) return false;
    if (i > 0 && (a.v || a.s) && (b.v || b.s) && a.s !== b.s) return false;
  }
  return true;
}

/**
 * Zoek in een zin het token dat bij een woordkern hoort. Geeft [begin, lengte] in de oorspronkelijke zin
 * van het stuk zonder voorvoegsel en leestekens, of null.
 */
function findToken(sentence, { u: core, def }) {
  let pos = 0;
  for (const tok of sentence.split(' ')) {
    const start = pos;
    pos += tok.length + 1;
    let a = 0, b = tok.length;
    while (a < b && PUNCT.test(tok[a])) a++;
    while (b > a && PUNCT.test(tok[b - 1])) b--;
    const tu = units(tok.slice(a, b));
    for (let p = 0; p <= Math.min(4, tu.length - 2); p++) {
      const pre = tu.slice(0, p).map((x) => x.l).join('');
      if (!PREFIX_OK.test(pre)) continue;
      if (def && !DEFINITE.test(pre)) continue;
      if (!sameCore(tu.slice(p), core)) continue;
      const from = p ? tu[p].a : 0;
      return [start + a + from, b - a - from];
    }
  }
  return null;
}

export function buildSentences({ base, id } = COURSES.fusha) {
  const cur = read(base + 'curriculum.json');
  const units = cur.jaren.flatMap((j) => j.periodes.flatMap((p) => p.eenheden)).filter((u) => u.bestand);
  const order = Object.fromEntries(units.map((u, i) => [u.id, i]));
  const words = [];
  const sentences = []; // [ar, tr, nl, lesId]
  for (const u of units) {
    const d = read(base + u.bestand);
    if ((d.dialect || 'fusha') !== id) continue; // D-lessen in de Fusha-cursus overslaan
    for (const w of d.woorden) {
      const core = wordCore(w.ar);
      if (core) words.push({ id: w.id, core, les: u.id });
    }
    for (const g of d.grammatica) for (const b of g.blokken) {
      if (b.type !== 'voorbeelden') continue;
      for (const it of b.items) if (it.ar && it.nl && !it.review) sentences.push([it.ar, it.tr || '', it.nl, u.id]);
    }
  }
  for (const t of read(base + 'teksten/index.json').teksten) {
    const d = read(base + 'teksten/' + t.bestand);
    for (const z of d.zinnen) sentences.push([z.ar, z.tr || '', z.nl, t.naLes]);
  }
  // Zinnen uit de vroegste les eerst (die heeft de leerling het eerst gehad), daarna korte zinnen.
  const idx = sentences.map((_, i) => i).sort((a, b) =>
    (order[sentences[a][3]] ?? 999) - (order[sentences[b][3]] ?? 999) || sentences[a][0].length - sentences[b][0].length);
  const map = {};
  for (const w of words) {
    const hits = [];
    for (const i of idx) {
      if (sentences[i][0].split(' ').length < 3) continue; // te kort om het woord uit de zin af te leiden
      const f = findToken(sentences[i][0], w.core);
      if (f) hits.push([i, ...f]);
      if (hits.length >= 4) break;
    }
    if (hits.length) map[w.id] = hits;
  }
  // Alleen gebruikte zinnen bewaren, opnieuw genummerd.
  const used = [...new Set(Object.values(map).flat().map((h) => h[0]))].sort((a, b) => a - b);
  const renum = Object.fromEntries(used.map((i, n) => [i, n]));
  for (const id in map) map[id] = map[id].map(([i, s, l]) => [renum[i], s, l]);
  writeFileSync(join(root, base, 'zinnen.json'), JSON.stringify({
    uitleg: 'GEGENEREERD door tools/build-search-index.mjs; niet met de hand bewerken.',
    zinnen: used.map((i) => sentences[i]), woorden: map,
  }) + '\n');
  return { woorden: Object.keys(map).length, zinnen: used.length };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  for (const c of Object.values(COURSES)) {
  const n = buildSearchIndex(c);
  console.log(`${c.base}zoekindex.json: ${n.woorden} woorden (${n.patronen} met patroon), ${n.grammatica} grammaticaonderwerpen, ${n.lessen} eenheden, ${n.werkwoorden} werkwoorden.`);
  const z = buildSentences(c);
  console.log(`${c.base}zinnen.json: ${z.zinnen} zinnen voor ${z.woorden} woorden (zinskaarten).`);
}
}
