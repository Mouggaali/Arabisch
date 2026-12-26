// Voortgang: per les en periode, toetsresultaten, grammaticabeheersing, woordenschat, zwakke punten.

import { h, pct, icon, formatDate, escapeHtml } from '../core/util.js';
import { content } from '../core/content.js';
import { store } from '../core/store.js';
import { dueToday, dueCount, difficult } from '../core/srs.js';
import { ar, tr, meter } from '../ui/components.js';
import { PARTS } from '../ui/parts.js';
import { periodProgress, planProgress, partLevels, weakTags, vocabStats, activity, weekPlan, yearTargets, streak, todayGoal, PACE, retention, forecast, vocabGrowth, studyTime } from './progress-model.js';

export async function renderProgress(main) {
  const c = await content.curriculum();
  const levels = partLevels(c);
  const plan = planProgress(c);
  const vocab = vocabStats();
  const tags = Object.entries(store.state.tags)
    .map(([tag, v]) => ({ tag, ratio: v.goed / Math.max(1, v.goed + v.fout), n: v.goed + v.fout }))
    .sort((a, b) => a.ratio - b.ratio);
  const tests = c.order
    .filter((u) => store.state.lessen[u.id]?.toetsen.length)
    .map((u) => ({ u, list: store.state.lessen[u.id].toetsen }));
  const due = dueToday();
  const dueTotal = dueCount();
  const act = activity(14);
  const maxAct = Math.max(1, ...act.map((d) => d.kaarten + d.oefen));

  main.replaceChildren(
    h('div.page-head', h('h1', 'Voortgang'), h('p', 'Alles wat je tot nu toe gedaan hebt. Een eenheid telt als afgerond zodra je de toets gehaald hebt.')),
    planningPanel(c),
    memoryPanel(),
    h('div.grid-2',
      h('section.panel',
        h('h2', 'Totaal meerjarenplan'),
        h('div.kv', h('span.big-num', pct(plan.ratio)), h('span.soft', `${plan.done} / ${plan.total} eenheden`)),
        h('div', { style: { marginTop: '12px' } }, meter(plan.ratio)),
        h('h3', 'Beheersing per onderdeel'),
        h('div', Object.entries(PARTS).map(([k, p]) => h('div.tag-row', h('span', p.naam), meter(levels[k], p.kleur), h('span.pct', pct(levels[k]))))),
        ...c.jaren.map((j) => h('div', h('h3', `Jaar ${j.nr} · ${j.niveau}`),
          j.periodes.map((p) => {
            const pr = periodProgress(p);
            return h('div.tag-row', h('span.small', `P${p.nr} ${p.titel}`), meter(pr.ratio), h('span.pct', `${pr.done}/${pr.total}`));
          })))),
      h('div.stack',
        h('section.panel',
          h('h2', 'Woordenschat'),
          h('div.kv', h('span.big-num', vocab.totaal), h('span.soft', 'woorden in je flashcards')),
          h('div', { style: { marginTop: '12px' } },
            ['nieuw', 'lerend', 'beheerst'].map((k) => h('div.tag-row',
              h('span', k === 'beheerst' ? 'beheerst (interval ≥ 21 dagen)' : k), meter(vocab.totaal ? vocab[k] / vocab.totaal : 0, k === 'beheerst' ? 'var(--good)' : k === 'lerend' ? 'var(--part-woorden)' : 'var(--mid)'), h('span.pct', vocab[k])))),
          h('h3', 'Zelf kunnen geven (Nl → Ar)'),
          h('div',
            ['lerend', 'beheerst'].map((k) => h('div.tag-row',
              h('span', k === 'beheerst' ? 'beheerst (interval ≥ 21 dagen)' : 'lerend'), meter(vocab.totaal ? vocab.actief[k] / vocab.totaal : 0, k === 'beheerst' ? 'var(--good)' : 'var(--part-woorden)'), h('span.pct', vocab.actief[k])))),
          h('h3', 'Activiteit, laatste 14 dagen'),
          h('div', { style: { display: 'flex', alignItems: 'flex-end', gap: '4px', height: '64px' }, 'aria-hidden': 'true' },
            act.map((d) => h('div', { title: `${formatDate(d.key, { day: 'numeric', month: 'short' })}: ${d.kaarten} kaarten, ${d.oefen} vragen`, style: { flex: 1, height: `${Math.max(3, ((d.kaarten + d.oefen) / maxAct) * 100)}%`, borderRadius: '4px 4px 0 0', background: d.kaarten + d.oefen ? 'var(--chart-1)' : 'var(--track)' } }))),
          srTable('Activiteit per dag', ['Dag', 'Kaarten', 'Vragen'], act.map((d) => [formatDate(d.key, { day: 'numeric', month: 'short' }), d.kaarten, d.oefen]))),
        h('section.panel',
          h('h2', `Opnieuw oefenen (${dueTotal})`),
          due.length
            ? h('ul.list.rows', due.slice(0, 8).map((w) => h('li.kv', h('span', w.nl[0], h('span.soft.small', ` · ${w.lesCode}`)), h('span', ar(w.ar), tr(' ' + w.tr)))))
            : h('p.soft', 'Niets te herhalen vandaag.'),
          dueTotal ? h('a.btn.btn--small', { href: '#/kaarten', style: { marginTop: '12px' } }, 'Naar de flashcards') : null))),

    h('div.grid-2', { style: { marginTop: '18px' } },
      h('section.panel',
        h('h2', 'Grammaticale beheersing'),
        h('p.sub', 'Percentage goed per grammatica-onderwerp, uit oefeningen en toetsen. Laagste eerst.'),
        tags.length
          ? h('div', tags.map((t) => h('div.tag-row', h('span', content.tagLabel(t.tag), h('span.soft.small', ` (${t.n})`)), meter(t.ratio, t.ratio >= 0.7 ? 'var(--good)' : t.ratio >= 0.5 ? 'var(--mid)' : 'var(--bad)'), h('span.pct', pct(t.ratio)))))
          : h('p.soft', 'Nog geen gegevens.')),
      h('section.panel',
        h('h2', 'Toetsresultaten'),
        tests.length
          ? h('ul.list.rows', tests.map(({ u, list }) => {
              const best = Math.max(...list.map((t) => t.pct));
              return h('li.kv', h('span', h('b', u.code), ' ', u.titel, h('div.soft.small', `${list.length} poging${list.length > 1 ? 'en' : ''}, laatste ${list.at(-1).datum}`)),
                h('span', { style: { fontWeight: 700, color: best >= 0.7 ? 'var(--good)' : 'var(--bad)' } }, pct(best)));
            }))
          : h('p.soft', 'Nog geen toetsen gemaakt.'),
        h('h3', 'Zwakke punten'),
        weakTags().length
          ? h('ul.list.rows', weakTags().map((t) => h('li.review-row',
              h('span.review-row__main', `${content.tagLabel(t.tag)}: ${pct(t.ratio)} goed`),
              h('a.btn.btn--ghost.btn--small', { href: `#/herhalen/${encodeURIComponent(t.tag)}` }, 'Oefen'))))
          : h('p.soft', 'Nog geen duidelijke zwakke punten.'),
        weakTags().length ? h('a.btn.btn--small', { href: '#/herhalen', style: { marginTop: '10px' } }, 'Zwakke plekken oefenen', icon('arrow')) : null,
        difficult(8).length ? h('h3', 'Moeilijke woorden') : null,
        difficult(8).length ? h('ul.list.rows', difficult(8).map((w) => h('li.kv', h('span', w.nl[0], h('span.soft.small', ` · ${w.lapses}× vergeten`)), ar(w.ar)))) : null)));
}


