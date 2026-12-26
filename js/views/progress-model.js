// Afgeleide voortgangscijfers uit store + curriculum. Geen DOM.

import { store, course } from '../core/store.js';
import { allCards, stage, stageActief, dueCount } from '../core/srs.js';
import { buildPath } from '../core/path.js';
import { today, daysBetween, shuffle } from '../core/util.js';

/** Tempo van het leerplan in eenheden per kalenderweek (per cursus, zie course.js). */
export const PACE = course.tempo;

export function unitStatus(u) {
  if (!u.bestand) return { key: 'gepland', label: 'nog uit te werken' };
  const l = store.state.lessen[u.id];
  if (!l) return { key: 'nieuw', label: 'nieuw' };
  if (l.onderdelen.toets) return { key: 'afgerond', label: 'afgerond' };
  const n = ['woorden', 'grammatica', 'oefeningen'].filter((p) => l.onderdelen[p]).length;
  return { key: 'bezig', label: n || l.pad?.length ? 'bezig' : 'begonnen' };
}

/** Is een stap van het lespad klaar? Ook als hetzelfde onderdeel al via de naslag gedaan is (of vóór het lespad bestond). */
export function stepDone(id, step) {
  const l = store.state.lessen[id];
  if (!l) return false;
  if (l.pad?.includes(step.key)) return true;
  if (step.soort === 'oefenen') return l.sets?.[step.set] != null;
  return Boolean(l.onderdelen[step.soort]);
}

/** Het lespad met de stand: { steps, done: aantal, next: eerste stap die nog niet klaar is }. */
export function pathState(lesson) {
  const steps = buildPath(lesson);
  const next = steps.find((s) => !stepDone(lesson.id, s)) || null;
  return { steps, next, done: steps.filter((s) => stepDone(lesson.id, s)).length };
}

/** De eenheid waar je nu bent: de eerste die nog niet afgerond is. */
export function currentUnit(curriculum) {
  return curriculum.order.find((u) => u.bestand && unitStatus(u).key !== 'afgerond') || null;
}

const LES_PER_DAG = 5; // stappen van het lespad: ± 1,5 eenheid per week bij 4 à 5 oefendagen

/**
 * Het plan voor vandaag, in vaste volgorde: kaarten herhalen, verder met de les, zwakke plekken.
 * Elke stap: { key, titel, kort, href, klaar }. Stappen waar niets te doen valt, ontbreken.
 */
export function todayPlan(curriculum) {
  const d = store.state.dagen[today()] || {};
  const plan = [];
  const due = dueCount();
  const kaarten = d.kaarten || 0;
  const genoeg = kaarten >= Math.max(1, store.settings.dagdoel || 20);
  if (due || kaarten) {
    plan.push({ key: 'kaarten', titel: 'Kaarten herhalen', kort: due ? `${due} ${due === 1 ? 'kaart staat' : 'kaarten staan'} klaar` : 'alles herhaald', href: '#/kaarten', klaar: !due || genoeg });
  }
  const u = currentUnit(curriculum);
  if (u) plan.push({ key: 'les', titel: `${u.code} ${u.titel}`, kort: unitStatus(u).key === 'nieuw' ? 'nieuwe les' : 'verder waar je was', href: `#/les/${u.id}`, klaar: (d.stappen || 0) >= LES_PER_DAG });
  const weak = weakTags(3);
  if (weak.length || d.zwak) {
    plan.push({ key: 'zwak', titel: 'Zwakke plekken', kort: weak.length ? `${weak.length} ${weak.length === 1 ? 'punt' : 'punten'} om bij te spijkeren` : 'bijgewerkt', href: weak.length ? `#/herhalen/${encodeURIComponent(weak.map((t) => t.tag).join(','))}` : '#/herhalen', klaar: Boolean(d.zwak) });
  }
  return plan;
}

/** De eerstvolgende stap van vandaag; is alles klaar, dan gewoon verder met de les. */
export function nextStep(plan) {
  return plan.find((s) => !s.klaar) || plan.find((s) => s.key === 'les') || plan[0] || null;
}

/** Een eenheid telt als afgerond als de toets gehaald is. */
export function periodProgress(periode) {
  const total = periode.eenheden.length;
  const done = periode.eenheden.filter((u) => unitStatus(u).key === 'afgerond').length;
  return { done, total, ratio: total ? done / total : 0 };
}

