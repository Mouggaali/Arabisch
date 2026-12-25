// Opnames maken voor alle Arabische tekst die de app uitspreekt, met Azure Speech (neurale stemmen).
// Zo werken luistervragen en afspeelknoppen op elk apparaat, ook zonder Arabische stem in de browser.
//
// Eenmalig: maak in Azure een Speech-resource (de gratis laag F0 is ruim genoeg) en zet de sleutel en regio in
// je omgeving. De sleutel komt nooit in de repository.
//   PowerShell:  $env:AZURE_SPEECH_KEY = '<sleutel>'; $env:AZURE_SPEECH_REGION = 'westeurope'
//
// Gebruik:
//   node tools/build-audio.mjs --dry               alleen tellen: hoeveel opnames en tekens (er wordt niets verstuurd)
//   node tools/build-audio.mjs --soort=luisteren   alleen de luistervragen
//   node tools/build-audio.mjs --limit=20          hooguit 20 nieuwe opnames (om te proberen)
//   node tools/build-audio.mjs                     alles wat nog ontbreekt; bestaande opnames worden overgeslagen
//   node tools/build-audio.mjs --opruimen          opnames verwijderen die bij geen tekst meer horen
// Daarna altijd: content/audio/index.json wordt bijgewerkt (de app speelt alleen af wat daarin staat).
//
// Soorten: luisteren (luistervragen), woorden (woordkaarten), voorbeelden (grammatica), oefeningen (Arabische
// vraagteksten in meerkeuze en vertalen), modellen (voorbeeldteksten bij schrijfopdrachten), teksten (leesteksten).
// Fusha: ar-SA (Hamed en Zariyah, afwisselend). Darija: ar-MA (Jamal en Mouna). Darija blijft op de controlelijst:
// de ar-MA-stemmen zijn Marokkaans, maar de uitspraak van Darija in Arabisch schrift is niet altijd juist.

import { COURSES } from '../js/core/course.js';
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, unlinkSync, statSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { audioKey, audioText, audioPath } from '../js/core/audio-key.js';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const read = (p) => JSON.parse(readFileSync(join(root, p), 'utf8'));
const args = Object.fromEntries(process.argv.slice(2).map((a) => { const [k, v] = a.replace(/^--/, '').split('='); return [k, v ?? true]; }));

const VOICES = {
  fusha: { lang: 'ar-SA', names: ['ar-SA-HamedNeural', 'ar-SA-ZariyahNeural'] },
  darija: { lang: 'ar-MA', names: ['ar-MA-JamalNeural', 'ar-MA-MounaNeural'] },
};
const FORMAT = 'audio-16khz-32kbitrate-mono-mp3'; // spraak; klein genoeg om alles offline te bewaren (± 40 MB)
const RATE = '-10%'; // iets rustiger dan normaal; de app regelt de snelheid daarna met playbackRate
const SOORTEN = ['luisteren', 'woorden', 'voorbeelden', 'oefeningen', 'modellen', 'teksten'];

/** Alle teksten die de app kan uitspreken, per sleutel: { key, text, dialect, soort }. */
export function collectTexts() {
  const out = new Map();
  const add = (text, dialect, soort) => {
    if (!text || !/[\u0600-\u06FF]/.test(text) || text.includes('___')) return;
    const t = audioText(text);
    const key = audioKey(t, dialect);
    if (!out.has(key)) out.set(key, { key, text: t, dialect, soort });
  };
  for (const { base, dialect: eigen } of Object.values(COURSES)) {
  const cur = read(base + 'curriculum.json');
  const units = cur.jaren.flatMap((j) => j.periodes.flatMap((p) => p.eenheden)).filter((u) => u.bestand);
  for (const u of units) {
    const d = read(base + u.bestand);
    const dialect = d.dialect === 'darija' ? 'darija' : 'fusha';
    const items = [...(d.oefeningen || []).flatMap((s) => s.items), ...(d.toets?.items || [])];
    for (const it of items) if (it.type === 'luisteren') add(it.tekst, dialect, 'luisteren');
    for (const w of d.woorden) add(w.ar, dialect, 'woorden');
    for (const g of d.grammatica || []) for (const b of g.blokken) if (b.type === 'voorbeelden') b.items.forEach((x) => add(x.ar, dialect, 'voorbeelden'));
    for (const it of items) {
      if (it.type === 'meerkeuze') add(it.ar, dialect, 'oefeningen');
      if (it.type === 'vertalen' && it.richting === 'ar-nl') add(it.bron, dialect, 'oefeningen');
      if (it.type === 'schrijven') (it.model || []).forEach((m) => add(m.ar, dialect, 'modellen'));
    }
  }
  for (const t of read(base + 'teksten/index.json').teksten) {
    const d = read(base + 'teksten/' + t.bestand);
    for (const z of d.zinnen) add(z.ar, eigen, 'teksten');
  }
  }
  return [...out.values()];
}

const esc = (s) => s.replace(/[<>&'"]/g, (c) => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;', "'": '&apos;', '"': '&quot;' }[c]));

