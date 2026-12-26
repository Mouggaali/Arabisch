// Vandaag: één knop. De app bepaalt de volgorde (kaarten, les, zwakke plekken); cijfers en planning staan bij Voortgang.

import { h, icon, today } from '../core/util.js';
import { content } from '../core/content.js';
import { course } from '../core/store.js';
import { meter } from '../ui/components.js';
import { todayPlan, nextStep, todayGoal, streak, applyFreezes, isRestDay } from './progress-model.js';

export async function renderToday(main) {
  const c = await content.curriculum();
  applyFreezes();
  const plan = todayPlan(c);
  const next = nextStep(plan);
  const klaar = plan.length > 0 && plan.every((s) => s.klaar);
  const goal = todayGoal();
  const reeks = streak();
  const [groet, uitspraak] = greeting();

  main.replaceChildren(
    h('section.hero-today',
      h('div.hero-groet', h('span.hero-ar', { lang: 'ar', dir: 'rtl' }, groet), h('span.hero-tr', uitspraak)),
      next
        ? h('div.hero-next',
            h('h1', klaar ? 'Klaar voor vandaag' : next.titel),
            h('p', klaar ? `Zin in meer? Ga door met ${next.titel}.` : next.kort),
            h('a.btn.btn--hero', { href: next.href }, klaar ? 'Nog even door' : 'Ga verder', icon('arrow')))
        : h('div.hero-next', h('h1', 'Alles afgerond'), h('p', 'Je hebt alle eenheden van deze cursus gehaald.'),
            h('a.btn.btn--hero', { href: '#/oefenen' }, 'Blijf oefenen', icon('arrow')))),

    plan.length > 1
      ? h('ol.day-plan', plan.map((s) => h('li',
          h('a', { href: s.href, class: s.klaar ? 'is-done' : s === next ? 'is-next' : '', 'aria-label': `${s.titel}, ${s.klaar ? 'gedaan' : s.kort}` },
            h('span.day-mark', s.klaar ? icon('check') : ''),
            h('span', h('b', s.titel), h('small', s.klaar ? 'gedaan' : s.kort))))))
      : '',

    h('div.day-foot',
      h('div',
        h('span.small', goal.gehaald ? `Dagdoel gehaald (${goal.gedaan})` : `Dagdoel: ${goal.gedaan} van ${goal.doel}`),
        meter(goal.ratio, goal.gehaald ? 'var(--good)' : null, true)),
      h('a.streak', { href: '#/voortgang', title: 'Bekijk je voortgang' }, icon('flame'),
        reeks === 1 ? '1 dag op rij' : `${reeks} dagen op rij`, isRestDay(today()) ? h('span.soft', ' · rustdag') : '')));
}

function greeting() {
  const hr = new Date().getHours();
  return course.groet[hr < 12 ? 'ochtend' : hr < 18 ? 'middag' : 'avond'];
}
