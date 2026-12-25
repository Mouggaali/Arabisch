// Sleutel van een opname: dezelfde Arabische tekst (met harakat) en hetzelfde dialect geven dezelfde sleutel.
// Gedeeld door de app (speech.js) en het opnamescript (tools/build-audio.mjs). Geen DOM.
// Bestand: content/audio/<eerste 2 tekens>/<sleutel>.mp3

/** Tekst zoals hij opgenomen wordt: NFC, zonder tatwīl, enkele spaties, zonder spaties aan de randen. */
export function audioText(text) {
  return String(text).normalize('NFC').replace(/\u0640/g, '').replace(/\s+/g, ' ').trim();
}

/** FNV-1a (32 bit) over de UTF-16-tekens, met een eigen beginwaarde. */
function fnv(s, seed) {
  let h = seed >>> 0;
  for (let i = 0; i < s.length; i++) {
    h ^= s.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h >>> 0;
}

/** 12 hexadecimale tekens (48 bit): botsingen zijn bij een paar duizend opnames verwaarloosbaar. */
export function audioKey(text, dialect = 'fusha') {
  const s = (dialect === 'darija' ? 'd|' : 'f|') + audioText(text);
  const a = fnv(s, 0x811c9dc5).toString(16).padStart(8, '0');
  const b = fnv(s, 0x9e3779b9).toString(16).padStart(8, '0').slice(0, 4);
  return a + b;
}

export function audioPath(key) {
  return `content/audio/${key.slice(0, 2)}/${key}.mp3`;
}