/** Planning: startdatum, tempo, reeks en streefdatum per jaar (tempo van het leerplan). */
function planningPanel(c) {
  const w = weekPlan(c);
  const goal = todayGoal();
  const reeks = streak();
  return h('section.panel', { style: { marginBottom: '18px' } },
    h('h2', icon('calendar'), ' Planning'),
    h('p.sub', `Gestart op ${formatDate(w.start)} · week ${w.week} · tempo van het leerplan: ${String(PACE).replace('.', ',')} eenheid per week (vakanties meegerekend). `
      + (w.diff === 0 ? 'Je ligt op schema.' : w.diff > 0 ? `Je ligt ${w.diff} voor.` : `Je loopt ${-w.diff} achter.`)),
    h('div.kv', { style: { flexWrap: 'wrap', gap: '8px 24px', marginBottom: '10px' } },
      h('span', h('b', `${reeks}`), reeks === 1 ? ' dag op rij geoefend' : ' dagen op rij geoefend',
        store.state.reeks?.bevriezingen ? h('span.soft', ` · ❄ ${store.state.reeks.bevriezingen} bevriezing${store.state.reeks.bevriezingen > 1 ? 'en' : ''} beschikbaar`) : ''),
      h('span', 'Vandaag ', h('b', `${goal.gedaan}`), ` van je dagdoel ${goal.doel}`),
      w.next.length ? h('span', 'Deze week: ', h('b', w.next.map((u) => u.code).join(', '))) : '',
      h('span', 'Verwacht klaar: ', h('b', formatDate(w.eind, { month: 'long', year: 'numeric' })))),
    h('div', yearTargets(c).map((y) => h('div.tag-row.tag-row--date',
      h('span.small', `Jaar ${y.nr} · ${y.niveau.replace(/^Niveau\s*/, '')}`),
      meter(y.done / Math.max(1, y.eenheden)),
      h('span.small', { style: { whiteSpace: 'nowrap' } }, formatDate(y.datum, { month: 'short', year: 'numeric' }))))),
    h('p.soft.small', { style: { marginTop: '6px' } }, 'De datum per jaar is de streefdatum in het tempo van het leerplan. Startdatum en dagdoel pas je aan bij Instellingen.'));
}