export function planProgress(curriculum) {
  const total = curriculum.order.length;
  const done = curriculum.order.filter((u) => unitStatus(u).key === 'afgerond').length;
  return { done, total, ratio: total ? done / total : 0 };
}

/** Beheersing per lesonderdeel (0..1), voor de lichten op het dashboard. */
export function partLevels(curriculum) {
  const built = curriculum.order.filter((u) => u.bestand);
  if (!built.length) return { woorden: 0, grammatica: 0, oefeningen: 0, toets: 0 };
  const cards = allCards();
  const words = cards.length ? cards.filter((c) => stage(c) !== 'nieuw').length / cards.length : 0;
  const lessons = built.map((u) => store.state.lessen[u.id] || { onderdelen: {}, oefen: { goed: 0, totaal: 0 }, toetsen: [] });
  const gram = lessons.filter((l) => l.onderdelen.grammatica).length / built.length;
  const oef = lessons.reduce((s, l) => s + (l.oefen.totaal ? l.oefen.goed / l.oefen.totaal : 0), 0) / built.length;
  const toets = lessons.reduce((s, l) => s + Math.max(0, ...l.toetsen.map((t) => t.pct)), 0) / built.length;
  return { woorden: words, grammatica: gram, oefeningen: oef, toets };
}

/**
 * Beheersing van een tag: het percentage goed van de laatste 10 antwoorden zodra dat er minstens 5 zijn,
 * anders van alle antwoorden. Zo schuift een zwak punt echt op als je het oefent.
 */
export function tagRatio(v) {
  const recent = v.laatste || '';
  if (recent.length >= 5) return [...recent].filter((x) => x === '1').length / recent.length;
  return v.goed / Math.max(1, v.goed + v.fout);
}

/** Zwakke punten: tags met minstens 3 antwoorden en het laagste percentage goed (onder 85%). */
export function weakTags(limit = 6) {
  return Object.entries(store.state.tags)
    .map(([tag, v]) => ({ tag, ...v, totaal: v.goed + v.fout, ratio: tagRatio(v) }))
    .filter((t) => t.totaal >= 3 && t.ratio < 0.85)
    .sort((a, b) => a.ratio - b.ratio)
    .slice(0, limit);
}

/** Lessen waaruit herhaald mag worden: begonnen lessen, in de volgorde van het leerplan. */
export function startedUnits(curriculum) {
  return curriculum.order.filter((u) => u.bestand && store.state.lessen[u.id]);
}

/**
 * Oefenitems voor de gekozen tags uit de lessen die je al gehad hebt: de oefensets van begonnen lessen
 * en de toets van afgeronde lessen. Geen schrijfopdrachten. Hooguit `perLes` items per les.
 * Elk item krijgt `_lesId`, `_lesCode` en `_dialect` mee (de runner gebruikt die).
 */
export function weakItemPool(lessons, tags, { perLes = 3 } = {}) {
  const want = new Set(tags);
  const pool = [];
  for (const les of lessons) {
    if (!les) continue;
    const done = unitStatus(les.unit).key === 'afgerond';
    const items = [
      ...(les.oefeningen || []).flatMap((s) => s.items),
      ...(done && les.toets ? les.toets.items : []),
    ].filter((it) => want.has(it.tag) && it.type !== 'schrijven');
    for (const it of shuffle(items).slice(0, perLes)) {
      pool.push({ ...it, _lesId: les.id, _lesCode: les.code, _dialect: les.dialect || 'fusha' });
    }
  }
  return shuffle(pool);
}

/** De vroegste les waarin een tag voorkomt (voor de link naar de uitleg). */
export function tagSource(lessons, tag) {
  return lessons.find((les) => les && [...(les.oefeningen || []).flatMap((s) => s.items), ...(les.toets?.items || [])].some((it) => it.tag === tag)) || null;
}

export function vocabStats() {
  const cards = allCards();
  const s = { nieuw: 0, lerend: 0, beheerst: 0, totaal: cards.length, actief: { nieuw: 0, lerend: 0, beheerst: 0 } };
  cards.forEach((c) => { s[stage(c)]++; s.actief[stageActief(c)]++; });
  return s;
}

/** Aantal beheerste kaarten (herkennen), voor de momentopname per dag. */
export function masteredCount() {
  return allCards().filter((c) => stage(c) === 'beheerst').length;
}

/** Activiteit op één dag: herhaalde kaarten + oefenantwoorden. */
export function dayTotal(key) {
  const d = store.state.dagen[key];
  return d ? (d.kaarten || 0) + (d.oefen || 0) : 0;
}

