// Een les, op twee manieren:
// - Lespad (#/les/<id> of #/les/<id>/pad/<stap>): de gewone weg. Korte stappen na elkaar, één ding per scherm (core/path.js).
// - Naslag (#/les/<id>/<onderdeel>): dezelfde les per onderdeel (woorden, uitleg, oefenen, toets), om iets op te zoeken of over te doen.

import { h, icon, rich, bidi, toast, pct, today } from '../core/util.js';
import { content } from '../core/content.js';
import { store, course } from '../core/store.js';
import { newCard } from '../core/srs.js';
import { speech } from '../core/speech.js';
import { ar, tr, playButton, reviewFlag, meter, rootChip } from '../ui/components.js';
import { PARTS } from '../ui/parts.js';
import { runExercises, score, smart, typeLabel } from '../exercises/runner.js';
import { applyTranslit, translitVisible } from '../ui/translit.js';
import { wordQuestions, grammarQuestions } from '../core/path.js';
import { pathState, stepDone, currentUnit } from './progress-model.js';

const ORDER = ['woorden', 'grammatica', 'oefeningen', 'toets'];
// Periodetoetsen en niveau-evaluaties hebben alleen een toets.
const TEST_ONLY = ['periodetoets', 'evaluatie'];

// Optioneel derde deel van de route: een woord-id (#/les/<id>/woorden/<woordId>) of het nummer van
// een grammaticaonderwerp (#/les/<id>/grammatica/<index>). Dat item wordt in beeld gebracht en kort uitgelicht.
export async function renderLesson(main, [id, part, target]) {
  const lesson = await content.lesson(id);
  if (!lesson) return renderPlanned(main, id);
  const parts = TEST_ONLY.includes(lesson.type) ? ['toets'] : ORDER;
  applyTranslit(lesson);
  const dialect = lesson.dialect || 'fusha';
  if (parts.length > 1 && !parts.includes(part)) {
    const path = pathState(lesson);
    if (target || path.next) return renderPath(main, lesson, dialect, path, target);
  }
  if (!parts.includes(part)) part = parts[0]; // alleen een toets, of een les die al helemaal klaar is: meteen de naslag

  const progress = store.lesson(id);

  const tabs = h('div.segment.parts', { role: 'tablist', 'aria-label': 'Onderdelen van de les' },
    parts.map((p) => h('button', {
      type: 'button', role: 'tab', 'aria-selected': String(p === part),
      onclick: () => (location.hash = `#/les/${id}/${p}`),
    }, h('span.dot', { style: { '--c': PARTS[p].kleur } }), PARTS[p].naam, progress.onderdelen[p] ? h('span.ok', { 'aria-label': 'afgerond' }, '✓') : null)));

  const body = h('section.panel', { 'aria-live': 'polite' });
  main.replaceChildren(
    h('header.panel.lesson-head',
      h('div',
        h('div.code', `Jaar ${lesson.unit.jaar} · Periode ${lesson.unit.periode} · ${lesson.code}`),
        h('h1', { style: { fontSize: 'var(--sc-t-xl)', marginTop: '4px' } }, lesson.titel),
        parts.length > 1 ? h('p.soft', { style: { margin: '4px 0 0' } }, 'Naslag: de hele les per onderdeel.') : h('ul.goals', lesson.leerdoelen.map((g) => h('li', { html: rich(g) })))),
      dialect === 'darija' && course.id !== 'darija' ? h('span.flag', 'Darija · moedertaalcontrole') : null,
      parts.length > 1 ? h('a.btn', { href: `#/les/${id}/pad/${(pathState(lesson).next || pathState(lesson).steps[0]).key}` }, progress.onderdelen.toets ? 'Loop de les opnieuw door' : 'Volg de les', icon('arrow')) : null),
    parts.length > 1 ? tabs : '',
    body);

  const views = { woorden: renderWords, grammatica: renderGrammar, oefeningen: renderPractice, toets: renderTest };
  await views[part](body, lesson, dialect);
  if (target) highlight(body.querySelector(`[data-target="${CSS.escape(target)}"]`));
}

