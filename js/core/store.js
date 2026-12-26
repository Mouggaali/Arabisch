// Voortgang en instellingen in localStorage, onder één sleutel met versienummer.
// Dit is de enige module die localStorage aanraakt.

import { today } from './util.js';
import { COURSES } from './course.js';

// Elke cursus heeft een eigen voortgang onder een eigen sleutel. Welke cursus open is, staat in ACTIVE.
// Wisselen herlaadt de app (zie app.js), dus `course` verandert niet tijdens het gebruik.
const ACTIVE = 'darb.cursus';
/** De open cursus (zie course.js). */
export const course = COURSES[readActive()] || COURSES.fusha;
const KEY = course.sleutel;
// Instellingen van het apparaat: gelijk in alle cursussen. De rest (dagdoel, startdatum, transliteratie …) is per cursus.
const SHARED = ['thema', 'spraakSnelheid', 'stem', 'herinnering', 'rustdagen'];
const VERSION = 3;

const DEFAULTS = {
  translit: 'auto', // 'auto' (volgt de les) | 'aan' | 'uit'
  strengHarakat: false,
  spraakSnelheid: 0.8,
  stem: '', // voiceURI van de gekozen Arabische stem
  thema: 'auto', // 'auto' | 'licht' | 'donker'
  nieuwPerDag: 20,
  startdatum: '', // 'JJJJ-MM-DD'; leeg = eerste dag met activiteit (zie progress-model.js)
  dagdoel: 20, // kaarten + oefenantwoorden per dag
  herinnering: false, // melding als je een dag niet geoefend hebt (alleen geïnstalleerde app, Chrome/Android)
  kaartTypen: true, // flashcards Nederlands → Arabisch: het antwoord typen (uit: alleen omdraaien)
  rustdagen: [], // weekdagen (0 = zondag … 6 = zaterdag) waarop overslaan de reeks niet breekt
};

function readActive() {
  try { return localStorage.getItem(ACTIVE); } catch { return null; }
}

/** De bewaarde voortgang van een cursus, ongewijzigd (null als die er niet is). */
function readRaw(c) {
  try { return JSON.parse(localStorage.getItem(c.sleutel)); } catch { return null; }
}

const others = () => Object.values(COURSES).filter((c) => c !== course);

/** Gedeelde instellingen uit een andere cursus, voor een cursus die voor het eerst opent. */
function inherited() {
  for (const c of others()) {
    const s = readRaw(c)?.settings;
    if (s) return Object.fromEntries(SHARED.filter((k) => k in s).map((k) => [k, s[k]]));
  }
  return {};
}

function fresh() {
  return {
    v: VERSION,
    settings: { ...DEFAULTS },
    lessen: {}, // id -> { onderdelen: {woorden, grammatica, oefeningen, toets}, oefen: {goed, totaal}, toetsen: [], sets?, pad?: ['w0', …] }
    srs: {}, // woord-id -> kaart (zie srs.js)
    tags: {}, // grammatica-tag -> { goed, fout, laatste } (laatste: de laatste 10 antwoorden als '1'/'0', nieuwste rechts)
    trainer: {}, // werkwoord-id -> { goed, fout }
    dagen: {}, // 'JJJJ-MM-DD' -> { kaarten, oefen, nieuw, herhaald, onthouden, beheerst, sec, stappen, zwak }
    teksten: {}, // leestekst-id -> { gelezen: 'JJJJ-MM-DD', best: 0..1 }
    reeks: { bevriezingen: 0, gebruikt: [], verdiend: [] }, // bevriezingen van de reeks (zie progress-model.js)
  };
}

let state = load();
const listeners = new Set();

function load() {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) {
      const s = fresh();
      Object.assign(s.settings, inherited());
      return s;
    }
    return migrate(JSON.parse(raw));
  } catch (e) {
    console.warn('Voortgang kon niet geladen worden; er wordt met een lege voortgang gestart.', e);
    return fresh();
  }
}

