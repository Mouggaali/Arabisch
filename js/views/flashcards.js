// Flashcards met SM-2 en een aparte planning per richting.
// - Herkennen: Arabisch → Nederlands (omdraaien en zelf beoordelen).
// - Actief: Nederlands → Arabisch. Je typt het antwoord (instelling kaartTypen); om de beurt een woord of een
//   zinskaart (woord invullen in een echte zin uit content/zinnen.json).
// - Luisteren: alleen geluid op de voorkant; gebruikt de planning van herkennen.

import { h, icon } from '../core/util.js';
import { store, course } from '../core/store.js';
import { content } from '../core/content.js';
import { dueToday, grade, preview, GRADES, allCards } from '../core/srs.js';
import { checkArabic } from '../core/arabic.js';
import { speech } from '../core/speech.js';
import { ar, tr, playButton, answerField } from '../ui/components.js';
import { masteredCount, todayGoal } from './progress-model.js';

let mode = 'herkennen'; // 'herkennen' | 'actief' | 'luisteren'
let clozeTurn = false; // om de beurt een zinskaart (als het woord een zin heeft)

const MODES = [
  ['herkennen', 'Ar → Nl', 'Arabisch → Nederlands: herkennen'],
  ['actief', 'Nl → Ar', 'Nederlands → Arabisch: zelf het Arabisch geven'],
  ['luisteren', 'Luisteren', 'Luisteren: wat hoor je?'],
];

/** Welke planning een modus gebruikt. */
const schedOf = (m) => (m === 'actief' ? 'actief' : 'herkennen');