/** Breng een item in beeld en licht het kort op (na de scroll naar boven van de router). */
function highlight(el) {
  if (!el) return;
  // Na de router (scrollTo 0) en de herberekening van de scroll-engine; daarom pas na 300 ms.
  setTimeout(() => {
    const top = el.getBoundingClientRect().top + window.scrollY - window.innerHeight / 3;
    window.scrollTo({ top: Math.max(0, top), behavior: 'auto' });
    el.classList.add('is-lit');
    setTimeout(() => el.classList.remove('is-lit'), 2600);
  }, 300);
}

/* ----------------------------------------------------------------- lespad -- */
function renderPath(main, lesson, dialect, path, key) {
  const { steps } = path;
  const step = steps.find((s) => s.key === key) || path.next || steps[0];
  const at = steps.indexOf(step);
  const href = (s) => `#/les/${lesson.id}/pad/${s.key}`;
  document.body.classList.add('is-focus');
  store.lesson(lesson.id);

  const body = h('section.panel.pad-body');
  main.replaceChildren(h('div.pad',
    h('header.pad-top',
      h('a.icon-btn', { href: '#/vandaag', title: 'Stoppen; je gaat later hier verder', 'aria-label': 'Les sluiten, je gaat later hier verder' }, icon('x')),
      h('nav.pad-steps', { 'aria-label': `Stap ${at + 1} van ${steps.length}` }, steps.map((s, i) => {
        const done = stepDone(lesson.id, s);
        const open = done || s === path.next || i <= at;
        return h(open ? 'a' : 'span', { href: open ? href(s) : null, class: [done ? 'is-done' : '', s === step ? 'is-now' : ''].join(' ').trim() || null, title: bidiPlain(s.titel), 'aria-label': `Stap ${i + 1}: ${bidiPlain(s.titel)}${done ? ', gedaan' : ''}`, 'aria-current': s === step ? 'step' : null });
      })),
      translitButton(),
      h('a.icon-btn', { href: `#/les/${lesson.id}/woorden`, title: 'Naslag: de hele les per onderdeel', 'aria-label': 'Naslag: de hele les per onderdeel' }, icon('book'))),
    at === 0
      ? h('div.pad-intro',
          h('div.code', `${lesson.code} · jaar ${lesson.unit.jaar}, periode ${lesson.unit.periode}`),
          h('h1', lesson.titel),
          h('ul.goals', lesson.leerdoelen.map((g) => h('li', { html: rich('Ik kan ' + g) }))))
      : h('div.pad-les', `${lesson.code} ${lesson.titel}`),
    body));

  function done() {
    store.markStep(lesson.id, step.key);
    // Alle stappen van een soort klaar: dan is dat onderdeel ook in de naslag afgerond.
    if (['woorden', 'grammatica'].includes(step.soort) && steps.every((s) => s.soort !== step.soort || stepDone(lesson.id, s))) {
      store.markPart(lesson.id, step.soort);
    }
    if (!steps.some((s) => s.soort === 'woorden')) store.markPart(lesson.id, 'woorden'); // herhalingsles zonder nieuwe woorden
    location.hash = href(steps[at + 1]);
  }

  const dock = (label, onclick, extra) => h('div.dock', h('div.pad-actions', extra || h('span'), h('button.btn.pad-next', { type: 'button', onclick }, label, icon('arrow'))));

  /** Twee vragen over wat je net zag; daarna vanzelf door naar de volgende stap. */
  function ask(items) {
    const host = h('div');
    // De leerdoelen maken plaats voor de vraag, zodat de antwoorden op de telefoon in beeld staan.
    main.querySelector('.pad-intro')?.replaceWith(h('div.pad-les', `${lesson.code} ${lesson.titel}`));
    body.replaceChildren(host);
    window.scrollTo(0, 0);
    runExercises(host, items, { mode: 'oefen', lessonId: lesson.id, dialect, lastLabel: 'Verder', onDone: done });
  }

  if (step.soort === 'woorden') {
    store.addCards(step.woorden.map((w) => newCard(w, lesson)));
    const vragen = wordQuestions(step, lesson);
    body.replaceChildren(
      h('h2', step.titel),
      h('p.sub', 'Luister, zeg het woord hardop na en kijk naar de vorm. Daarna volgen twee vragen.'),
      h('ul.list.rows.pad-words', step.woorden.map((w) => wordRow(w, dialect))),
      dock('Ik ken ze', () => (vragen.length ? ask(vragen) : done())));
  } else if (step.soort === 'grammatica') {
    const vragen = grammarQuestions(step, lesson);
    body.replaceChildren(
      h('article.gram-block', h('h2', { html: bidi(step.titel) }), step.punt.blokken.map((b) => renderBlock(b, dialect))),
      dock(vragen.length ? 'Ik snap het' : 'Verder', () => (vragen.length ? ask(vragen) : done())));
  } else if (step.soort === 'oefenen') {
    const host = h('div');
    body.replaceChildren(h('h2', step.titel), host);
    const start = () => runExercises(host, step.items, {
      mode: 'oefen', lessonId: lesson.id, dialect,
      onDone(results) {
        const s = score(results);
        store.recordSet(lesson.id, step.set, s.pct, lesson.oefeningen.length);
        host.replaceChildren(
          h('div.result-head', h('div.big-num', pct(s.pct)), h('div', h('b', `${s.points} van ${s.max} goed`),
            h('div.soft.small', s.pct >= 0.7 ? 'Mooi zo, door naar de volgende stap.' : 'Je kunt deze vragen nog eens doen, of doorgaan. Foute woorden komen terug in je kaarten.'))),
          dock('Verder', done, h('button.btn.btn--ghost', { type: 'button', onclick: start }, icon('refresh'), 'Nog eens')));
      },
    });
    start();
  } else {
    renderTest(body, lesson, dialect);
  }
}