function migrate(s) {
  const base = fresh();
  if (!s || typeof s !== 'object') return base;
  // Versie 1 → 2: tags krijgen 'laatste' (wordt vanzelf aangevuld) en er komt 'teksten' bij (via base). Niets om te zetten.
  // Versie 2 → 3: aparte planning voor de actieve richting (Nederlands → Arabisch). Kaarten die al herhaald zijn,
  // krijgen een actieve planning, gespreid over de komende 14 dagen (best gekende woorden later), zodat er niet
  // honderden kaarten tegelijk klaarstaan. 'reeks' komt erbij via base.
  if ((s.v || 1) < 3) {
    const known = Object.values(s.srs || {}).filter((c) => c && !c.actief && c.reps >= 1)
      .sort((a, b) => (a.interval || 0) - (b.interval || 0));
    known.forEach((c, i) => {
      c.actief = { ef: 2.5, interval: 0, reps: 0, lapses: 0, due: today(Math.floor((i / known.length) * 14)), last: null };
    });
  }
  return {
    ...base,
    ...s,
    v: VERSION,
    settings: { ...base.settings, ...(s.settings || {}) },
    reeks: { ...base.reeks, ...(s.reeks || {}) },
  };
}

function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch (e) {
    console.error('Opslaan mislukt', e);
  }
  listeners.forEach((fn) => fn(state));
}