/** Dagdoel: hoeveel kaarten + oefenantwoorden vandaag, tegenover het doel uit de instellingen. */
export function todayGoal() {
  const doel = Math.max(1, store.settings.dagdoel || 20);
  const gedaan = dayTotal(today());
  return { gedaan, doel, ratio: Math.min(1, gedaan / doel), gehaald: gedaan >= doel, kaartenKlaar: (store.state.dagen[today()]?.kaarten || 0) >= doel };
}

/** Is deze dag ('JJJJ-MM-DD') een ingestelde rustdag? */
export function isRestDay(key) {
  const [y, m, d] = key.split('-').map(Number);
  return (store.settings.rustdagen || []).includes(new Date(y, m - 1, d).getDay());
}

/** Is deze dag met een bevriezing gered? */
function isFrozen(key) {
  return (store.state.reeks?.gebruikt || []).includes(key);
}

/**
 * Dagen van de huidige reeks, nieuwste eerst: { actief: [...], overgeslagen: [...] }.
 * Vandaag telt mee zodra je iets gedaan hebt; heb je vandaag nog niets gedaan, dan loopt de reeks van gisteren nog door.
 * Een rustdag of een bevroren dag zonder activiteit breekt de reeks niet, maar telt ook niet mee.
 */
function streakDays() {
  const first = firstActivity();
  const actief = [];
  const overgeslagen = [];
  if (!first) return { actief, overgeslagen };
  for (let off = dayTotal(today()) > 0 ? 0 : -1; ; off--) {
    const key = today(off);
    if (key < first) break;
    if (dayTotal(key) > 0) actief.push(key);
    else if (isRestDay(key) || isFrozen(key)) overgeslagen.push(key);
    else break;
  }
  return { actief, overgeslagen };
}

/** Reeks: aantal dagen met activiteit op rij (rustdagen en bevroren dagen overgeslagen). */
export function streak() {
  return streakDays().actief.length;
}

/**
 * Bevriezingen bijwerken (bij het opstarten en op Vandaag):
 * 1. Gemiste dagen sinds de laatste actieve dag (geen rustdag) worden bevroren als er genoeg bevriezingen zijn.
 *    Zijn er te weinig, dan is de reeks gebroken en blijven de bevriezingen bewaard.
 * 2. Elke 7e actieve dag van de huidige reeks levert een bevriezing op (hooguit 2 in voorraad).
 */
export function applyFreezes() {
  const first = firstActivity();
  if (!first) return;
  const missed = [];
  for (let off = -1; ; off--) {
    const key = today(off);
    if (key < first || off < -60) { missed.length = 0; break; }
    if (dayTotal(key) > 0) break;
    if (!isRestDay(key) && !isFrozen(key)) missed.push(key);
  }
  if (missed.length && missed.length <= (store.state.reeks?.bevriezingen || 0)) {
    missed.forEach((key) => store.useFreeze(key));
  }
  const days = streakDays().actief.slice().reverse();
  for (let i = 6; i < days.length; i += 7) store.earnFreeze(days[i]);
}

/** Retentie: deel van de herhalingen (kaarten die je al kende) dat je nog wist, over de laatste n dagen en per week. */
export function retention(days = 30) {
  let herhaald = 0;
  let onthouden = 0;
  const weken = [];
  for (let i = days - 1; i >= 0; i--) {
    const v = store.state.dagen[today(-i)] || {};
    herhaald += v.herhaald || 0;
    onthouden += v.onthouden || 0;
    const w = Math.floor((days - 1 - i) / 7);
    weken[w] ||= { herhaald: 0, onthouden: 0, tot: today(-i) };
    weken[w].herhaald += v.herhaald || 0;
    weken[w].onthouden += v.onthouden || 0;
    weken[w].tot = today(-i);
  }
  return {
    herhaald,
    onthouden,
    ratio: herhaald ? onthouden / herhaald : null,
    weken: weken.map((w) => ({ ...w, ratio: w.herhaald ? w.onthouden / w.herhaald : null })),
  };
}

/** Prognose: aantal kaarten (beide richtingen) dat de komende n dagen vervalt. Achterstallige tellen op vandaag. */
export function forecast(days = 14) {
  const out = Array.from({ length: days }, (_, i) => ({ key: today(i), herkennen: 0, actief: 0 }));
  const last = out.at(-1).key;
  const t = today();
  const add = (due, field) => {
    if (!due || due > last) return;
    const i = due <= t ? 0 : daysBetween(t, due);
    if (out[i]) out[i][field]++;
  };
  for (const c of allCards()) {
    if (!c.isNew) add(c.due, 'herkennen');
    if (c.actief) add(c.actief.due, 'actief');
  }
  return out.map((d) => ({ ...d, totaal: d.herkennen + d.actief }));
}