/** In het lespad is de bovenbalk weg; daarom hier een eigen knop voor de transliteratie. */
function translitButton() {
  const btn = h('button.icon-btn', { type: 'button', title: 'Transliteratie aan/uit', 'aria-label': 'Transliteratie aan of uit',
    'aria-pressed': String(translitVisible()),
    onclick: () => { store.setSetting('translit', translitVisible() ? 'uit' : 'aan'); applyTranslit(); btn.setAttribute('aria-pressed', String(translitVisible())); } }, icon('latin'));
  return btn;
}

/** Titel zonder opmaak, voor title en aria-label. */
const bidiPlain = (t) => t.replace(/\{(?:ar|tr)\|([^}]+)\}/g, '$1').replace(/\*+/g, '');

function nextPartButton(lesson, part, label) {
  const i = ORDER.indexOf(part);
  const next = ORDER[i + 1];
  return h('div.btn-row', { style: { marginTop: '22px', justifyContent: 'flex-end' } },
    h('button.btn', {
      type: 'button',
      onclick: () => {
        store.markPart(lesson.id, part);
        location.hash = next ? `#/les/${lesson.id}/${next}` : '#/lessen';
      },
    }, label, icon('arrow')));
}

/* ------------------------------------------------------------ woordenschat -- */
/** Rij met een woordkaart: Arabisch groot, uitspraak en vertaling kleiner. */
function wordRow(w, dialect) {
  const row = h('li.word-row.row-hit', { dataset: { target: w.id } },
    playButton(w.ar, { dialect }),
    h('div', { style: { textAlign: 'right' } }, ar(w.ar, 'lg'), h('div', tr(w.tr))),
    h('div.nl-wrap', { onclick: () => row.classList.remove('hide-nl') },
      h('span.nl', w.nl.join(' · ')),
      w.notitie ? h('span.note', { html: rich(w.notitie) }) : null,
      w.wortel ? rootChip(w.wortel) : null),
    h('div', reviewFlag(w.review)));
  return row;
}

