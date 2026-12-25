// Arabische en Nederlandse antwoorden normaliseren en vergelijken.

// Harakat, tanwīn, shadda, sukūn, superscript alif en andere Koran-tekens.
const MARKS = /[ؐ-ًؚ-ٰٟۖ-ۭ]/g;
const TATWEEL = /ـ/g;
const PUNCT_AR = /[،؛؟٪-٭۔.,!?;:"'()«»\-–—]/g;

export function stripMarks(s) {
  return String(s).normalize('NFC').replace(MARKS, '').replace(TATWEEL, '');
}

/** Basisvorm voor vergelijking: zonder leestekens, met enkele spaties. */
function base(s, keepMarks) {
  let t = String(s).normalize('NFC').replace(TATWEEL, '');
  if (!keepMarks) t = t.replace(MARKS, '');
  return t.replace(PUNCT_AR, ' ').replace(/\s+/g, ' ').trim();
}

/** Lossere vorm om veelvoorkomende spellingfouten te herkennen (alleen voor hints). */
function loose(s) {
  return base(s, false)
    .replace(/[أإآٱ]/g, 'ا')
    .replace(/ى/g, 'ي')
    .replace(/ة/g, 'ه')
    .replace(/[ؤئ]/g, 'ء');
}

/** Zoeksleutel voor Arabisch: zonder harakat en leestekens, alif-, hamza-, ى- en ة-varianten gelijkgesteld. */
export function searchKeyAr(s) {
  return loose(s);
}

/** Wortel als zoeksleutel: alleen de letters, hamza-varianten gelijk (ك ت ب, ك-ت-ب, كتب → كتب). */
export function rootKey(s) {
  return String(s).replace(/[\s\-ـ،,.]/g, '').replace(/[أإآؤئ]/g, 'ء').replace(/ى/g, 'ي');
}

/** Lijkt de invoer op een wortel (2–4 losse Arabische letters, gescheiden door spatie, streepje of ـ)? */
export function looksLikeRoot(s) {
  return /^\s*[ء-ي](?:\s*[\s\-ـ]\s*[ء-ي]){1,3}\s*$/.test(String(s));
}

const ONE_MARK = /[ؐ-ًؚ-ٰٟۖ-ۭ]/;
const CASE_END = /[ً-ُْ]+$/; // tanwīn, naamvalsklinker of sukūn op de laatste letter
const SHADDA_CH = 'ّ';
const normRootLetter = (c) => ({ 'أ': 'ء', 'إ': 'ء', 'آ': 'ء', 'ؤ': 'ء', 'ئ': 'ء', 'ى': 'ي' }[c] || c);

/**
 * Patroon (wazn) van een gevocaliseerd woord bij een wortel: de wortelletters worden ف ع ل (bij vier letters
 * ف ع ل ل), met behoud van de harakat; lidwoord en naamvalsuitgang vallen weg. Gezocht wordt van rechts naar
 * links, zodat een voorvoegsel (مَـ in مَمْلَكَة) niet als wortelletter telt. Ontbreekt een wortelletter in het woord
 * (holle of defectieve vormen zoals قالَ of مَشى), dan geeft de functie null: liever geen patroon dan een fout patroon.
 * @param {string} ar  bijv. 'مَكْتَبَةٌ'
 * @param {string[]|string} root  bijv. ['ك','ت','ب'] of 'كتب'
 */
export function pattern(ar, root) {
  const radicals = [...(Array.isArray(root) ? root.join('') : String(root))].map(normRootLetter);
  if (radicals.length < 3 || radicals.length > 4) return null;
  // Letters met hun tekens.
  const units = [];
  for (const ch of String(ar).normalize('NFC').replace(/ـ/g, '').trim()) {
    if (ONE_MARK.test(ch)) { if (units.length) units[units.length - 1][1] += ch; }
    else if (/\s/.test(ch)) return null; // geen uitdrukkingen
    else units.push([ch, '']);
  }
  if (units.length > 3 && /[اٱ]/.test(units[0][0]) && units[1][0] === 'ل') {
    units.splice(0, 2);
    units[0][1] = units[0][1].replace(SHADDA_CH, ''); // zonneletter
  }
  // Voorzetsel ervoor (بِسُرْعَةٍ، بِالضَّبْطِ): geen los woord, geen patroon.
  if (units.length && units[0][0] === 'ب' && units[0][1].includes('ِ') && radicals[0] !== 'ب') return null;
  if (units.length > 1 && units[units.length - 1][0] === 'ا' && /[ً]/.test(units[units.length - 2][1])) units.pop();
  const last = units[units.length - 1];
  if (last) last[1] = last[1].replace(/[ً-ُْ]/g, '');
  if (!units.length) return null;
  // Eerst zonder uitgang van dualis/meervoud (-ān, -ūn, -īn, -āt, -ayn), anders het hele woord.
  const letters = units.map((u) => u[0]).join('');
  const m = units.length >= 5 && /(ان|ون|ين|ات)$/.exec(letters);
  return (m && match(units.slice(0, -2), radicals, units.slice(-2))) || match(units, radicals, []);
}

function match(units, radicals, suffix) {
  const slots = radicals.length === 4 ? ['ف', 'ع', 'ل', 'ل'] : ['ف', 'ع', 'ل'];
  const out = units.map((u) => [...u]);
  const mapped = new Array(out.length).fill(false);
  let k = radicals.length - 1;
  let merged = false;
  for (let i = out.length - 1; i >= 0 && k >= 0; i--) {
    const [ch, marks] = out[i];
    if (normRootLetter(ch) !== radicals[k]) continue;
    // Een letter met shadda kan twee gelijke wortelletters dekken (شَقَّة: ق = ع + ل).
    if (marks.includes(SHADDA_CH) && k > 0 && radicals[k - 1] === radicals[k]) {
      out[i] = [slots[k - 1] + 'ْ' + slots[k], marks.replace(SHADDA_CH, '')];
      k -= 2;
      merged = true;
    } else {
      out[i] = [slots[k], marks];
      k -= 1;
    }
    mapped[i] = true;
  }
  if (k >= 0) return null;
  const first = mapped.indexOf(true);
  // Samengetrokken verdubbeling na een voorvoegsel (مِظَلَّة، أَقَلُّ): het patroon is dan niet zichtbaar.
  if (merged && first > 0) return null;
  // Komt een wortelletter na het begin van de stam nóg eens voor (شَيْخوخَة), dan is de koppeling twijfelachtig.
  for (let i = first + 1; i < units.length; i++) {
    if (!mapped[i] && radicals.includes(normRootLetter(units[i][0]))) return null;
  }
  // Een zwakke laatste wortelletter op de nisba-uitgang (ثانَوِيّ) is geen echte koppeling.
  const lastMapped = mapped.lastIndexOf(true);
  if (lastMapped === units.length - 1 && units[lastMapped][0] === 'ي' && units[lastMapped][1].includes(SHADDA_CH) && suffix.length === 0) return null;
  return [...out, ...suffix].map(([c, mk]) => c + mk).join('');
}

/** Zoeksleutel voor transliteratie en Nederlands: kleine letters, zonder accenten, ʿ en ʾ. */
export function searchKeyLat(s) {
  return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[ʿʾ'’`-]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
}

// Darija heeft geen vaste spelling: dan tellen hamza-, ى/ي- en ة/ه-varianten niet als fout, en harakat nooit mee.
let looseSpelling = false;
export function setSpelling(cursus) {
  looseSpelling = cursus === 'darija';
}
/** Losse vorm voor Darija: ook هذا/هادا, een ā aan het eind als ا/ة en de g als گ/ڭ/ك gelijk. */
function darijaKey(s) {
  return loose(s).replace(/ذ/g, 'د').replace(/ث/g, 'ت').replace(/[گڭ]/g, 'ك').replace(/ه(?= |$)/g, 'ا').replace(/ء/g, '');
}

/**
 * Vergelijk een Arabisch antwoord met één of meer goede antwoorden.
 * Standaard zonder harakat; met strict worden ook de harakat vergeleken.
 * @returns {{ok: boolean, hint: string|null, match: string}}
 */
export function checkArabic(given, answers, { strict = false, final = false } = {}) {
  const list = Array.isArray(answers) ? answers : [answers];
  if (looseSpelling) {
    const want = darijaKey(given);
    const hit = want && list.find((a) => darijaKey(a) === want);
    return { ok: Boolean(hit), hint: null, match: hit || list[0] };
  }
  const g = base(given, strict);
  if (!g) return { ok: false, hint: null, match: list[0] };
  for (const a of list) {
    if (base(a, strict) === g) {
      if (final && !strict && !sameFinalVowel(given, a)) {
        return { ok: false, hint: 'De letters kloppen, maar de klinker aan het eind niet. Juist die klinker bepaalt hier de betekenis.', match: a };
      }
      return { ok: true, hint: null, match: a };
    }
  }
  if (strict) {
    for (const a of list) {
      if (base(a, false) === base(given, false)) {
        return { ok: false, hint: 'De letters kloppen, maar de harakat (klinkertekens) niet.', match: a };
      }
    }
  }
  for (const a of list) {
    if (loose(a) === loose(given)) {
      return { ok: false, hint: spellingHint(base(given, false), base(a, false)), match: a };
    }
  }
  return { ok: false, hint: null, match: list[0] };
}

/** Klinkertekens op de laatste letter (zonder sukūn), gesorteerd. */
function finalVowel(s) {
  const t = base(s, true);
  const m = t.match(/([ً-ّٰ]*)[ْ]?$/);
  return (m ? m[1] : '').split('').sort().join('');
}

/**
 * Voor vormen die alleen in de eindklinker verschillen (حالُكَ / حالُكِ):
 * goed als de laatste klinker overeenkomt. Heeft het antwoord geen eindklinker (of sukūn), dan altijd goed.
 */
function sameFinalVowel(given, answer) {
  const want = finalVowel(answer);
  return !want || finalVowel(given) === want;
}

function spellingHint(g, a) {
  const has = (s, re) => re.test(s);
  if (has(a, /[أإآ]/) || has(g, /[أإآ]/)) return 'Bijna goed: let op de hamza op of onder de alif (أ / إ / آ / ا).';
  if (has(a, /ة/) || has(g, /ة/)) return 'Bijna goed: let op het verschil tussen ta marbūṭa (ة) en hāʾ (ه).';
  if (has(a, /ى/) || has(g, /ى/)) return 'Bijna goed: let op alif maqṣūra (ى) tegenover yāʾ (ي).';
  return 'Bijna goed: let op de spelling van de hamza (ء / ؤ / ئ).';
}

/** Nederlands: hoofdletters, accenten, leestekens en dubbele spaties negeren. */
export function normalizeNl(s) {
  return String(s)
    .toLowerCase()
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[.,!?;:"'()\-–—…/]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

export function checkDutch(given, answers) {
  const g = normalizeNl(given);
  const list = Array.isArray(answers) ? answers : [answers];
  const hit = list.find((a) => normalizeNl(a) === g);
  return { ok: Boolean(g) && Boolean(hit), match: hit || list[0] };
}

export function isArabic(s) {
  return /[؀-ۿ]/.test(String(s));
}