function ssml({ text, dialect, key }) {
  const v = VOICES[dialect];
  const name = v.names[parseInt(key.slice(-1), 16) % v.names.length]; // vaste, afwisselende stem per tekst
  return `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="${v.lang}"><voice name="${name}"><prosody rate="${RATE}">${esc(text)}</prosody></voice></speak>`;
}

async function synthesize(entry, { key, region }) {
  for (let attempt = 0; ; attempt++) {
    const res = await fetch(`https://${region}.tts.speech.microsoft.com/cognitiveservices/v1`, {
      method: 'POST',
      headers: {
        'Ocp-Apim-Subscription-Key': key,
        'Content-Type': 'application/ssml+xml',
        'X-Microsoft-OutputFormat': FORMAT,
        'User-Agent': 'darb-build-audio',
      },
      body: ssml(entry),
    });
    if (res.ok) return Buffer.from(await res.arrayBuffer());
    if ((res.status === 429 || res.status >= 500) && attempt < 6) {
      await new Promise((r) => setTimeout(r, 1500 * 2 ** attempt));
      continue;
    }
    throw new Error(`Azure ${res.status} ${res.statusText} bij "${entry.text.slice(0, 40)}": ${(await res.text()).slice(0, 200)}`);
  }
}

/** content/audio/index.json: de sleutels van alle opnames die er zijn en nog bij een tekst horen. */
export function writeIndex(entries = collectTexts()) {
  const have = entries.filter((e) => existsSync(join(root, audioPath(e.key)))).map((e) => e.key).sort();
  let bytes = 0;
  for (const k of have) bytes += statSync(join(root, audioPath(k))).size;
  mkdirSync(join(root, 'content/audio'), { recursive: true });
  writeFileSync(join(root, 'content/audio/index.json'), JSON.stringify({
    uitleg: 'GEGENEREERD door tools/build-audio.mjs; niet met de hand bewerken. Sleutel: js/core/audio-key.js.',
    stemmen: Object.fromEntries(Object.entries(VOICES).map(([k, v]) => [k, v.names])),
    bytes,
    sleutels: have,
  }) + '\n');
  return { opnames: have.length, bytes };
}

async function main() {
  let entries = collectTexts();
  const soorten = args.soort ? String(args.soort).split(',') : SOORTEN;
  const todo = entries.filter((e) => soorten.includes(e.soort) && !existsSync(join(root, audioPath(e.key))));
  const chars = (list) => list.reduce((s, e) => s + e.text.length, 0);
  const per = {};
  for (const e of entries) {
    per[e.soort] ||= { teksten: 0, tekens: 0, ontbreekt: 0 };
    per[e.soort].teksten++;
    per[e.soort].tekens += e.text.length;
    if (!existsSync(join(root, audioPath(e.key)))) per[e.soort].ontbreekt++;
  }
  console.table(per);
  console.log(`Nog op te nemen (${soorten.join(', ')}): ${todo.length} teksten, ${chars(todo)} tekens.`);

  if (args.opruimen) {
    const keep = new Set(entries.map((e) => e.key));
    let n = 0;
    const dir = join(root, 'content/audio');
    for (const sub of existsSync(dir) ? readdirSync(dir) : []) {
      if (!statSync(join(dir, sub)).isDirectory()) continue;
      for (const f of readdirSync(join(dir, sub))) {
        if (f.endsWith('.mp3') && !keep.has(f.slice(0, -4))) { unlinkSync(join(dir, sub, f)); n++; }
      }
    }
    console.log(`Opgeruimd: ${n} opnames zonder tekst.`);
  }
  if (args.dry) return;

  const key = process.env.AZURE_SPEECH_KEY;
  const region = process.env.AZURE_SPEECH_REGION;
  const list = args.limit ? todo.slice(0, Number(args.limit)) : todo;
  if (list.length && (!key || !region)) {
    console.error('AZURE_SPEECH_KEY en AZURE_SPEECH_REGION ontbreken (zie de uitleg bovenaan dit bestand).');
    process.exitCode = 1;
  } else {
    let done = 0, failed = 0;
    const queue = list.slice();
    const worker = async () => {
      for (let e; (e = queue.shift());) {
        try {
          const mp3 = await synthesize(e, { key, region });
          const file = join(root, audioPath(e.key));
          mkdirSync(dirname(file), { recursive: true });
          writeFileSync(file, mp3);
          done++;
        } catch (err) {
          failed++;
          console.error(err.message);
          if (/ 40[13] /.test(err.message)) { queue.length = 0; console.error('Sleutel of regio klopt niet; gestopt.'); }
        }
        if ((done + failed) % 100 === 0) {
          console.log(`… ${done + failed} / ${list.length}`);
          writeIndex(entries);
        }
      }
    };
    await Promise.all(Array.from({ length: 4 }, worker));
    console.log(`Opgenomen: ${done}; mislukt: ${failed}.`);
  }
  const ix = writeIndex(entries);
  console.log(`content/audio/index.json: ${ix.opnames} opnames, ${(ix.bytes / 1048576).toFixed(1)} MB.`);
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) await main();
