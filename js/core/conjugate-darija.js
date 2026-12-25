// Vervoeging in het Marokkaans Darija. De klinkers verspringen per werkwoord (ktəb → kətbat), daarom staan de
// stammen in content/darija/werkwoorden.json en zet deze module alleen voor- en achtervoegsels erbij:
//   stammen: { verleden:  { ik, hij, zij, zij_mv },   // ik = stam vóór -t, -ti, -na, -tu
//              heden:     { enk, jij_v, mv },          // zonder voorvoegsel; jij_v en mv met hun uitgang
//              gebiedend?: { jij_m, jij_v, jullie } }   // alleen als die afwijkt van het heden (سير)
// Elke stam is [arabisch, transliteratie].

export const PERSONS = [
  { id: 'ana', ar: 'أنا', tr: 'āna', nl: 'ik', groep: 'enkelvoud' },
  { id: 'nta', ar: 'نتا', tr: 'nta', nl: 'jij (m)', groep: 'enkelvoud' },
  { id: 'nti', ar: 'نتي', tr: 'nti', nl: 'jij (v)', groep: 'enkelvoud' },
  { id: 'huwa', ar: 'هو', tr: 'huwa', nl: 'hij', groep: 'enkelvoud' },
  { id: 'hiya', ar: 'هي', tr: 'hiya', nl: 'zij (ev)', groep: 'enkelvoud' },
  { id: 'hna', ar: 'حنا', tr: 'ḥna', nl: 'wij', groep: 'meervoud' },
  { id: 'ntuma', ar: 'نتوما', tr: 'ntuma', nl: 'jullie', groep: 'meervoud' },
  { id: 'huma', ar: 'هوما', tr: 'huma', nl: 'zij (mv)', groep: 'meervoud' },
];

export const TENSES = {
  heden: { naam: 'Tegenwoordige tijd (met كا)', kort: 'Heden' },
  verleden: { naam: 'Verleden tijd', kort: 'Verleden' },
  toekomst: { naam: 'Toekomst (met غادي)', kort: 'Toekomst' },
  kaal: { naam: 'Kale vorm (na بغيت، خاصني، نقدر)', kort: 'Kaal' },
  gebiedend: { naam: 'Gebiedende wijs', kort: 'Gebiedend' },
  nietHeden: { naam: 'Ontkenning in het heden (ما … ش)', kort: 'Niet · heden' },
  nietVerleden: { naam: 'Ontkenning in het verleden (ما … ش)', kort: 'Niet · verleden' },
};

const PAST = { ana: ['ت', 't'], nta: ['تي', 'ti'], nti: ['تي', 'ti'], hna: ['نا', 'na'], ntuma: ['تو', 'tu'] };
const PAST_STEM = { huwa: 'hij', hiya: 'zij', huma: 'zij_mv' };
const PRE = { ana: ['ن', 'n'], nta: ['ت', 't'], nti: ['ت', 't'], huwa: ['ي', 'y'], hiya: ['ت', 't'], hna: ['ن', 'n'], ntuma: ['ت', 't'], huma: ['ي', 'y'] };
const PRESENT_STEM = { nti: 'jij_v', hna: 'mv', ntuma: 'mv', huma: 'mv' };
const IMPERATIVE = { nta: 'jij_m', nti: 'jij_v', ntuma: 'jullie' };
const GHADI = { nti: 'غادية', hiya: 'غادية', hna: 'غاديين', ntuma: 'غاديين', huma: 'غاديين' };

const isVowel = (c) => 'aeiouāēīōūə'.includes(c);
/** Twee medeklinkers aan het begin van de stam vragen een ə na het voorvoegsel (n-ktəb → nəktəb). */
const needsSchwa = (stem) => !isVowel(stem[0]) && stem[1] && !isVowel(stem[1]);

/** Vóór een achtervoegsel klinkt een klinker aan het eind lang: katʿərfi → ma katʿərfīš, bġi- → bġīt. */
const lang = (tr) => tr.replace(/[aiu]$/, (c) => ({ a: 'ā', i: 'ī', u: 'ū' })[c]);

function past(st, p) {
  if (PAST[p]) return [st.verleden.ik[0] + PAST[p][0], lang(st.verleden.ik[1]) + PAST[p][1]];
  return st.verleden[PAST_STEM[p]];
}
function present(st, p, ka) {
  const [ar, tr] = st.heden[PRESENT_STEM[p] || 'enk'];
  const [pa, pt] = PRE[p];
  return ka ? ['كا' + pa + ar, 'ka' + pt + tr] : [pa + ar, pt + (needsSchwa(tr) ? 'ə' : '') + tr];
}

export function conjugate(verb, tijd) {
  if (!TENSES[tijd]) throw new Error(`Onbekende tijd of wijs: ${tijd}`);
  const st = verb.stammen;
  return PERSONS.map((person) => {
    const p = person.id;
    const form = ([ar, tr], alt) => ({ person, ar, tr, ...(alt ? { alt } : {}) });
    const not = ([ar, tr]) => {
      const a = ar.replace(/ى$/, 'ا'); // ى staat alleen aan het woordeinde: كانتعشى → ما كانتعشاش
      return form([`ما ${a}ش`, `ma ${lang(tr)}š`], [`ما${a}ش`]); // aan elkaar geschreven is ook gewoon
    };
    if (tijd === 'verleden') return form(past(st, p));
    if (tijd === 'heden') return form(present(st, p, true));
    if (tijd === 'kaal') return form(present(st, p, false));
    if (tijd === 'nietVerleden') return not(past(st, p));
    if (tijd === 'nietHeden') return not(present(st, p, true));
    if (tijd === 'toekomst') {
      const [ar, tr] = present(st, p, false);
      return form([`غادي ${ar}`, `ġādi ${tr}`], [...(GHADI[p] ? [`${GHADI[p]} ${ar}`] : []), `غا ${ar}`]);
    }
    const k = IMPERATIVE[p];
    if (!k) return { person, ar: '', tr: '' };
    return form(st.gebiedend ? st.gebiedend[k] : st.heden[{ jij_m: 'enk', jij_v: 'jij_v', jullie: 'mv' }[k]]);
  });
}
