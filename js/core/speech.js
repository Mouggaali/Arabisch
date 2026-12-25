// Uitspraak. Eerst een opname uit content/audio/ (gemaakt met tools/build-audio.mjs, neurale stemmen van Azure);
// is er voor die tekst geen opname, dan de Web Speech API (werkt alleen als de browser een Arabische stem heeft).

import { store } from './store.js';
import { audioKey, audioPath } from './audio-key.js';

const synth = 'speechSynthesis' in window ? window.speechSynthesis : null;
let voices = [];
let recordings = new Set();
const waiters = new Set();
const notify = () => waiters.forEach((fn) => fn(voices));

function loadVoices() {
  if (!synth) return;
  voices = synth.getVoices().filter((v) => /^ar(-|_|$)/i.test(v.lang));
  notify();
}
if (synth) {
  loadVoices();
  synth.addEventListener?.('voiceschanged', loadVoices);
}

/** Lijst van opnames laden (content/audio/index.json). Zonder lijst blijft alleen de stem van de browser over. */
const ready = fetch('content/audio/index.json', { cache: 'no-cache' })
  .then((r) => (r.ok ? r.json() : { sleutels: [] }))
  .then((ix) => { recordings = new Set(ix.sleutels || []); notify(); })
  .catch(() => {});

/** Voorkeur: gekozen stem, dan Standaard Arabisch (SA), dan Egypte, dan elke Arabische stem. */
function pickVoice(dialect) {
  const chosen = voices.find((v) => v.voiceURI === store.settings.stem);
  if (chosen && dialect !== 'darija') return chosen;
  const order = dialect === 'darija' ? ['ar-MA', 'ar-DZ', 'ar-TN', 'ar-SA'] : ['ar-SA', 'ar-001', 'ar-EG', 'ar-AE'];
  for (const lang of order) {
    const v = voices.find((x) => x.lang.replace('_', '-').toLowerCase() === lang.toLowerCase());
    if (v) return v;
  }
  return chosen || voices[0] || null;
}

const player = typeof Audio === 'function' ? new Audio() : null;
let current = null; // { cancel() } van wat nu speelt

function recordingKey(text, dialect) {
  const key = audioKey(text, dialect === 'darija' ? 'darija' : 'fusha');
  return recordings.has(key) ? key : null;
}

function speakVoice(text, { dialect, rate, onend }) {
  if (!synth || !voices.length) return false;
  synth.cancel();
  const u = new SpeechSynthesisUtterance(text);
  const v = pickVoice(dialect);
  if (v) {
    u.voice = v;
    u.lang = v.lang;
  } else {
    u.lang = 'ar-SA';
  }
  u.rate = rate || store.settings.spraakSnelheid || 0.8;
  if (onend) {
    u.onend = onend;
    u.onerror = onend;
  }
  synth.speak(u);
  return true;
}

function speakRecording(key, text, { dialect, rate, onend }) {
  const done = () => { player.onended = player.onerror = null; current = null; onend?.(); };
  // De opnames zijn op een rustig tempo gemaakt; de instelling 0,8 ('Rustig') speelt ze op normale snelheid af.
  const r = (rate || store.settings.spraakSnelheid || 0.8) / 0.8;
  player.onended = done;
  player.onerror = () => {
    // Opname niet te laden (bijv. offline en niet in de cache): dan de stem van de browser, als die er is.
    player.onended = player.onerror = null;
    current = null;
    if (!speakVoice(text, { dialect, rate, onend })) onend?.();
  };
  player.src = audioPath(key);
  player.playbackRate = Math.max(0.5, Math.min(2, r));
  player.preservesPitch = true;
  current = { cancel: () => { player.onended = player.onerror = null; player.pause(); } };
  player.play().catch((e) => { if (e.name !== 'AbortError') player.onerror?.(); });
  return true;
}

export const speech = {
  get supported() {
    return Boolean(synth) || Boolean(player);
  },
  /** Kan er iets uitgesproken worden: opnames of een Arabische stem. */
  get available() {
    return recordings.size > 0 || (Boolean(synth) && voices.length > 0);
  },
  /** Heeft de browser zelf een Arabische stem (los van de opnames)? */
  get voiceAvailable() {
    return Boolean(synth) && voices.length > 0;
  },
  get recordings() {
    return recordings.size;
  },
  /** Opgenomen of met de stem van de browser uit te spreken? */
  canSpeak(text, dialect = 'fusha') {
    return Boolean(recordingKey(text, dialect)) || this.voiceAvailable;
  },
  hasRecording(text, dialect = 'fusha') {
    return Boolean(recordingKey(text, dialect));
  },
  /** Belofte die klaar is zodra de lijst met opnames geladen is. */
  ready,
  get voices() {
    return voices;
  },
  /** Wordt aangeroepen als de stemmen of de lijst met opnames veranderen. */
  onVoices(fn) {
    waiters.add(fn);
    return () => waiters.delete(fn);
  },
  /** Spreek Arabische tekst uit. Geeft false terug als er geen opname en geen stem is. */
  speak(text, { dialect = 'fusha', rate, onend } = {}) {
    this.stop();
    return speakOne(text, { dialect, rate, onend });
  },
  /** Een reeks teksten na elkaar (bijv. een leestekst zin voor zin). Geeft false terug als er niets af te spelen is. */
  speakAll(texts, { dialect = 'fusha', rate, onend, pause = 250 } = {}) {
    const list = texts.filter((t) => this.canSpeak(t, dialect));
    if (!list.length) return false;
    this.stop();
    const run = { stopped: false };
    sequence = run;
    let i = 0;
    const next = () => {
      if (run.stopped) return;
      if (i >= list.length) { sequence = null; onend?.(); return; }
      speakOne(list[i++], { dialect, rate, onend: () => setTimeout(next, pause) });
    };
    next();
    return true;
  },
  stop() {
    if (sequence) { sequence.stopped = true; sequence = null; }
    current?.cancel();
    current = null;
    synth?.cancel();
  },
};

let sequence = null; // lopende speakAll-reeks

function speakOne(text, { dialect, rate, onend }) {
  const key = recordingKey(text, dialect);
  if (key && player) return speakRecording(key, text, { dialect, rate, onend });
  return speakVoice(text, { dialect, rate, onend });
}