function renderWords(body, lesson, dialect) {
  if (!lesson.woorden.length) {
    body.replaceChildren(
      h('h2', 'Woordenschat'),
      h('p.sub', lesson.woordenUitleg || 'In deze eenheid komen geen nieuwe woorden. Herhaal de woorden van de vorige lessen in je flashcards.'),
      h('div.btn-row', h('a.btn.btn--ghost', { href: '#/kaarten' }, icon('cards'), 'Naar de flashcards')),
      nextPartButton(lesson, 'woorden', 'Naar de uitleg'));
    return;
  }
  const added = store.addCards(lesson.woorden.map((w) => newCard(w, lesson)));
  if (added) toast(`${added} woorden toegevoegd aan je flashcards`);

  let hideNl = false;
  const rows = lesson.woorden.map((w) => wordRow(w, dialect));
  const list = h('ul.list.rows.pad-words', rows);

  const toggle = h('button.btn.btn--ghost.btn--small', {
    type: 'button', 'aria-pressed': 'false',
    onclick: () => {
      hideNl = !hideNl;
      toggle.setAttribute('aria-pressed', String(hideNl));
      toggle.lastChild.textContent = hideNl ? 'Toon vertalingen' : 'Verberg vertalingen';
      rows.forEach((r) => r.classList.toggle('hide-nl', hideNl));
    },
  }, icon('eye'), h('span', 'Verberg vertalingen'));

  let playing = false;
  const playAll = h('button.btn.btn--ghost.btn--small', {
    type: 'button', disabled: !speech.available,
    onclick: async () => {
      if (playing) { playing = false; speech.stop(); return; }
      playing = true;
      for (const [i, w] of lesson.woorden.entries()) {
        if (!playing) break;
        rows[i].classList.add('is-lit');
        rows[i].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
        await new Promise((res) => speech.speak(w.ar, { dialect, onend: res }) || res());
        rows[i].classList.remove('is-lit');
        await new Promise((res) => setTimeout(res, 450));
      }
      playing = false;
    },
  }, icon('sound'), 'Alles afspelen');

  body.replaceChildren(
    h('h2', `Woordenschat · ${lesson.woorden.length} kernwoorden`),
    h('p.sub', 'Beluister elk woord en zeg het hardop na. Verberg daarna de vertalingen en test jezelf; tik op een vervaagde vertaling om hem te zien.'),
    h('div.btn-row', { style: { marginBottom: '10px' } }, toggle, playAll),
    list,
    nextPartButton(lesson, 'woorden', 'Naar de uitleg'));
}

/* -------------------------------------------------------------- grammatica -- */
function renderGrammar(body, lesson, dialect) {
  const blocks = lesson.grammatica.map((g, i) =>
    h('article.gram-block', { dataset: { target: String(i) } },
      h('h2', { html: bidi(g.titel) }),
      g.blokken.map((b) => renderBlock(b, dialect))));
  body.replaceChildren(...blocks, nextPartButton(lesson, 'grammatica', 'Naar de oefeningen'));
}

function renderBlock(b, dialect) {
  switch (b.type) {
    case 'tekst':
      return h('div.prose', (Array.isArray(b.md) ? b.md : [b.md]).map((p) => h('p', { html: rich(p) })));
    case 'waarom':
      return h('div.why', h('p', { style: { margin: 0 }, html: '<b>Waarom?</b> ' + rich(b.md) }));
    case 'letop':
      return h('div.inset', { style: { margin: '12px 0' } }, h('p', { style: { margin: 0 }, html: '<b>Let op:</b> ' + rich(b.md) }));
    case 'voorbeelden':
      return h('ul.list.rows.examples', b.items.map((x) =>
        h('li', playButton(x.ar, { dialect }), ar(x.ar), x.tr ? tr(x.tr) : null, h('span.nl', x.nl), x.review ? reviewFlag(x.review) : null)));
    case 'tabel':
      return h('div.table-scroll', h('table.conj',
        h('thead', h('tr', b.kop.map((k) => h('th', k)))),
        h('tbody', b.rijen.map((r) => h('tr', r.map((cell, i) => {
          if (b.arKolommen?.includes(i)) {
            const [arText, trText] = String(cell).split('|');
            return h('td.ar-cell', { lang: 'ar' }, arText, trText ? tr(trText) : null);
          }
          return h('td', cell);
        }))))));
    default:
      return null;
  }
}