export const store = {
  get state() {
    return state;
  },
  get settings() {
    return state.settings;
  },
  onChange(fn) {
    listeners.add(fn);
    return () => listeners.delete(fn);
  },
  setSetting(key, value) {
    state.settings[key] = value;
    save();
    if (!SHARED.includes(key)) return;
    for (const c of others()) {
      const s = readRaw(c);
      if (!s?.settings) continue;
      s.settings[key] = value;
      try { localStorage.setItem(c.sleutel, JSON.stringify(s)); } catch (e) { console.error('Opslaan mislukt', e); }
    }
  },

  /** Onthoud welke cursus open moet; de aanroeper herlaadt daarna de app. */
  chooseCourse(id) {
    if (!COURSES[id]) throw new Error(`Onbekende cursus: ${id}`);
    localStorage.setItem(ACTIVE, id);
  },
  /** Voortgang van een cursus om te lezen (keuzescherm), ook als die niet open is. */
  peek(id) {
    return id === course.id ? state : readRaw(COURSES[id]);
  },

  lesson(id) {
    if (!state.lessen[id]) {
      state.lessen[id] = { onderdelen: {}, oefen: { goed: 0, totaal: 0 }, toetsen: [] };
    }
    return state.lessen[id];
  },
  markPart(id, part) {
    const l = this.lesson(id);
    if (!l.onderdelen[part]) {
      l.onderdelen[part] = today();
      save();
    }
  },
  /** Een stap van het lespad is klaar (zie core/path.js). Telt mee voor het lesdeel van vandaag. */
  markStep(id, key) {
    const l = this.lesson(id);
    l.pad ||= [];
    if (!l.pad.includes(key)) l.pad.push(key);
    this.countDay('stappen');
  },
  recordAnswer(lessonId, tag, correct) {
    if (lessonId) {
      const l = this.lesson(lessonId);
      l.oefen.totaal++;
      if (correct) l.oefen.goed++;
    }
    if (tag) {
      const t = (state.tags[tag] ||= { goed: 0, fout: 0 });
      correct ? t.goed++ : t.fout++;
      t.laatste = ((t.laatste || '') + (correct ? '1' : '0')).slice(-10);
    }
    const d = (state.dagen[today()] ||= { kaarten: 0, oefen: 0, nieuw: 0 });
    d.oefen++;
    save();
  },
  /** Beste score per oefenset; alle sets gedaan = onderdeel oefeningen afgerond. */
  recordSet(lessonId, setIndex, pctValue, totalSets) {
    const l = this.lesson(lessonId);
    l.sets ||= {};
    l.sets[setIndex] = Math.max(l.sets[setIndex] || 0, pctValue);
    if (Object.keys(l.sets).length >= totalSets) l.onderdelen.oefeningen ||= today();
    save();
  },
  recordTest(lessonId, result) {
    const l = this.lesson(lessonId);
    l.toetsen.push(result);
    if (result.pct >= result.drempel) l.onderdelen.toets ||= today();
    save();
  },

  card(id) {
    return state.srs[id];
  },
  putCard(id, card) {
    state.srs[id] = card;
    save();
  },
  /** Voeg kaarten toe zonder bestaande te overschrijven. */
  addCards(cards) {
    let added = 0;
    for (const c of cards) {
      if (!state.srs[c.id]) {
        state.srs[c.id] = c;
        added++;
      }
    }
    if (added) save();
    return added;
  },
  countDay(field) {
    const d = (state.dagen[today()] ||= { kaarten: 0, oefen: 0, nieuw: 0 });
    d[field] = (d[field] || 0) + 1;
    save();
  },
  /** Een herhaling van een kaart die je al kende: telt mee voor de retentie. Plus een momentopname van het aantal beheerste kaarten. */
  countReview(onthouden, beheerst) {
    const d = (state.dagen[today()] ||= { kaarten: 0, oefen: 0, nieuw: 0 });
    d.herhaald = (d.herhaald || 0) + 1;
    if (onthouden) d.onthouden = (d.onthouden || 0) + 1;
    if (beheerst != null) d.beheerst = beheerst;
    save();
  },
  /** Studietijd in seconden bij vandaag optellen. */
  addTime(sec) {
    if (!(sec > 0)) return;
    const d = (state.dagen[today()] ||= { kaarten: 0, oefen: 0, nieuw: 0 });
    d.sec = (d.sec || 0) + Math.round(sec);
    save();
  },
  /** Bevriezing van de reeks: verdienen (na 7 dagen op rij, max. 2) en gebruiken (op een gemiste dag). */
  earnFreeze(datum, max = 2) {
    const r = state.reeks;
    if (r.verdiend.includes(datum) || r.bevriezingen >= max) return false;
    r.bevriezingen++;
    r.verdiend = [...r.verdiend, datum].slice(-20);
    save();
    return true;
  },
  useFreeze(datum) {
    const r = state.reeks;
    if (r.gebruikt.includes(datum) || r.bevriezingen <= 0) return false;
    r.bevriezingen--;
    r.gebruikt = [...r.gebruikt, datum].sort().slice(-60);
    save();
    return true;
  },

  /** Leestekst: datum van lezen en beste score op de vragen. */
  recordText(id, pctValue) {
    const t = (state.teksten[id] ||= { gelezen: today(), best: 0 });
    t.gelezen = today();
    if (pctValue != null) t.best = Math.max(t.best || 0, pctValue);
    save();
  },

  /** Laatste oefendag in welke cursus dan ook ('JJJJ-MM-DD' of ''), voor de herinnering. */
  lastActivity() {
    return Object.keys(COURSES).flatMap((id) => Object.entries(this.peek(id)?.dagen || {}))
      .filter(([, d]) => (d.kaarten || 0) + (d.oefen || 0) > 0).map(([k]) => k).sort().at(-1) || '';
  },

  recordTrainer(verbId, correct) {
    const t = (state.trainer[verbId] ||= { goed: 0, fout: 0 });
    correct ? t.goed++ : t.fout++;
    save();
  },

  exportJson() {
    return JSON.stringify({ app: 'darb-arabisch', cursus: course.id, exported: new Date().toISOString(), ...state }, null, 2);
  },
  importJson(text) {
    const data = JSON.parse(text);
    if (!data || data.app !== 'darb-arabisch' || typeof data.v !== 'number') {
      throw new Error('Dit is geen geldig voortgangsbestand van deze app.');
    }
    const van = data.cursus || 'fusha'; // bestanden van vóór de twee cursussen
    if (van !== course.id) {
      throw new Error(`Dit bestand hoort bij de cursus ${COURSES[van]?.naam || van}. Open eerst die cursus en importeer het daar.`);
    }
    delete data.app;
    delete data.cursus;
    delete data.exported;
    state = migrate(data);
    save();
  },
  reset() {
    const keep = Object.fromEntries(SHARED.map((k) => [k, state.settings[k]]));
    state = fresh();
    Object.assign(state.settings, keep); // instellingen van het apparaat horen niet bij de voortgang
    save();
  },
};
