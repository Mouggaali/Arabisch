// Het lespad: verdeelt een les in korte stappen (een paar woorden, een stuk uitleg, meteen twee vragen, en door).
// Geen DOM en geen opslag. De stappen volgen uit het lesbestand; er is dus geen extra inhoud voor nodig.
//
// buildPath(les) → [{ key, soort, titel, … }]
//   w0, w1 …  soort 'woorden'     woorden: [kaart, …]   (hooguit 6; de twee vragen komen uit wordQuestions)
//   g0, g1 …  soort 'grammatica'  punt: { titel, blokken }, vragen: [item, …]
//   s0, s1 …  soort 'oefenen'     set (nummer), items: de vragen van de set die nog niet bij de uitleg gesteld zijn
//   t         soort 'toets'

import { stripMarks } from './arabic.js';
import { shuffle } from './util.js';

const PER_STAP = 5;
const VRAGEN = 2;

const AR_WORDS = /[ء-يٱگڤپ]{2,}/g;
const NL_WORDS = /[a-zà-ÿʾʿāīūəṣḍṭẓḥḫġšžǧṯḏ]{4,}/g;

/** Woorden (Arabisch zonder harakat, Nederlands en transliteratie in kleine letters) uit alle tekst van een waarde. */
function words(value) {
  const text = [];
  const collect = (v) => {
    if (typeof v === 'string') text.push(v);
    else if (Array.isArray(v)) v.forEach(collect);
    else if (v && typeof v === 'object') Object.entries(v).forEach(([k, x]) => { if (!['type', 'tag', 'woord', 'review'].includes(k)) collect(x); });
  };
  collect(value);
  const all = text.join(' ');
  return new Set([...(stripMarks(all).match(AR_WORDS) || []), ...(all.toLowerCase().match(NL_WORDS) || [])]);
}

/** Verdeel een lijst in stukken van ongeveer `size`, zonder een restje van een of twee. */
function chunk(list, size) {
  const n = Math.max(1, Math.round(list.length / size));
  return Array.from({ length: n }, (_, i) => list.slice(Math.round((i * list.length) / n), Math.round(((i + 1) * list.length) / n)));
}

/**
 * Kies bij elk grammaticapunt vragen uit de oefensets die over dat punt gaan. Een vraag hoort bij het punt waarmee hij
 * de meeste woorden deelt die niet in elk punt voorkomen. Vragen met woorden die in het pad pas later komen, vallen af,
 * en in elke set blijven minstens twee vragen over.
 */
function pickQuestions(lesson, order) {
  const points = lesson.grammatica.map((g) => words([g.titel, g.blokken]));
  const count = {};
  points.forEach((p) => p.forEach((w) => { count[w] = (count[w] || 0) + 1; }));
  const weight = (w) => (points.length === 1 ? 1 : 1 - count[w] / points.length) || 0;

  // Losse woorden die bij het grammaticapunt nog niet geweest zijn.
  const later = points.map((_, gi) => {
    const at = order.findIndex((s) => s.key === 'g' + gi);
    return new Set(order.slice(at).filter((s) => s.soort === 'woorden').flatMap((s) => s.woorden)
      .map((w) => stripMarks(w.ar).trim()).filter((w) => !w.includes(' ')));
  });

  const left = lesson.oefeningen.map((s) => s.items.length);
  const picked = points.map(() => []);
  const used = new Set();
  // Eerste ronde: alleen vragen die duidelijk bij één punt horen. Tweede ronde: vul punten aan die nog te weinig hebben.
  for (const [minimum, marge] of [[1, 1.25], [0.6, 0.6]]) {
    const candidates = [];
    lesson.oefeningen.forEach((set, si) => set.items.forEach((item, ii) => {
      const id = `${si}.${ii}`;
      if (['schrijven', 'koppelen'].includes(item.type) || used.has(id)) return;
      const own = words(item);
      const scores = points.map((p) => [...own].reduce((s, w) => s + (p.has(w) ? weight(w) : 0), 0));
      scores.forEach((score, gi) => {
        const rival = Math.max(0, ...scores.filter((_, i) => i !== gi));
        if (score < minimum || score < rival * marge || [...own].some((w) => later[gi].has(w))) return;
        candidates.push({ id, si, gi, item, score: score / Math.sqrt(own.size) });
      });
    }));
    candidates.sort((a, b) => b.score - a.score);
    const free = (c) => !used.has(c.id) && left[c.si] > 2;
    for (const c of candidates) {
      const mine = picked[c.gi];
      if (mine.length >= VRAGEN || !free(c)) continue;
      const other = (d) => d.gi === c.gi && d.item.type !== c.item.type && free(d);
      if (mine.some((p) => p.type === c.item.type) && candidates.some(other)) continue; // liever twee soorten vragen
      mine.push(c.item);
      used.add(c.id);
      left[c.si]--;
    }
  }
  return { picked, used };
}