/* -------------------------------------------------------------- oefeningen -- */
function renderPractice(body, lesson, dialect) {
  const progress = store.lesson(lesson.id);
  const sets = lesson.oefeningen;

  function overview() {
    body.replaceChildren(
      h('h2', 'Oefenen'),
      h('p.sub', 'Na elke vraag zie je direct of het goed is, met uitleg. Fout beantwoorde woorden komen vaker terug in je flashcards.'),
      h('ul.list.rows', sets.map((s, i) => {
        const best = progress.sets?.[i];
        return h('li', { style: { display: 'flex', alignItems: 'center', gap: '14px', justifyContent: 'space-between', flexWrap: 'wrap' } },
          h('div',
            h('b', s.titel),
            h('div.soft.small', `${s.items.length} vragen · ${[...new Set(s.items.map(typeLabel))].join(', ')}`)),
          h('div.btn-row',
            best != null ? h('span.small', { style: { color: best >= 0.7 ? 'var(--good)' : 'var(--mid)' } }, 'beste: ' + pct(best)) : null,
            h('button.btn.btn--small' + (best != null ? '.btn--ghost' : ''), { type: 'button', onclick: () => run(i) }, best != null ? 'Opnieuw' : 'Start')));
      })),
      progress.onderdelen.oefeningen ? nextPartButton(lesson, 'oefeningen', 'Naar de toets') : h('p.soft.small', { style: { marginTop: '16px' } }, 'Maak elke set minstens één keer om dit onderdeel af te ronden.'));
  }

  function run(i) {
    const set = sets[i];
    const host = h('div');
    body.replaceChildren(h('h2', set.titel), host);
    runExercises(host, set.items, {
      mode: 'oefen', lessonId: lesson.id, dialect,
      onDone(results) {
        const s = score(results);
        store.recordSet(lesson.id, i, s.pct, sets.length);
        host.replaceChildren(
          h('div.result-head', h('div.big-num', pct(s.pct)), h('div', h('b', `${s.points} van ${s.max} goed`), h('div.soft.small', s.pct >= 0.7 ? 'Mooi zo. Ga door naar de volgende set.' : 'Herhaal deze set nog eens; de uitleg bij elke fout helpt je.'))),
          h('div.btn-row', { style: { marginTop: '18px' } },
            h('button.btn.btn--ghost', { type: 'button', onclick: () => run(i) }, icon('refresh'), 'Opnieuw'),
            h('button.btn', { type: 'button', onclick: overview }, 'Terug naar de sets')));
      },
    });
  }

  overview();
}

