// Route: het leerplan als weg. Elke periode is een stuk van de weg; de eenheden liggen er als stenen op,
// de leesteksten ernaast en de toetsen als ster. De weg is gekleurd tot waar je bent.

import { h, icon, bidi } from '../core/util.js';
import { content } from '../core/content.js';
import { store } from '../core/store.js';
import { meter } from '../ui/components.js';
import { unitStatus, periodProgress, planProgress, currentUnit } from './progress-model.js';

const SOORT = { les: '', herhaling: 'Herhaling', darija: 'Darija', periodetoets: 'Periodetoets', evaluatie: 'Niveau-evaluatie' };
const TOETS = ['periodetoets', 'evaluatie'];
const RIJ = 84; // hoogte van een rij in px (gelijk aan --rij in app.css)
const BOCHT = [0, 26, 44, 50, 44, 26, 0, -14]; // zijwaartse uitslag van de weg per rij

export async function renderLessons(main) {
  const c = await content.curriculum();
  const texts = await content.texts().catch(() => []);
  const nu = currentUnit(c);
  const plan = planProgress(c);
  const toets = nu && c.order.slice(c.order.indexOf(nu)).find((u) => TOETS.includes(u.type));
  const nog = toets ? c.order.indexOf(toets) - c.order.indexOf(nu) : 0;

  main.replaceChildren(
    h('div.page-head', h('h1', 'Route'),
      h('p', nu
        ? `${plan.done} van ${plan.total} eenheden gehaald. ${nog ? `Nog ${nog} tot ${toets.titel}.` : 'Nu aan de beurt: de toets.'}`
        : 'Je hebt de hele route afgelegd.')),
    ...c.jaren.map((jaar) =>
      h('section.year',
        h('h2', `Jaar ${jaar.nr}`, h('small', jaar.titel)),
        jaar.periodes.map((p) => {
          const prog = periodProgress(p);
          const open = nu ? p.eenheden.includes(nu) : p === c.jaren.at(-1).periodes.at(-1);
          const body = h('div');
          // De weg pas tekenen als de periode open is: dat scheelt honderden rijen.
          const draw = () => { if (!body.firstChild) body.append(road(p, jaar, texts, nu)); };
          if (open) draw();
          return h('details.period' + (prog.done === prog.total ? '.is-done' : ''), { open, ontoggle: (e) => e.target.open && draw() },
            h('summary', h('h3', `Periode ${p.nr}`, h('small', p.titel)), h('span.small.soft', `${prog.done}/${prog.total}`), meter(prog.ratio, 'var(--road)', true)),
            body);
        }))));
  // Bij een lange route meteen naar de plek waar je bent (na de scroll naar boven van de router).
  const here = main.querySelector('.stop.is-now');
  if (here && plan.done) setTimeout(() => window.scrollTo(0, Math.max(0, here.getBoundingClientRect().top + window.scrollY - window.innerHeight / 3)), 60);
}

function road(p, jaar, texts, nu) {
  const mine = texts.filter((t) => t.jaar === jaar.nr && t.periode === p.nr);
  const stops = p.eenheden.flatMap((u) => [{ u }, ...mine.filter((t) => t.naLes === u.id).map((t) => ({ t }))]);
  mine.filter((t) => !p.eenheden.some((u) => u.id === t.naLes)).forEach((t) => stops.push({ t }));

  const x = (i) => 46 + BOCHT[i % BOCHT.length];
  const y = (i) => i * RIJ + RIJ / 2;
  const line = (n) => Array.from({ length: n }, (_, i) => (i
    ? `C${x(i - 1)},${y(i - 1) + RIJ / 2} ${x(i)},${y(i) - RIJ / 2} ${x(i)},${y(i)}`
    : `M${x(0)},${y(0)}`)).join(' ');
  // Gekleurd tot en met waar je bent; is de periode klaar, dan helemaal.
  const at = stops.findIndex((s) => s.u === nu);
  const done = at >= 0 ? at + 1 : stops.every((s) => s.t || unitStatus(s.u).key === 'afgerond') ? stops.length : 0;

  return h('div.road',
    h('div', { 'aria-hidden': 'true', html: `<svg width="120" height="${stops.length * RIJ}" fill="none"><path class="road-base" d="${line(stops.length)}"/>${done > 1 ? `<path class="road-done" d="${line(done)}"/>` : ''}</svg>` }),
    h('ol', stops.map((s, i) => h('li', { style: { '--x': `${x(i)}px` } }, s.u ? unitStop(s.u, s.u === nu) : textStop(s.t)))));
}

function unitStop(u, now) {
  const st = unitStatus(u);
  const done = st.key === 'afgerond';
  const sub = [SOORT[u.type], u.grammatica].filter(Boolean).join(' · ');
  const cls = '.stop' + (TOETS.includes(u.type) ? '.stop--toets' : '') + (done ? '.is-done' : '') + (now ? '.is-now' : '') + (st.key === 'bezig' ? '.is-busy' : '');
  const inner = [
    h('span.stone', done ? icon('check') : h('span', u.code)),
    h('span.stop-text', h('b', u.titel), now ? h('span.btn.btn--small', st.key === 'nieuw' ? 'Begin hier' : 'Ga verder', icon('arrow')) : h('small', { html: bidi(sub) }),
      h('span.sr-only', ` ${u.code}, ${st.label}`)),
  ];
  return u.bestand ? h('a' + cls, { href: `#/les/${u.id}`, 'aria-current': now ? 'step' : null }, inner) : h('div' + cls + '.is-planned', inner);
}

function textStop(t) {
  const read = store.state.teksten?.[t.id];
  return h('a.stop.stop--tekst' + (read ? '.is-done' : ''), { href: `#/lezen/${t.id}` },
    h('span.stone', icon('read')),
    h('span.stop-text', h('b', t.titel), h('small', read ? 'Leestekst · gelezen' : 'Leestekst')));
}
