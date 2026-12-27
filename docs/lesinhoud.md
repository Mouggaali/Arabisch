# Lesinhoud maken

## Lesinhoud toevoegen (fase 4)
1. Maak `content/jaar-<j>/periode-<p>/<code>.json`, bijvoorbeeld `l02.json`, `h01.json`, `d01.json` of `pt1.json`.
   - Gebruik `l01.json` als sjabloon.
   - Het id is `j<j>-p<p>-<code>`, bijvoorbeeld `j1-p1-l02`.
2. Voeg nieuwe grammatica-tags toe aan `content/tags.json`.
3. Draai `node tools/build-curriculum.mjs`. De eenheid krijgt dan `bestand` en is te openen in de app.
4. Controleer in de browser:
   - alle vier de onderdelen
   - elke oefenset, zowel goed als fout beantwoord
   - de toets
   - de controlelijst

### Schema van een lesbestand
```jsonc
{
  "id": "j1-p1-l01", "code": "L01", "type": "les",       // les | herhaling | darija | periodetoets | evaluatie
  "titel": "...", "thema": "...", "translitStandaard": true, "dialect": "fusha",   // "darija" bij D-lessen
  "leerdoelen": ["... (zonder 'Ik kan')"],
  "woorden": [{ "id": "j1-p1-l01-w01", "ar": "...", "wortel": ["ك","ت","ب"], "tr": "...", "nl": ["..."], "soort": "...", "notitie": "...", "review": {...} }],
  "grammatica": [{ "titel": "...", "blokken": [
      { "type": "tekst", "md": ["alinea", "..."] },
      { "type": "tabel", "kop": [...], "rijen": [["ar|translit", "nl", ...]], "arKolommen": [0, 2] },
      { "type": "voorbeelden", "items": [{ "ar", "tr", "nl" }] },
      { "type": "waarom", "md": "..." },   // het WAAROM achter de regel, verplicht bij elk grammaticapunt
      { "type": "letop", "md": "..." } ] }],
  "oefeningen": [{ "titel": "...", "items": [ <oefen-item> ] }],
  "toets": { "drempel": 0.7, "items": [ <oefen-item> ] }
}
```
In tekstvelden is de mini-opmaak toegestaan:
- `**vet**`
- `*cursief*`
- `{ar|عربي}` voor Arabisch in een Nederlandse zin
- `{tr|...}` voor transliteratie

### Oefentypes (elk item heeft `type`, `tag`, `uitleg`; optioneel `woord` = woord-id dat bij een fout terugkomt in de flashcards)
| type | velden |
|---|---|
| `meerkeuze` | `vraag`, `ar?`, `tr?`, `opties[]`, `juist` (index) |
| `luisteren` | `vraag`, `tekst` (wordt uitgesproken), `opties[]`, `juist` |
| `invullen` | `zin` met `___`, `nl?`, `tr?`, `antwoord[]`, `woordbank?[]` |
| `vertalen` | `richting` `nl-ar`/`ar-nl`, `bron`, `tr?`, `antwoorden[]` (alle goede varianten!) |
| `vervoegen` | `instructie`, `rijen[{label, ar?, antwoord, tr?}]` **of** `werkwoord` + `tijd` + `personen?` |
| `koppelen` | `paren[{ar, nl, woord?}]` (4–6 paren) |
| `ordenen` | `woorden[]` in de juiste volgorde, `nl`, `ook?[[...]]` voor alternatieve volgordes |
| `schrijven` | zelfbeoordeling: `modus` `schrijven`/`spreken`, `opdracht`, `woorden?[]`, `minimum?` (woorden), `model[{ar,tr,nl}]`, `checklist[]` (≥ 3). Goed bij ≥ 70% afgevinkt. Alleen in oefensets (set "Zelf schrijven" / "Zelf spreken"), nooit in de toets; telt niet mee voor de 5 oefenvormen. Helper `sb()` in `tools/lesson_lib.py` |

**Opties bij het nakijken:**
- `eind: true` geldt voor vormen die alleen in de eindklinker verschillen (حالُكَ / حالُكِ). Dan moet ook die klinker kloppen.
- `streng: true` dwingt een volledige vergelijking af, inclusief harakat.

**Standaard bij het nakijken:**
- Arabisch wordt vergeleken zonder harakat.
- Hamza-, ة- en ى-fouten zijn fout, met een gerichte hint.

**Eisen per les:**
- Elke les gebruikt minimaal 5 van de 8 automatisch nagekeken oefenvormen (vertalen telt in beide richtingen). `schrijven` telt niet mee.
- Een toets heeft 12–15 items.

## Leesteksten (`content/teksten/`)
- **Wat:** twee teksten per periode (24 in totaal), met alleen woorden uit de lessen tot en met `naLes`. Ze zijn niet op slot; `naLes` is een aanbeveling.
- **Schema van een tekst:**
  ```jsonc
  { "id": "j1-p2-t1", "titel": "...", "soort": "verhaal|dialoog|bericht|brief|artikel", "jaar": 1, "periode": 2,
    "naLes": "j1-p2-l20", "intro": "...", "review": {...},
    "zinnen": [{ "ar": "...", "tr": "...", "nl": "...", "tokens": [{ "t": "وَذَهَبَ", "w": "<woord-id>", "g": "en hij ging" }] }],
    "vragen": [ <oefen-items, 4–6, tag "lezen"> ] }
  ```
- **Tokens:**
  - `t` is het woord zoals het in de zin staat. Samen vormen de tokens precies de zin (met één spatie ertussen).
  - `w` verwijst naar een woordkaart. Tik je op het woord, dan toont de app de kaart uit de zoekindex.
  - `g` is een glosse voor een vervoegde vorm, een naam of een functiewoord.
  - Elk token heeft `w` of `g`.