/**
 * Groei van de woordenschat per week over de laatste n weken: aantal kaarten (uit 'added')
 * en aantal beheerste kaarten (momentopname per dag; ontbrekende dagen nemen de vorige waarde over).
 */
export function vocabGrowth(weeks = 12) {
  const cards = allCards();
  const keys = Object.keys(store.state.dagen).sort();
  const out = [];
  for (let w = weeks - 1; w >= 0; w--) {
    const key = today(-7 * w);
    const kaarten = cards.filter((c) => c.added && c.added <= key).length;
    let beheerst = null;
    for (let i = keys.length - 1; i >= 0; i--) {
      if (keys[i] <= key && store.state.dagen[keys[i]].beheerst != null) { beheerst = store.state.dagen[keys[i]].beheerst; break; }
    }
    out.push({ key, kaarten, beheerst: w === 0 ? masteredCount() : beheerst ?? 0 });
  }
  return out;
}

/** Studietijd in minuten per week over de laatste n weken (nieuwste rechts), plus het totaal. */
export function studyTime(weeks = 8) {
  const out = [];
  for (let w = weeks - 1; w >= 0; w--) {
    let sec = 0;
    for (let d = 0; d < 7; d++) sec += store.state.dagen[today(-7 * w - d)]?.sec || 0;
    out.push({ tot: today(-7 * w), min: Math.round(sec / 60) });
  }
  const totaal = Math.round(Object.values(store.state.dagen).reduce((s, v) => s + (v.sec || 0), 0) / 60);
  return { weken: out, totaal };
}

/** Eerste dag met activiteit (dagen of afgeronde onderdelen), of null. */
function firstActivity() {
  const dates = [
    ...Object.keys(store.state.dagen),
    ...Object.values(store.state.lessen).flatMap((l) => Object.values(l.onderdelen || {})),
  ].filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d)).sort();
  return dates[0] || null;
}

/** Startdatum van de planning: ingesteld, anders de eerste dag met activiteit, anders vandaag. */
export function startDate() {
  return store.settings.startdatum || firstActivity() || today();
}

/**
 * Planning volgens het leerplan (PACE eenheden per week vanaf de startdatum).
 * @returns {{start, week, done, expected, diff, total, next: object[], eind: string}}
 */
export function weekPlan(curriculum) {
  const start = startDate();
  const dagen = Math.max(0, daysBetween(start, today()));
  const total = curriculum.order.length;
  const done = curriculum.order.filter((u) => unitStatus(u).key === 'afgerond').length;
  const expected = Math.min(total, Math.floor((dagen / 7) * PACE));
  const next = curriculum.order.filter((u) => u.bestand && unitStatus(u).key !== 'afgerond').slice(0, 2);
  const eind = today(Math.ceil(((total - done) / PACE) * 7));
  return { start, week: Math.floor(dagen / 7) + 1, done, expected, diff: done - expected, total, next, eind };
}

/** Streefdatum per jaar: einde van elk jaar bij het tempo van het leerplan, vanaf de startdatum. */
export function yearTargets(curriculum) {
  const [y, m, d] = startDate().split('-').map(Number);
  let cum = 0;
  return curriculum.jaren.map((j) => {
    const n = j.periodes.reduce((s, p) => s + p.eenheden.length, 0);
    cum += n;
    const dt = new Date(y, m - 1, d + Math.ceil((cum / PACE) * 7));
    const done = j.periodes.reduce((s, p) => s + p.eenheden.filter((u) => unitStatus(u).key === 'afgerond').length, 0);
    return { nr: j.nr, niveau: j.niveau, eenheden: n, done, datum: dt.toLocaleDateString('sv-SE') };
  });
}

/** Aantal herhaalde kaarten per dag over de laatste n dagen. */
export function activity(days = 14) {
  const out = [];
  for (let i = days - 1; i >= 0; i--) {
    const d = new Date();
    d.setDate(d.getDate() - i);
    const key = d.toLocaleDateString('sv-SE');
    const v = store.state.dagen[key] || {};
    out.push({ key, kaarten: v.kaarten || 0, oefen: v.oefen || 0 });
  }
  return out;
}
