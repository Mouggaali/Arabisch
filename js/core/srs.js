// Spaced repetition volgens SM-2 (SuperMemo 2), met vier knoppen en een aparte planning per richting.
// Een kaart: { id, ar, tr, nl, les, lesCode, dialect, added,
//              ef, interval, reps, lapses, due, last, isNew,      ← herkennen (Arabisch → Nederlands, ook luisteren)
//              actief?: { ef, interval, reps, lapses, due, last } } ← actief (Nederlands → Arabisch, ook zinskaarten)
// De actieve richting ontstaat pas als het woord voor het eerst herkend is (beoordeling ≥ 3): eerst herkennen, dan produceren.

import { store } from './store.js';
import { today } from './util.js';

export const GRADES = {
  opnieuw: 1, // niet geweten: kaart begint opnieuw en komt vandaag nog terug
  moeilijk: 3,
  goed: 4,
  makkelijk: 5,
};

export const DIRS = ['herkennen', 'actief'];

/** Maak een nieuwe kaart van een woord uit een lesbestand. */
export function newCard(word, lesson) {
  return {
    id: word.id,
    ar: word.ar,
    tr: word.tr || '',
    nl: word.nl,
    les: lesson.id,
    lesCode: lesson.code,
    ...(word.alt ? { alt: word.alt } : {}), // spellingen die ook goed zijn
    dialect: lesson.dialect || 'fusha',
    ef: 2.5,
    interval: 0,
    reps: 0,
    lapses: 0,
    due: today(),
    added: today(),
    last: null,
    isNew: true,
  };
}

/** Een lege actieve planning, die vandaag vervalt. */
export function newActive() {
  return { ef: 2.5, interval: 0, reps: 0, lapses: 0, due: today(), last: null };
}

/** De SM-2-kern op één planning ({ef, interval, reps, lapses, due, last}). */
function sm2(s, q) {
  const c = { ...s, last: today() };
  if (q < 3) {
    c.reps = 0;
    c.interval = 0;
    c.lapses = (c.lapses || 0) + 1;
    c.due = today();
  } else {
    if (c.reps === 0) c.interval = q === 5 ? 3 : 1;
    else if (c.reps === 1) c.interval = q === 3 ? 3 : 6;
    else c.interval = Math.max(1, Math.round(c.interval * c.ef * (q === 3 ? 0.8 : q === 5 ? 1.3 : 1)));
    c.reps++;
    c.due = today(c.interval);
  }
  c.ef = Math.max(1.3, c.ef + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)));
  return c;
}

const SCHED = ['ef', 'interval', 'reps', 'lapses', 'due', 'last'];

/** De planning van een kaart in een richting (of null als die richting nog niet bestaat). */
export function sched(card, dir = 'herkennen') {
  if (dir === 'actief') return card.actief || null;
  return Object.fromEntries(SCHED.map((k) => [k, card[k]]));
}

/** Pas SM-2 toe in een richting. Een kaart met 'opnieuw' blijft vandaag in de rij (learning step). */
export function grade(card, q, dir = 'herkennen') {
  if (dir === 'actief') {
    return { ...card, actief: sm2(card.actief || newActive(), q) };
  }
  const c = { ...card, ...sm2(sched(card), q), isNew: false };
  if (q >= 3 && !c.actief) c.actief = newActive();
  return c;
}

/** Wat het interval wordt per knop (voor het label onder de knop). */
export function preview(card, dir = 'herkennen') {
  const out = {};
  for (const [k, q] of Object.entries(GRADES)) {
    const s = sched(grade(card, q, dir), dir);
    out[k] = q < 3 ? 'vandaag' : s.interval === 1 ? '1 dag' : s.interval + ' dagen';
  }
  return out;
}

export function allCards() {
  return Object.values(store.state.srs);
}

/**
 * Kaarten voor vandaag in een richting.
 * Herkennen: eerst achterstallige herhalingen (moeilijkste eerst), dan nieuwe tot het daglimiet.
 * Actief: alleen kaarten met een actieve planning die vandaag of eerder vervalt.
 */
export function dueToday({ lesson, dir = 'herkennen' } = {}) {
  const t = today();
  let cards = allCards();
  if (lesson) cards = cards.filter((c) => c.les === lesson);
  if (dir === 'actief') {
    return cards
      .filter((c) => c.actief && c.actief.due <= t)
      .sort((a, b) => a.actief.ef - b.actief.ef || a.actief.due.localeCompare(b.actief.due));
  }
  const reviews = cards
    .filter((c) => !c.isNew && c.due <= t)
    .sort((a, b) => a.ef - b.ef || a.due.localeCompare(b.due));
  const introducedToday = store.state.dagen[t]?.nieuw || 0;
  const room = lesson ? Infinity : Math.max(0, store.settings.nieuwPerDag - introducedToday);
  const fresh = cards.filter((c) => c.isNew).slice(0, room);
  return [...reviews, ...fresh];
}

/** Aantal kaarten voor vandaag in beide richtingen samen. */
export function dueCount() {
  return dueToday().length + dueToday({ dir: 'actief' }).length;
}

/** Stadium van een kaart (herkennen) voor het dashboard. */
export function stage(card) {
  if (card.isNew) return 'nieuw';
  if (card.interval >= 21) return 'beheerst';
  return 'lerend';
}

/** Stadium in de actieve richting: nog niet (geen planning of nooit goed), lerend, beheerst. */
export function stageActief(card) {
  const a = card.actief;
  if (!a || (!a.reps && !a.lapses)) return 'nieuw';
  if (a.interval >= 21) return 'beheerst';
  return 'lerend';
}

/** Moeilijke woorden: vaak vergeten of lage ease (in een van beide richtingen). */
export function difficult(limit = 10) {
  const lapses = (c) => (c.lapses || 0) + (c.actief?.lapses || 0);
  return allCards()
    .filter((c) => !c.isNew && (lapses(c) >= 2 || c.ef < 2.0 || (c.actief && c.actief.ef < 2.0)))
    .map((c) => ({ ...c, lapses: lapses(c) }))
    .sort((a, b) => b.lapses - a.lapses || a.ef - b.ef)
    .slice(0, limit);
}

/** Een woord dat in een oefening fout ging komt vandaag terug in de flashcards (beide richtingen). */
export function lapseWord(id) {
  const c = store.card(id);
  if (!c || c.isNew) return;
  const next = { ...c, due: today(), ef: Math.max(1.3, c.ef - 0.15) };
  if (c.actief) next.actief = { ...c.actief, due: today(), ef: Math.max(1.3, c.actief.ef - 0.15) };
  store.putCard(id, next);
}