export function buildPath(lesson) {
  const toets = { key: 't', soort: 'toets', titel: 'Toets' };
  if (!lesson.grammatica?.length && !lesson.woorden?.length) return [toets];

  // Woorden en uitleg om en om; de grammaticapunten gelijkmatig verdeeld over de groepjes woorden.
  const groups = lesson.woorden.length ? chunk(lesson.woorden, PER_STAP) : [];
  const order = [];
  let g = 0;
  const addPoint = () => { order.push({ key: 'g' + g, soort: 'grammatica', titel: lesson.grammatica[g].titel, punt: lesson.grammatica[g] }); g++; };
  groups.forEach((woorden, i) => {
    order.push({ key: 'w' + i, soort: 'woorden', titel: `Nieuwe woorden ${i + 1} van ${groups.length}`, woorden });
    while (g < Math.round(((i + 1) * lesson.grammatica.length) / groups.length)) addPoint();
  });
  while (g < lesson.grammatica.length) addPoint();

  const { picked, used } = pickQuestions(lesson, order);
  for (const s of order) if (s.soort === 'grammatica') s.vragen = picked[Number(s.key.slice(1))];

  const sets = lesson.oefeningen.map((s, i) => ({
    key: 's' + i, soort: 'oefenen', titel: s.titel, set: i, items: s.items.filter((_, k) => !used.has(`${i}.${k}`)),
  }));
  return [...order, ...sets, toets];
}

/* --------------------------------------------------- vragen uit de les zelf -- */
const same = (a, b) => {
  const nl = (w) => w.nl.map((x) => x.toLowerCase().replace(/\([^)]*\)/g, '').trim());
  return stripMarks(a.ar) === stripMarks(b.ar) || nl(a).some((x) => nl(b).includes(x));
};

function choice(vraag, juist, fout, extra) {
  const opties = [juist, ...fout];
  return { type: 'meerkeuze', vraag, opties, juist: 0, ...extra };
}

/** Twee vragen over de woorden die net getoond zijn: een keer herkennen, een keer het Arabisch kiezen. */
export function wordQuestions(step, lesson) {
  const [a, b] = shuffle(step.woorden);
  const others = (w) => {
    const out = [];
    // Afleiders eerst uit hetzelfde groepje, zodat je echt moet kiezen tussen wat je net zag.
    for (const x of [...shuffle(step.woorden), ...shuffle(lesson.woorden)]) {
      if (out.length === 3) break;
      if (![w, ...out].some((y) => same(x, y))) out.push(x);
    }
    return out;
  };
  const uitleg = (w) => `{ar|${w.ar}} (${w.tr}) betekent: ${w.nl.join(' · ')}.`;
  const nl = (w) => w.nl.slice(0, 2).join(' · ');
  const list = [choice('Wat betekent dit?', nl(a), others(a).map(nl), { ar: a.ar, tr: a.tr, woord: a.id, uitleg: uitleg(a) })];
  if (b) list.push(choice(`Hoe zeg je: **${nl(b)}**?`, b.ar, others(b).map((w) => w.ar), { woord: b.id, uitleg: uitleg(b) }));
  return list.filter((q) => q.opties.length > 1);
}

const examples = (punt) => punt.blokken.filter((b) => b.type === 'voorbeelden').flatMap((b) => b.items).filter((x) => x.ar && x.nl);

/** Vragen bij een grammaticapunt: eerst uit de oefensets, aangevuld met "wat betekent dit voorbeeld?". */
export function grammarQuestions(step, lesson) {
  const out = [...step.vragen];
  const mix = shuffle(examples(step.punt));
  // Afleiders uit dit punt, en als dat er te weinig zijn uit de andere punten van de les.
  const pool = [...shuffle(examples(step.punt)), ...shuffle(lesson.grammatica.flatMap(examples))];
  while (out.length < VRAGEN && mix.length) {
    const x = mix.pop();
    if (out.some((q) => q.ar === x.ar)) continue;
    const fout = [];
    for (const y of pool) {
      if (fout.length === 3) break;
      if (stripMarks(y.ar) !== stripMarks(x.ar) && ![x.nl, ...fout].includes(y.nl)) fout.push(y.nl);
    }
    if (fout.length < 2) break;
    out.push(choice('Wat betekent dit voorbeeld?', x.nl, fout, { ar: x.ar, tr: x.tr, uitleg: `{ar|${x.ar}} betekent: ${x.nl}` }));
  }
  return out;
}
