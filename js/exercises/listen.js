// Luisteren. Item: { type: 'luisteren', vraag, tekst (Arabisch, wordt uitgesproken), opties, juist, uitleg }
// Eerst de opname uit content/audio/, anders de stem van de browser. Is er geen van beide, dan kan de tekst
// getoond worden; dat telt dan als leesoefening.

import { h, icon, rich } from '../core/util.js';
import { speech } from '../core/speech.js';
import { ar } from '../ui/components.js';
import { choiceList } from './choice.js';

export function render(item, ctx) {
  const list = choiceList(item, () => ctx.onReady?.());
  const shown = h('div.ex-prompt.hidden', ar(item.tekst, 'lg'));
  const big = h('button.btn', { type: 'button', onclick: () => play() }, icon('sound'), 'Beluister');
  const slow = h('button.btn.btn--ghost.btn--small', { type: 'button', onclick: () => play(0.55) }, 'Langzaam');
  const fallback = h('button.btn.btn--ghost.btn--small', {
    type: 'button',
    onclick: () => { shown.classList.remove('hidden'); fallback.remove(); },
  }, icon('eye'), 'Toon tekst');
  const note = h('p.soft.small.hidden', { style: { textAlign: 'center' } },
    'Er is geen opname van deze tekst en geen Arabische stem in deze browser. Lees de tekst in plaats daarvan (zie Instellingen).');

  function play(rate) {
    speech.speak(item.tekst, { dialect: ctx.dialect, rate });
  }

  // De lijst met opnames laadt bij het opstarten; is die er nog niet, dan worden de knoppen aangezet zodra hij er is.
  let played = false;
  const sync = () => {
    const ok = speech.canSpeak(item.tekst, ctx.dialect);
    big.disabled = !ok;
    slow.disabled = !ok;
    note.classList.toggle('hidden', ok);
    if (ok && !played && el.isConnected) { played = true; setTimeout(() => { if (el.isConnected) play(); }, 250); }
  };

  const el = h('div',
    h('p.ex-q', { html: rich(item.vraag || 'Wat hoor je?') }),
    h('div.btn-row', { style: { justifyContent: 'center', marginBottom: '16px' } }, big, slow, fallback),
    note,
    shown,
    list.el);

  big.disabled = slow.disabled = !speech.canSpeak(item.tekst, ctx.dialect);
  note.classList.toggle('hidden', !big.disabled);
  // Afmelden zodra de vraag van de pagina verdwenen is (anders blijft elke vraag luisteren).
  const off = speech.onVoices(() => (el.isConnected || !played ? sync() : off()));
  requestAnimationFrame(sync); // na het invoegen in de pagina: eenmaal automatisch afspelen

  return {
    el,
    ready: () => list.picked !== null,
    check() {
      const ok = list.picked === item.juist;
      list.reveal(ctx.mode !== 'toets');
      shown.classList.remove('hidden');
      return { ok, gegeven: item.opties[list.picked] ?? '', juist: item.opties[item.juist], gehoord: item.tekst };
    },
  };
}