/* -------------------------------------------------------------------- toets -- */
function renderTest(body, lesson, dialect) {
  const progress = store.lesson(lesson.id);
  const t = lesson.toets;
  const drempel = t.drempel ?? 0.7;

  function intro() {
    const last = progress.toetsen.at(-1);
    body.replaceChildren(
      h('h2', 'Toets'),
      h('p.sub', `${t.items.length} vragen over de hele les. Je krijgt pas aan het eind je score en de uitleg. Geslaagd vanaf ${pct(drempel)}.`),
      progress.toetsen.length
        ? h('div.inset', { style: { marginBottom: '16px' } },
            h('b', 'Eerdere pogingen'),
            h('ul.list', progress.toetsen.slice(-5).reverse().map((r) =>
              h('li.kv', { style: { padding: '6px 0' } }, h('span', r.datum), h('span', { style: { color: r.pct >= r.drempel ? 'var(--good)' : 'var(--bad)', fontWeight: 650 } }, pct(r.pct))))))
        : '',
      h('button.btn', { type: 'button', onclick: start }, last ? 'Toets opnieuw maken' : 'Start de toets'));
  }

  function start() {
    const host = h('div');
    body.replaceChildren(h('h2', 'Toets'), host);
    runExercises(host, t.items, {
      mode: 'toets', lessonId: lesson.id, dialect,
      onDone(results) {
        const s = score(results);
        const perTag = {};
        for (const r of results) {
          const tag = r.item.tag || 'overig';
          perTag[tag] ||= { goed: 0, totaal: 0 };
          perTag[tag].totaal++;
          perTag[tag].goed += r.ok ? 1 : r.deels || 0;
        }
        store.recordTest(lesson.id, { datum: today(), pct: s.pct, punten: s.points, max: s.max, drempel, perTag });
        showResult(host, results, s, perTag);
      },
    });
  }

  function showResult(host, results, s, perTag) {
    const passed = s.pct >= drempel;
    const tab = document.querySelector('.parts [aria-selected="true"]');
    if (passed && tab && !tab.querySelector('.ok')) tab.append(h('span.ok', { 'aria-label': 'afgerond' }, '✓'));
    host.replaceChildren(
      h('div.result-head',
        h('div', h('div.big-num', { style: { color: passed ? 'var(--good)' : 'var(--bad)' } }, pct(s.pct))),
        h('div',
          h('h3', { style: { margin: 0, fontSize: '1.3rem' } }, passed ? 'Geslaagd' : 'Nog niet geslaagd'),
          h('p.soft', { style: { margin: '4px 0 0' } }, `${s.points} van ${s.max} punten. ${passed ? 'Deze les is afgerond.' : `Je hebt ${pct(drempel)} nodig. Bekijk de uitleg hieronder en oefen de onderdelen in het rood.`}`))),
      h('h3', 'Per onderdeel'),
      h('div', Object.entries(perTag).map(([tag, v]) =>
        h('div.tag-row', h('span', content.tagLabel(tag)), meter(v.goed / v.totaal, v.goed / v.totaal >= 0.7 ? 'var(--good)' : 'var(--bad)'), h('span.pct', pct(v.goed / v.totaal))))),
      h('h3', 'Alle vragen'),
      h('ul.list.rows.result-list', results.map((r, i) =>
        h('li',
          h('span.mark' + (r.ok ? '.good' : '.bad'), r.ok ? '✓' : '✗'),
          h('div', h('b', `${i + 1}. ${typeLabel(r.item)}`), r.item.vraag || r.item.bron || r.item.nl || r.item.opdracht ? h('span.soft', { html: ' · ' + rich(r.item.vraag || r.item.bron || r.item.nl || r.item.opdracht) }) : null),
          !r.ok ? h('div.detail',
            r.samenvatting ? h('div', r.samenvatting) : null,
            h('div', 'Jouw antwoord: ', smart(r.gegeven || '(leeg)')),
            h('div', 'Juist: ', smart(r.juist)),
            r.hint ? h('div', r.hint) : null,
            r.item.uitleg ? h('div', { html: rich(r.item.uitleg) }) : null) : null))),
      h('div.btn-row', { style: { marginTop: '20px' } },
        h('button.btn.btn--ghost', { type: 'button', onclick: intro }, icon('refresh'), 'Opnieuw'),
        passed ? h('a.btn', { href: '#/vandaag' }, 'Verder', icon('arrow')) : h('a.btn', { href: `#/les/${lesson.id}/oefeningen` }, 'Oefen de les')));
    window.scrollTo(0, 0);
    // Na een voldoende kun je meteen door met de volgende eenheid.
    if (passed) content.curriculum().then((c) => {
      const next = currentUnit(c);
      if (next && host.isConnected) host.querySelector('.btn-row:last-child').append(h('a.btn.btn--ghost', { href: `#/les/${next.id}` }, `Meteen naar ${next.code}`));
    });
  }

  intro();
}

/* -------------------------------------------------- les nog niet uitgewerkt -- */
async function renderPlanned(main, id) {
  const unit = await content.unit(id);
  if (!unit) {
    main.replaceChildren(h('div.panel.empty', 'Deze les bestaat niet. ', h('a', { href: '#/lessen' }, 'Naar de route')));
    return;
  }
  main.replaceChildren(h('section.panel',
    h('div.code.soft.small', `Jaar ${unit.jaar} · Periode ${unit.periode} · ${unit.code}`),
    h('h1', { style: { fontSize: 'var(--sc-t-xl)', margin: '4px 0 10px' } }, unit.titel),
    unit.grammatica ? h('p', { html: '<b>Grammatica:</b> ' + rich(unit.grammatica) }) : null,
    unit.leerdoel ? h('p', 'Leerdoel: ik kan ' + unit.leerdoel) : null,
    h('p.soft', 'Deze les staat in het leerplan maar is nog niet uitgewerkt. Ze wordt toegevoegd in fase 4.'),
    h('a.btn.btn--ghost', { href: '#/lessen' }, icon('back'), 'Route')));
}