- **`index.json`:** `{ "teksten": [{ "id", "code" (T1–T24), "titel", "soort", "jaar", "periode", "naLes", "bestand" }] }`.
- **Generator:** de teksten zijn met een script gegenereerd (sessie 2026-11-19). Het script koppelt de tokens automatisch aan woordkaarten (eerst exact, daarna zonder harakat en met voorvoegsels en suffixen eraf).
  - Pas bij correcties de JSON direct aan. Draai daarna `node tools/validate.mjs` en `runLezen()`.
- **Moedertaalcontrole:** elke tekst heeft `review` en staat op de controlelijst.
- **Wat `validate.mjs` controleert:**
  - de index tegen de bestanden
  - dat de tokens de zin vormen
  - dat elk `w` bestaat en niet uit een latere les komt dan `naLes`
  - dat elk token `w` of `g` heeft
  - de vragen
- **Voortgang:** `store.state.teksten[id] = { gelezen, best }`.

## Opnames (`content/audio/`)
- **Waarom:** veel apparaten hebben geen Arabische stem. Daarom heeft de app eigen mp3-opnames van neurale Azure-stemmen: Fusha ar-SA (Hamed/Zariyah), Darija ar-MA (Jamal/Mouna). Darija blijft op de controlelijst.
- **Wat:** luistervragen, woordkaarten, grammaticavoorbeelden, Arabische vraagteksten (meerkeuze, vertalen ar→nl), modellen van schrijfopdrachten en de zinnen van de leesteksten. Ongeveer 5.500 teksten, ± 129.000 tekens (de gratis Azure-laag F0 is genoeg).
- **Maken:** sleutel en regio als omgevingsvariabele (`$env:AZURE_SPEECH_KEY`, `$env:AZURE_SPEECH_REGION`; nooit in de repository), dan `node tools/build-audio.mjs` (`--dry` telt alleen, `--soort=luisteren`, `--limit=20`, `--opruimen`). Bestaande opnames worden overgeslagen; draai het opnieuw na het wijzigen van lesinhoud.
- **Sleutel:** `audioKey(tekst, dialect)` in `js/core/audio-key.js` (hash van de tekst met harakat). Een andere tekst krijgt dus vanzelf een nieuwe opname.
- **Index:** `content/audio/index.json` (GEGENEREERD, ook door `build-dist.mjs`) bevat alleen sleutels waarvan het bestand bestaat. De app speelt alleen af wat daarin staat; de rest gaat via de stem van de browser, of de knop staat uit.
- **Afspelen:** `speech.speak` kiest de opname; de snelheid volgt de instelling (`playbackRate`, opnames zijn op 0,8 gemaakt). `sw.js` bewaart opnames cache-first en beantwoordt Range-verzoeken (Safari) uit de cache. Instellingen → "Ook alle opnames" zet ze allemaal offline.

## Vervoegingen
- De vervoegingsgenerator (`core/conjugate.js`) dekt alleen **regelmatige werkwoorden van vorm I–VIII en X** (veld `vorm`; vorm I heeft ook `madi`/`mudari`-stamklinkers) waarvan de 3e wortelletter geen ت of ن is. Vorm VIII met assimilatie (اِتَّصَلَ، اِضْطَرَبَ) en vorm IX horen een expliciete tabel te krijgen.
  - Zwakke werkwoorden, hamza-werkwoorden (behalve de hamza van vorm IV), verdubbelde werkwoorden en werkwoorden met assimilatie krijgen in `werkwoorden.json` een veld `vormen: { madi: {ana:{ar,tr},...}, mudari: {...} }`, plus `zwak` (hol, defectief, …) en `notitie`.
  - De generator gebruikt dat veld automatisch.
  - Een persoon mag `alt: [...]` hebben: spellingvarianten die ook goed zijn (قَرَؤوا ~ قَرَأُوا).
  - `validate.mjs` eist bij `vormen` beide tijden met alle 13 personen.
  - Er zijn 23 zwakke werkwoorden, gegenereerd met een script uit de sessie van 2026-11-15. Pas bij correcties de JSON direct aan en draai daarna `runTrainer()`.
  - Wijzen in `TENSES`: `madi`, `mudari`, `mansub`, `majzum` en `amr` (alleen de 2e personen).
    - Bij regelmatige werkwoorden leidt `conjugate.js` manṣūb, majzūm en amr af van de muḍāriʿ.
    - Zwakke werkwoorden hebben voor elke wijs een eigen tabel in `vormen`.
    - Een onbekende tijd geeft een fout. Een zwak werkwoord zonder tabel geeft lege vormen.

## Darija-lessen
- **Darija-lessen maken:** één script per blok in `tools/darija/` (bijv. `p1_blok2.py`), met de hulpfuncties uit `dlib.py`: `«عربي»` wordt `{ar|…}`, `{a/b}` in een antwoord geeft alle varianten, `x="woord"` koppelt een item aan de woordkaart, `vh(…)`/`vt(…)`/`vtabel(…)` maken vervoegoefeningen en tabellen uit de stammen van een trainer-werkwoord (`vorm()` geeft dezelfde vormen als `conjugate-darija.js`; houd die twee gelijk). Nieuwe werkwoorden: `werkwoorden_p<n>.py`. Daarna `build-curriculum`, `build-search-index` en `validate`; die drie verwerken altijd beide cursussen. Pas bij correcties het script aan, niet de JSON.
- **Blok testen:** `node tools/build-dist.mjs`, dan `node tools/test-blok.mjs <id> <id> …` (goed, fout, weergave en tabelbreedte op 375 px, resten van mini-opmaak, console).