export function renderFlashcards(main) {
  if (mode === 'luisteren' && !speech.available) {
    // Stemmen laden soms later: dan opnieuw tekenen zodra ze er zijn.
    speech.onVoices(() => { if (location.hash.startsWith('#/kaarten')) renderFlashcards(main); });
  }
  let queue = dueToday({ dir: schedOf(mode) });
  // Luisteren: alleen kaarten met een opname of als de browser een Arabische stem heeft.
  if (mode === 'luisteren') queue = queue.filter((c) => speech.canSpeak(c.ar, c.dialect));
  let flipped = false;
  let done = 0;

  const counts = { herkennen: dueToday().length, actief: dueToday({ dir: 'actief' }).length };
  counts.luisteren = counts.herkennen;
  const dirSeg = h('div.segment', { role: 'tablist', 'aria-label': 'Soort kaart' },
    MODES.map(([k, label, full]) => {
      const off = k === 'luisteren' && !speech.available;
      return h('button', {
        type: 'button', role: 'tab', 'aria-selected': String(mode === k), 'aria-label': `${full} (${counts[k]})`,
        disabled: off, title: off ? 'Geen Arabische stem op dit apparaat (zie Instellingen)' : full,
        onclick: () => { mode = k; renderFlashcards(main); },
      }, label, counts[k] ? h('small.seg-count', String(counts[k])) : '');
    }));
  const listenBtn = dirSeg.lastElementChild;
  speech.onVoices(() => { listenBtn.disabled = !speech.available; if (speech.available) listenBtn.title = MODES[2][2]; });

  const stageEl = h('div.card-stage');
  const panel = h('section.panel', stageEl);
  const counter = h('span.soft');

  main.replaceChildren(
    h('div.page-head', h('h1', 'Flashcards'),
      h('p', 'Eerst herken je een woord, daarna geef je het zelf. De app plant wanneer het terugkomt.')),
    h('div.btn-row.card-toolbar', dirSeg, counter),
    panel);

  function update() {
    counter.replaceChildren(queue.length ? `${done} gedaan · nog ${queue.length}` : '');
    // Dagdoel gehaald met kaarten: je mag door naar de les, ook al liggen er nog meer.
    if (done && queue.length && todayGoal().kaartenKlaar) counter.append(' · ', h('a', { href: '#/vandaag' }, 'genoeg voor vandaag'));
  }

  async function show() {
    update();
    const card = queue[0];
    if (!card) return finished();
    flipped = false;
    keyHandler = null;
    const dir = schedOf(mode);
    const typing = mode === 'actief' && store.settings.kaartTypen !== false;

    // Zinskaart? Alleen zinnen uit lessen die je begonnen bent, en om de beurt.
    let zin = null;
    if (typing && card.dialect === course.dialect) {
      const zinnen = (await content.sentencesFor(card.id)).filter((z) => store.state.lessen[z.les]);
      if (zinnen.length && (clozeTurn = !clozeTurn)) zin = zinnen[(card.actief?.reps || 0) % zinnen.length];
      if (queue[0] !== card) return; // intussen al verder
    }
    const expected = zin ? zin.ar.slice(zin.begin, zin.begin + zin.lengte) : card.ar;
    const play = (text = card.ar) => h('div.card-play', playButton(text, { dialect: card.dialect }));

    // Voorkant
    let front;
    let field = null;
    if (mode === 'herkennen') {
      front = h('div', ar(card.ar, 'xl'), play());
    } else if (mode === 'luisteren') {
      front = h('div', h('div.soft', 'Wat hoor je?'), h('div.card-play.card-play--big', playButton(card.ar, { dialect: card.dialect, label: 'Nog een keer beluisteren' })));
    } else if (zin) {
      front = h('div',
        h('div.soft.small', 'Vul het ontbrekende woord in, in de vorm die in de zin past'),
        h('p.cloze', { lang: 'ar', dir: 'rtl' },
          zin.ar.slice(0, zin.begin), h('span.cloze-gap', { 'aria-label': 'ontbrekend woord' }, ' '.repeat(8)), zin.ar.slice(zin.begin + zin.lengte)),
        h('p.cloze-nl', zin.nl),
        h('div.soft.small', 'Woord: ', h('b', card.nl.join(' · '))));
    } else {
      front = h('div', h('div.card-nl', card.nl.join(' · ')));
    }

    // Achterkant
    const back = h('div.card-back.hidden',
      mode === 'actief'
        ? zin
          ? h('div',
              h('p.cloze', { lang: 'ar', dir: 'rtl' }, zin.ar.slice(0, zin.begin), h('mark.cloze-hit', expected), zin.ar.slice(zin.begin + zin.lengte)),
              zin.tr ? h('div', tr(zin.tr)) : '',
              h('div.soft.small', { style: { marginTop: '6px' } }, 'Basisvorm: ', ar(card.ar), ' ', tr(card.tr)),
              play(zin.ar))
          : h('div', ar(card.ar, 'xl'), h('div', tr(card.tr)), play())
        : h('div', mode === 'luisteren' ? ar(card.ar, 'xl') : '', h('div.nl', card.nl.join(' · ')), h('div', tr(card.tr))));

    const labels = preview(card, dir);
    const grades = h('div.grade-row.hidden',
      gradeBtn('again', 'Opnieuw', labels.opnieuw, GRADES.opnieuw, '1'),
      gradeBtn('hard', 'Moeilijk', labels.moeilijk, GRADES.moeilijk, '2'),
      gradeBtn('good', 'Goed', labels.goed, GRADES.goed, '3'),
      gradeBtn('easy', 'Makkelijk', labels.makkelijk, GRADES.makkelijk, '4'));
    const result = h('div.card-result', { 'aria-live': 'polite' });

    let controls;
    if (typing) {
      field = answerField({ arabic: true, placeholder: zin ? 'het woord' : 'Arabisch', onEnter: () => check() });
      controls = h('div.card-answer',
        field.el,
        h('div.btn-row', { style: { justifyContent: 'center', marginTop: '12px' } },
          h('button.btn', { type: 'button', onclick: () => check() }, 'Controleer'),
          h('button.btn.btn--ghost', { type: 'button', onclick: () => check(true) }, 'Weet ik niet')));
    } else {
      controls = h('button.btn', { type: 'button', onclick: () => flip() }, 'Toon antwoord');
    }

    function flip(focusCls = 'good') {
      flipped = true;
      back.classList.remove('hidden');
      grades.classList.remove('hidden');
      controls.remove();
      if (mode !== 'herkennen') speech.speak(zin ? zin.ar : card.ar, { dialect: card.dialect });
      grades.querySelector('.' + focusCls).focus({ preventScroll: true });
    }

    /** Getypt antwoord nakijken (of 'weet ik niet'), dan de achterkant tonen met de juiste knop voorgeselecteerd. */
    function check(giveUp = false) {
      const given = giveUp ? '' : field.input.value.trim();
      if (!giveUp && !given) { field.input.focus(); return; }
      const res = giveUp ? { ok: false, hint: null } : checkArabic(given, zin ? expected : [expected, ...(card.alt || [])]);
      let hint = res.hint;
      if (!res.ok && zin && !giveUp && checkArabic(given, card.ar).ok) {
        hint = 'Dat is de basisvorm. In deze zin heeft het woord een andere vorm (zie hieronder).';
      }
      result.replaceChildren(
        giveUp
          ? h('div.feedback-line.is-bad', 'Kijk goed naar het antwoord en probeer het de volgende keer opnieuw.')
          : h('div.feedback-line', { class: res.ok ? 'is-good' : 'is-bad' },
              res.ok ? '✓ Goed!' : '✗ Niet goed',
              res.ok ? '' : h('span', ' · jij: ', ar(given))),
        hint ? h('div.soft.small', hint) : '');
      field.input.disabled = true;
      flip(res.ok ? 'good' : 'again');
    }

    function gradeBtn(cls, label, sub, q, key) {
      return h('button.btn.' + cls, { type: 'button', 'aria-keyshortcuts': key, onclick: () => answer(q) }, label, h('small', sub));
    }
    function answer(q) {
      const wasNew = dir === 'herkennen' && card.isNew;
      const wasKnown = dir === 'actief' ? Boolean(card.actief?.reps || card.actief?.lapses) : !card.isNew;
      store.putCard(card.id, grade(card, q, dir));
      if (wasNew) store.countDay('nieuw');
      store.countDay('kaarten');
      if (wasKnown) store.countReview(q >= 3, masteredCount());
      queue.shift();
      if (q < 3) queue.splice(Math.min(queue.length, 3), 0, store.card(card.id)); // komt na een paar kaarten terug
      done++;
      show();
    }

    stageEl.replaceChildren(h('div.card-inner', { dataset: { card: card.id, mode } },
      h('div.soft.small', { style: { marginBottom: '10px' } },
        mode === 'herkennen' && card.isNew ? 'Nieuw woord' : zin ? `Zinskaart · les ${card.lesCode}` : `Les ${card.lesCode}`),
      front, result, back, h('div' + (typing ? '' : '.card-controls'), { style: { marginTop: '18px' } }, controls), grades));

    if (mode === 'luisteren') speech.speak(card.ar, { dialect: card.dialect });
    if (field) field.input.focus({ preventScroll: true });

    keyHandler = (e) => {
      if (e.target.matches?.('input, textarea, select')) return;
      if (!flipped && !typing && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); flip(); }
      else if (flipped && ['1', '2', '3', '4'].includes(e.key)) answer([GRADES.opnieuw, GRADES.moeilijk, GRADES.goed, GRADES.makkelijk][Number(e.key) - 1]);
    };
  }

  function finished() {
    keyHandler = null;
    const total = allCards().length;
    const other = mode === 'actief' ? counts.herkennen : counts.actief;
    stageEl.replaceChildren(h('div',
      h('div', { style: { fontSize: '1.4rem', fontWeight: 650 } }, done ? 'Klaar in deze richting' : total ? 'Niets te herhalen' : 'Nog geen kaarten'),
      h('p.soft', !total
        ? 'Open de woordenschat van een les; de woorden worden dan automatisch flashcards.'
        : mode === 'actief' && !done && !allCards().some((c) => c.actief)
          ? 'Een woord komt hier pas als je het eerst herkend hebt (Ar → Nl).'
          : 'Je volgende herhalingen staan voor de komende dagen klaar.'),
      h('div.btn-row', { style: { justifyContent: 'center' } },
        other && mode !== 'luisteren'
          ? h('button.btn', { type: 'button', onclick: () => { mode = mode === 'actief' ? 'herkennen' : 'actief'; renderFlashcards(main); } },
              mode === 'actief' ? `Nog ${other} om te herkennen` : `Nog ${other} Nl → Ar`, icon('arrow'))
          : '',
        h('a.btn' + (other && mode !== 'luisteren' ? '.btn--ghost' : ''), { href: '#/vandaag' }, total ? 'Verder' : 'Naar Vandaag'))));
  }

  show();
}

let keyHandler = null;
document.addEventListener('keydown', (e) => {
  if (location.hash.startsWith('#/kaarten')) keyHandler?.(e);
});