/** Visueel verborgen tabel met de cijfers achter een grafiek (voor schermlezers). */
function srTable(caption, head, rows) {
  return h('table.sr-only', h('caption', caption),
    h('thead', h('tr', head.map((x) => h('th', { scope: 'col' }, x)))),
    h('tbody', rows.map((r) => h('tr', r.map((x, i) => (i ? h('td', String(x)) : h('th', { scope: 'row' }, String(x))))))));
}

const minutes = (m) => (m >= 60 ? `${Math.floor(m / 60)} u ${String(m % 60).padStart(2, '0')}` : `${m} min`);

/** Geheugen en tempo: retentie, prognose van herhalingen, groei van de woordenschat en studietijd. */
function memoryPanel() {
  const ret = retention(28);
  const fc = forecast(14);
  const grow = vocabGrowth(12);
  const tijd = studyTime(8);
  const doel = Math.max(1, store.settings.dagdoel || 20);
  const maxFc = Math.max(1, ...fc.map((d) => d.totaal));
  const piek = fc.find((d) => d.totaal > 2 * doel);
  const maxTijd = Math.max(1, ...tijd.weken.map((w) => w.min));
  const dag = (k) => formatDate(k, { day: 'numeric', month: 'short' });

  return h('section.panel', { style: { marginBottom: '18px' } },
    h('h2', 'Geheugen en tempo'),
    h('div.grid-2.memory-grid',
      h('div',
        h('h3', 'Retentie, laatste 4 weken'),
        ret.ratio == null
          ? h('p.soft', 'Nog geen herhalingen van woorden die je al kende. Na een paar dagen flashcards zie je hier hoeveel je onthoudt.')
          : h('div',
              h('div.kv', h('span.big-num', pct(ret.ratio)), h('span.soft.small', `${ret.onthouden} van ${ret.herhaald} herhalingen nog geweten`)),
              h('div.week-trend', ret.weken.map((w, i) => h('span', { class: w.ratio == null ? 'soft' : '' },
                h('small.soft', i === ret.weken.length - 1 ? 'deze week' : `${ret.weken.length - 1 - i} wk geleden`),
                w.ratio == null ? '–' : pct(w.ratio)))),
              h('p.soft.small', ret.ratio >= 0.95
                ? 'Heel hoog: je kunt gerust meer nieuwe kaarten per dag nemen.'
                : ret.ratio >= 0.8 ? 'Gezond: tussen 80 en 95% is het doel van spaced repetition.'
                  : 'Wat laag: neem tijdelijk minder nieuwe kaarten per dag (Instellingen) en herhaal elke dag.'))),
      h('div',
        h('h3', 'Herhalingen, komende 14 dagen'),
        h('div.fc-bars', { 'aria-hidden': 'true' },
          fc.map((d, i) => h('div.fc-bar', { title: `${i === 0 ? 'Vandaag (met achterstand)' : dag(d.key)}: ${d.herkennen} herkennen, ${d.actief} Nl → Ar` },
            h('span', { style: { height: `${Math.max(2, (d.totaal / maxFc) * 100)}%`, background: d.totaal ? 'var(--chart-1)' : 'var(--track)' } })))),
        h('div.kv.small.soft', h('span', 'vandaag'), h('span', dag(fc.at(-1).key))),
        srTable('Herhalingen per dag', ['Dag', 'Herkennen', 'Nl → Ar'], fc.map((d) => [dag(d.key), d.herkennen, d.actief])),
        h('p.soft.small', piek
          ? `Let op: ${piek === fc[0] ? 'vandaag' : 'op ' + dag(piek.key)} staan ${piek.totaal} kaarten, meer dan twee keer je dagdoel. Herhaal liever elke dag een beetje.`
          : `In totaal ${fc.reduce((s, d) => s + d.totaal, 0)} herhalingen in twee weken.`))),
    h('div.grid-2.memory-grid', { style: { marginTop: '8px' } },
      h('div',
        h('h3', 'Groei van je woordenschat, 12 weken'),
        growthChart(grow),
        h('div.legend.small', h('span', h('i.sw', { style: { background: 'var(--chart-1)' } }), 'kaarten'), h('span', h('i.sw', { style: { background: 'var(--chart-2)' } }), 'beheerst (herkennen)')),
        srTable('Woordenschat per week', ['Week tot', 'Kaarten', 'Beheerst'], grow.map((w) => [dag(w.key), w.kaarten, w.beheerst]))),
      h('div',
        h('h3', 'Studietijd per week'),
        h('div.kv', h('span.big-num', { style: { fontSize: '2rem' } }, minutes(tijd.weken.at(-1).min)), h('span.soft.small', `deze week · totaal ${minutes(tijd.totaal)}`)),
        h('div.fc-bars.fc-bars--short', { 'aria-hidden': 'true' },
          tijd.weken.map((w) => h('div.fc-bar', { title: `Week tot ${dag(w.tot)}: ${minutes(w.min)}` },
            h('span', { style: { height: `${Math.max(2, (w.min / maxTijd) * 100)}%`, background: w.min ? 'var(--chart-1)' : 'var(--track)' } })))),
        srTable('Studietijd per week', ['Week tot', 'Minuten'], tijd.weken.map((w) => [dag(w.tot), w.min])),
        h('p.soft.small', 'Tijd telt mee als de app open is en je iets doet (niet als hij op de achtergrond staat). Het leerplan rekent met 5–7 uur per week.'))));
}

/** Lijngrafiek (SVG) met twee reeksen: aantal kaarten en aantal beheerste kaarten per week. */
function growthChart(data) {
  const W = 320, H = 120, P = { l: 30, r: 8, t: 8, b: 6 };
  const max = Math.max(5, ...data.map((d) => d.kaarten));
  const nice = Math.ceil(max / 10) * 10;
  const x = (i) => P.l + (i / Math.max(1, data.length - 1)) * (W - P.l - P.r);
  const y = (v) => P.t + (1 - v / nice) * (H - P.t - P.b);
  const line = (k) => data.map((d, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(d[k]).toFixed(1)}`).join(' ');
  const grid = [0, nice / 2, nice].map((v) =>
    `<line x1="${P.l}" x2="${W - P.r}" y1="${y(v)}" y2="${y(v)}" class="g-grid"/><text x="${P.l - 6}" y="${y(v) + 4}" class="g-tick" text-anchor="end">${v}</text>`).join('');
  const last = data.length - 1;
  const hits = data.map((d, i) => `<rect x="${x(i) - 12}" y="0" width="24" height="${H}" fill="transparent"><title>${escapeHtml(`Week tot ${formatDate(d.key, { day: 'numeric', month: 'short' })}: ${d.kaarten} kaarten, ${d.beheerst} beheerst`)}</title></rect>`).join('');
  return h('div.growth', { html: `<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Groei van de woordenschat: van ${data[0].kaarten} naar ${data[last].kaarten} kaarten, waarvan ${data[last].beheerst} beheerst">
    ${grid}
    <path d="${line('kaarten')}" fill="none" stroke="var(--chart-1)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
    <path d="${line('beheerst')}" fill="none" stroke="var(--chart-2)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
    <circle cx="${x(last)}" cy="${y(data[last].kaarten)}" r="4" fill="var(--chart-1)" stroke="var(--sc-surface)" stroke-width="2"/>
    <circle cx="${x(last)}" cy="${y(data[last].beheerst)}" r="4" fill="var(--chart-2)" stroke="var(--sc-surface)" stroke-width="2"/>
    ${hits}
  </svg>` });
}
