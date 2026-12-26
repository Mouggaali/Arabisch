# CLAUDE.md: Darb, Arabische leeromgeving

## Twee cursussen (sinds 2026-12-25)
De app heeft twee losse cursussen: **Fusha** (alles hieronder, tenzij anders vermeld) en **Marokkaans Darija**. Register: `js/core/course.js`.

| | Fusha | Darija |
|---|---|---|
| Leerplan | `leerplan.md` (3 jaar, 228 eenheden) | `leerplan-darija.md` (2 jaar, 132 eenheden) |
| Inhoud | `content/` | `content/darija/` (zelfde bestanden en schema) |
| Id's | `j1-p1-l01` | `da-j1-p1-l01` |
| Voortgang (localStorage) | `arabisch.v1` | `arabisch.darija.v1` |
| Vervoeging | `conjugate.js`, 13 personen | `conjugate-darija.js`, 8 personen, stammen per werkwoord |
| Status | compleet | compleet (132 eenheden: L01–L96, H01–H24, PT1–PT8, NE1–NE4; 2.030 woordkaarten, 110 werkwoorden); nog niet nagekeken door een moedertaalspreker, nog geen opnames |

- **Keuzescherm** (`#/cursus`, `views/choose.js`): bij het openen van de app, en via het merk linksboven. `sessionStorage['darb.gekozen']` voorkomt het bij herladen. Een link naar een les van de andere cursus wisselt vanzelf.
- **Open cursus:** `course` uit `store.js` (sleutel `darb.cursus`). Wisselen herlaadt de app, dus `course` verandert nooit tijdens het gebruik. Gebruik `course.id`/`course.dialect`, geen vaste `'fusha'`.
- **Instellingen:** `SHARED` in `store.js` (thema, stem, snelheid, herinnering, rustdagen) geldt voor beide cursussen, de rest per cursus. Export, import en wissen gelden voor de open cursus.
- **Nakijken in Darija:** `setSpelling('darija')` maakt `checkArabic` los (hamza, ة/ه/ا, ى/ي, ذ/د, ث/ت, گ/ك). Andere varianten: `alt: [...]` op de woordkaart en extra antwoorden in het item.
- **Darija-lessen** hebben `dialect: "darija"`, geen vergelijking met Fusha, een gesprek als laatste grammaticapunt en een spreekopdracht. خ = x. `review` alleen bij echte twijfel. Tabelcellen kennen geen mini-opmaak.
- **Darija-lessen maken:** één script per blok in `tools/darija/` (bijv. `p1_blok2.py`), met de hulpfuncties uit `dlib.py`: `«عربي»` wordt `{ar|…}`, `{a/b}` in een antwoord geeft alle varianten, `x="woord"` koppelt een item aan de woordkaart, `vh(…)`/`vt(…)`/`vtabel(…)` maken vervoegoefeningen en tabellen uit de stammen van een trainer-werkwoord (`vorm()` geeft dezelfde vormen als `conjugate-darija.js`; houd die twee gelijk). Nieuwe werkwoorden: `werkwoorden_p<n>.py`. Daarna `build-curriculum`, `build-search-index` en `validate`; die drie verwerken altijd beide cursussen. Pas bij correcties het script aan, niet de JSON.
- **Blok testen:** `node tools/build-dist.mjs`, dan `node tools/test-blok.mjs <id> <id> …` (goed, fout, weergave en tabelbreedte op 375 px, resten van mini-opmaak, console).
- **Werkwoorden:** `content/darija/werkwoorden.json` met `stammen` (uitleg bovenaan `conjugate-darija.js`).

Interactieve leermethode Arabisch voor een Nederlandstalige leerling: schrift beheerst, A0 voor grammatica en woordenschat, doel minimaal B1.
Opgezet als schoolmethode, met een vaste lesopbouw, een systematische grammaticalijn, thematische woordenschat en veel herhaling.
**Alle UI-teksten, uitleg en vertalingen zijn Nederlands.**

## Vastgelegde keuzes (stap 1, 2026-11-01)
| Onderwerp | Keuze |
|---|---|
| Variant (Fusha-cursus) | **Fusha** als hoofdspoor, met een **Marokkaans Darija**-spoor vanaf jaar 1 periode 3 (D-lessen) |
| Techniek | Vanilla HTML, CSS en JS (ES-modules), **geen build-stap en geen backend**. Voortgang in `localStorage` met export en import (JSON). Lokale server via `start.bat` |
| Tijd | 5–7 uur per week. Ongeveer 1,5 eenheid per week, 40 studieweken per jaar. B1 na 3 jaar |
| Transliteratie | **Optioneel.** Instelling `auto` volgt de les (`translitStandaard`): aan in jaar 1 periode 1–2, daarna uit. Bij Darija altijd aan |
| Design | Sinds 2026-12-26: rustig schoolboek, met een eigen sfeer per cursus (zie "Design"). Glas alleen voor de navigatie. Daarvoor: `scroll-glass`-skill |

Het leerplan staat in **`leerplan.md`** (goedgekeurd). Wijzig de opbouw alleen daar en draai daarna de generator (zie hieronder). Leg elke wijziging vast in het wijzigingslog onderaan `leerplan.md`.

## Starten
- **Online:** https://mouggaali.github.io/Arabisch/ (GitHub Pages, repository `Mouggaali/Arabisch`). Installeerbaar als app en offline bruikbaar.
- **Lokaal:** dubbelklik `start.bat`. Dat start `py -m http.server 8080` en opent http://localhost:8080.
- Een server is nodig: browsers blokkeren `fetch()` van lesbestanden via `file://`.
- In Claude Code: `.claude/launch.json` → configuratie `darb`.
- Na het wijzigen van een bestand cacht de browser soms de oude versie. Doe dan `await fetch(pad, {cache:'reload'})` voor elk gewijzigd bestand, of een harde refresh.
- Voortgang staat per adres in de browser: localhost en de online versie delen niets. Gebruik export/import in Instellingen.

## Online, offline en publiceren
- `sw.js` (service worker):
  - De app-schil gaat in productie cache-first.
  - `content/` gaat stale-while-revalidate (cache `darb-content`).
  - Google Fonts gaan in een runtimecache.
  - Lokaal (`VERSION = 'dev'`) gaat alles network-first, zodat wijzigingen direct zichtbaar zijn.
- `js/app.js` registreert de service worker alleen over https of op localhost. Bij een nieuwe versie verschijnt een toast met "Herladen".
- Instellingen → "Alle lessen offline beschikbaar maken" zet alle lesbestanden in `darb-content`.
- `node tools/build-dist.mjs` bouwt `dist/`:
  - Alleen de app, zonder `tools/`, `leerplan.md` en `CLAUDE.md`.
  - Stempelt `VERSION` (een hash) en `SHELL` in `sw.js`.
  - `dist/` staat in `.gitignore`.
- **Publiceren:** `publiceer.bat` controleert de inhoud, commit en pusht naar `main`. Daarna bouwt `.github/workflows/pages.yml` de site en publiceert hem. Eenmalig nodig: Settings → Pages → Source "GitHub Actions".
- Iconen staan in `icons/` (zellige-ster, gegenereerd met Pillow). Het manifest is `manifest.webmanifest`.
- **Herinnering:** Instellingen → Herinnering. Er is geen server, dus er is geen push.
  - `app.js` (`syncReminder`) schrijft de laatste oefendag, de reeks en de instelling naar cache `darb-status`, en registreert `periodicSync` `darb-herinnering`.
  - `sw.js` toont bij `periodicsync` een melding als er vandaag nog niet geoefend is. Een `notificationclick` opent `#/kaarten`.
  - Werkt alleen in Chrome op Android met de app geïnstalleerd. Elders is er alleen een testmelding.

## Mappenstructuur
```
index.html              schil: .world (licht), main#view; laadt vendor + js/app.js; manifest + iconen
start.bat               lokale server + browser
publiceer.bat           inhoud controleren, commit en push → GitHub Pages
sw.js                   service worker (offline, installeerbaar); manifest.webmanifest; icons/
.github/workflows/pages.yml   bouwt dist/ en publiceert op GitHub Pages bij een push naar main
leerplan.md             bron van waarheid voor de opbouw (jaren, periodes, eenheden)
vendor/                 scrollcraft.css/js (MIT, NIET bewerken) + glass.css/js + LICENSE-scrollcraft.txt; de twee .js-bestanden worden niet meer geladen en gaan niet mee naar dist/
css/app.css             eigen thema (tokens), componenten, Arabische typografie
js/
  app.js                opstart, hash-router, rail/tabbalk, badge
  core/                 GEEN DOM-weergave (behalve util.h/toast)
    util.js             h() elementbouwer, ar()/tr(), rich() (mini-opmaak), bidi(), icon(), datums
    store.js            ENIGE module die localStorage aanraakt (sleutel arabisch.v1, versie + migrate)
    content.js          laadt content/*.json (curriculum, lessen, werkwoorden), cache
    arabic.js           normaliseren/vergelijken (harakat, hamza-hints, eindklinker), Nederlands vergelijken,
                        rootKey/looksLikeRoot, pattern(ar, wortel) → patroon (wazn) met ف ع ل
    path.js             lespad: buildPath(les) → stappen, wordQuestions, grammarQuestions (zie "Lespad")
    srs.js              SM-2 spaced repetition met een planning per richting (herkennen/actief): grade(kaart, q, richting), dueToday({dir}), dueCount, lapseWord
    speech.js           uitspraak: eerst een opname uit content/audio/, anders de Web Speech API (Arabische stem kiezen); speakAll, canSpeak
    audio-key.js        sleutel en pad van een opname (tekst + dialect → content/audio/<xx>/<sleutel>.mp3), gedeeld met tools/build-audio.mjs
    conjugate.js        generator māḍī/muḍāriʿ/manṣūb/majzūm/gebiedende wijs (amr) voor regelmatige werkwoorden van vorm I–VIII en X; expliciete tabellen (vormen) voor zwakke werkwoorden
  ui/                   components.js (playButton, answerField, textArea, meter, reviewFlag, rootChip), keyboard.js,
                        parts.js (namen en kleuren van de lesonderdelen), translit.js, theme.js (data-theme en data-cursus op <html>)
  exercises/            één module per oefentype + runner.js (feedback, toetsmodus, score)
  views/                today (één knop "Ga verder"), lessons (Route: de weg per periode, met leesteksten), practice (#/oefenen),
                        lesson (lespad #/les/<id>[/pad/<stap>]; naslag #/les/<id>/<onderdeel>/<woord-id|grammatica-nr>), flashcards, trainer (#/trainer/<werkwoord>),
                        progress (planning), settings (+ controlelijst), search (#/zoeken/<term>; renderRoot: #/wortel/<letters>),
                        review (#/herhalen[/<tag,…>]: zwakke plekken oefenen), reading (#/lezen[/<id>]: leesteksten),
                        progress-model.js (afgeleide cijfers, geen DOM; weakTags, weakItemPool, tagSource)
content/
  curriculum.json       GEGENEREERD uit leerplan.md, niet met de hand bewerken
  tags.json             labels van grammatica-tags (voor dashboard en toetsuitslag)
  werkwoorden.json      werkwoorden voor de trainer
  zoekindex.json        GEGENEREERD door tools/build-search-index.mjs (woorden met wortel en patroon, grammatica, lessen, werkwoorden), niet met de hand bewerken
  zinnen.json           GEGENEREERD door tools/build-search-index.mjs: echte zinnen per woord voor zinskaarten, niet met de hand bewerken
  teksten/index.json    lijst van de 24 leesteksten (2 per periode); teksten/jaar-<j>/<id>.json, bijv. jaar-1/j1-p2-t1.json
  jaar-<j>/periode-<p>/<code>.json   uitgewerkte eenheden, bijv. jaar-1/periode-1/l01.json
tools/build-curriculum.mjs   leerplan.md + content/tags.json → content/curriculum.json
tools/selftest.js            browsertest: run() (alles goed), runFout() (alles fout: feedback, uitleg, tag, flashcard), runTrainer(),
                             runLezen() (leesteksten), runHerhalen() (zwakke plekken), runWortels() (woordfamilies),
                             runKaarten() (flashcards per richting, zinskaarten, reeks, statistieken), ids()
tools/build-dist.mjs         bouwt dist/ voor publicatie en stempelt de cacheversie in sw.js (bouwt eerst de zoekindex en de zinnen opnieuw)
tools/build-audio.mjs        maakt opnames met Azure Speech (zie "Opnames") en schrijft content/audio/index.json
tools/build-search-index.mjs content/*.json → content/zoekindex.json en content/zinnen.json; draai na het wijzigen van lesinhoud
tools/validate.mjs           structuurcontrole van alle lesbestanden (node tools/validate.mjs)
tools/serve.mjs              statische server voor dist/ (+ tools/selftest.js) voor de Playwright-tests
tests/darb.spec.mjs          Playwright-browsertests; playwright.config.mjs, package.json (alleen voor de tests)
tools/dedupe-words.py        verwijdert woordkaarten die validate.mjs als dubbel meldt uit de nieuwere les, plus verwijzingen ernaar (py tools/dedupe-words.py)
tools/lesson_lib.py          Python-helpers om lesbestanden compact te genereren (mk, iv, vv, words, save …)
tools/add_words.py           voegt woordkaarten toe aan een bestaand lesbestand (na dedupe)
```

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

### Leesteksten (`content/teksten/`)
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

### Vandaag en menu
- **Menu:** Vandaag, Route (`#/lessen`), Oefenen (`#/oefenen`: kaarten, werkwoorden, leesteksten, zwakke plekken, woordenboek) en Voortgang. Zoeken en instellingen staan bovenaan.
- **Vandaag** heeft één knop. `todayPlan()` in `progress-model.js` bepaalt de volgorde: kaarten, les, zwakke plekken. `nextStep()` kiest de eerste die niet klaar is; `LES_PER_DAG` stappen van het lespad is genoeg voor een dag. Planning en cijfers staan bij Voortgang.

### Lespad (`#/les/<id>`, `core/path.js`)
- **Stappen:** `buildPath(les)` maakt van het lesbestand één pad: een groepje van ± 5 woorden (`w0…`), een grammaticapunt (`g0…`), de oefensets (`s0…`) en de toets (`t`). Het lesbestand verandert niet.
- **Vragen:** na elk groepje woorden twee vragen. Na een grammaticapunt hooguit twee, gekozen uit de oefensets op woordoverlap of gemaakt van een voorbeeld; bij sommige punten past er maar één of geen. Een vraag die hier gesteld is, komt niet terug in de set.
- **Voortgang:** `store.lesson(id).pad` (sleutels van gedane stappen, `store.markStep`) en de dagtellers `stappen` en `zwak`. De sleutels moeten stabiel blijven: verander de groepsgrootte niet zomaar.
- **Naslag:** `#/les/<id>/woorden|grammatica|oefeningen|toets` toont de hele les per onderdeel; een afgeronde les opent daar.
- **Telefoon:** `body.is-focus` verbergt de balken. `.dock` houdt feedback en knop onderaan; `--kbd-h` schuift hem boven het Arabische toetsenbord.

### Flashcards (`#/kaarten`)
- **Twee planningen per kaart (SM-2):**
  - **Herkennen** (Arabisch → Nederlands, ook **Luisteren**): de velden `ef, interval, reps, lapses, due, last, isNew` op de kaart.
  - **Actief** (Nederlands → Arabisch, ook zinskaarten): `kaart.actief = { ef, interval, reps, lapses, due, last }`. Ontstaat pas als het woord voor het eerst herkend is (beoordeling ≥ 3).
  - `lapseWord` (fout in een oefening) zet beide richtingen op vandaag.
- **Typen** (instelling `kaartTypen`, standaard aan): bij Nl → Ar typt de leerling het Arabisch; `checkArabic` kijkt na en zet de focus op Goed of Opnieuw. De leerling kiest daarna zelf de knop.
- **Zinskaarten:** om de beurt, als het woord een zin heeft in `content/zinnen.json` uit een les die de leerling begonnen is. De leerling vult het woord in zoals het in de zin staat.
  - **Generator** (`buildSentences` in `tools/build-search-index.mjs`): zinnen uit de `voorbeelden` van de grammatica (zonder `review`) en uit de leesteksten; geen Darija.
  - **Koppeling:** de letters moeten gelijk zijn (hamzavormen verschillen), de klinkers en shadda in de stam moeten kloppen, de naamvalsuitgang mag verschillen en ة mag erachter. Toegestane voorvoegsels: وَ/فَ, بِ/كَ, لِ, het lidwoord. Een woord met lidwoord vraagt een lidwoord in de zin.
  - Hooguit 4 zinnen per woord, de vroegste les eerst. Formaat: `{ zinnen: [[ar, tr, nl, lesId]], woorden: { id: [[zin, begin, lengte]] } }`.
- **Luisteren:** alleen met een Arabische stem; anders is de knop uit.

### Opnames (`content/audio/`)
- **Waarom:** veel apparaten hebben geen Arabische stem. Daarom heeft de app eigen mp3-opnames van neurale Azure-stemmen: Fusha ar-SA (Hamed/Zariyah), Darija ar-MA (Jamal/Mouna). Darija blijft op de controlelijst.
- **Wat:** luistervragen, woordkaarten, grammaticavoorbeelden, Arabische vraagteksten (meerkeuze, vertalen ar→nl), modellen van schrijfopdrachten en de zinnen van de leesteksten. Ongeveer 5.500 teksten, ± 129.000 tekens (de gratis Azure-laag F0 is genoeg).
- **Maken:** sleutel en regio als omgevingsvariabele (`$env:AZURE_SPEECH_KEY`, `$env:AZURE_SPEECH_REGION`; nooit in de repository), dan `node tools/build-audio.mjs` (`--dry` telt alleen, `--soort=luisteren`, `--limit=20`, `--opruimen`). Bestaande opnames worden overgeslagen; draai het opnieuw na het wijzigen van lesinhoud.
- **Sleutel:** `audioKey(tekst, dialect)` in `js/core/audio-key.js` (hash van de tekst met harakat). Een andere tekst krijgt dus vanzelf een nieuwe opname.
- **Index:** `content/audio/index.json` (GEGENEREERD, ook door `build-dist.mjs`) bevat alleen sleutels waarvan het bestand bestaat. De app speelt alleen af wat daarin staat; de rest gaat via de stem van de browser, of de knop staat uit.
- **Afspelen:** `speech.speak` kiest de opname; de snelheid volgt de instelling (`playbackRate`, opnames zijn op 0,8 gemaakt). `sw.js` bewaart opnames cache-first en beantwoordt Range-verzoeken (Safari) uit de cache. Instellingen → "Ook alle opnames" zet ze allemaal offline.

### Statistieken en reeks (`progress-model.js`, Voortgang → "Geheugen en tempo")
- **Per dag** in `store.state.dagen[datum]`: `kaarten, oefen, nieuw`, plus:
  - `herhaald`/`onthouden`: herhalingen van kaarten die je al kende (≥ 3 = onthouden), via `store.countReview`
  - `beheerst`: momentopname van het aantal beheerste kaarten
  - `sec`: studietijd. `trackStudyTime()` in `app.js` telt seconden met zichtbaar tabblad en input in de laatste 60 s, en schrijft elke 30 s weg.
- **Functies:** `retention(dagen)`, `forecast(dagen)`, `vocabGrowth(weken)`, `studyTime(weken)`.
- **Reeks:** `streak()` slaat rustdagen (instelling `rustdagen`, weekdagnummers, hooguit 3) en bevroren dagen over.
  - **Bevriezingen** (`store.state.reeks = { bevriezingen, gebruikt, verdiend }`): elke 7e actieve dag van de reeks levert er een op (hooguit 2).
  - `applyFreezes()` draait bij het opstarten, bij terugkeer naar het tabblad en op Vandaag. Gemiste dagen direct vóór vandaag (geen rustdag) worden bevroren als er genoeg bevriezingen zijn; anders breekt de reeks en blijven ze bewaard.
  - `sw.js` stuurt op een rustdag geen herinnering.
- **Grafiekkleuren:** `--chart-1`/`--chart-2` in `css/app.css`, per thema gevalideerd met de dataviz-validator. Elke grafiek heeft een verborgen tabel (`srTable`) voor schermlezers.

### Zwakke plekken oefenen (`#/herhalen`)
- **Zwakke punten:** `weakTags()` in `progress-model.js` geeft de tags met minstens 3 antwoorden en minder dan 85% goed.
  - Het percentage telt de laatste 10 antwoorden (`tags[tag].laatste`, vanaf 5 antwoorden).
  - Zijn er minder dan 5 recente antwoorden, dan telt het totaal.
- **Vragen:** `weakItemPool()` haalt de vragen uit:
  - de oefensets van begonnen lessen
  - de toets van afgeronde lessen

  Daarbij:
  - Geen schrijfopdrachten.
  - Hooguit 3 per les.
  - Elk item krijgt `_lesId` en `_dialect`; de runner gebruikt die per item.
- **Ronde:** 10 vragen met feedback, daarna een mini-toets van 5 (`splitRound` in `review.js`). De uitslag toont per tag het percentage vóór en na.

### Wortels en woordfamilies (`#/wortel/<letters>`)
- **Veld `wortel`** op een woordkaart: een array van 3–4 letters, met hamza als `ء`, bijv. `["ك","ت","ب"]`. Werkwoorden in `werkwoorden.json` hebben hetzelfde veld.
- **Welke woorden een wortel hebben:** losse Fusha-woorden van Arabische oorsprong. Dat zijn er 1.614: naamwoorden, werkwoorden, maṣdars, deelwoorden, meervouden, de vergrotende trap en bijwoorden.
- **Welke niet:**
  - uitdrukkingen en woordgroepen
  - eigennamen
  - voornaamwoorden, partikels en voorzetsels
  - leenwoorden
  - Darija-woorden
- **Herkomst:** de wortels zijn met een script voorgesteld en per periode met de hand nagekeken (sessie 2026-11-21).
- **Twijfel:** een twijfelachtige wortel krijgt `review` met de notitie "Wortel onzeker: …" en staat op de controlelijst.
- **Nieuwe woorden:** geef zelf een `wortel` mee als het een gewoon Arabisch woord is.
- **`validate.mjs`:**
  - Een wortel heeft 3–4 Arabische letters.
  - Elke sterke wortelletter staat in volgorde in het woord. Zwakke letters (و ي), hamza en de herhaalde letter van een verdubbelde wortel mogen ontbreken.
  - Wijkt een woord af (bijv. ماء: م و ه), dan moet het `review` hebben.
- **Zoekindex:** `build-search-index.mjs` zet `wortel` en `patroon` in de zoekindex.
  - `pattern()` in `arabic.js` koppelt de wortelletters van rechts naar links aan ف ع ل (ل bij vier letters). Lidwoord en naamvalsuitgang vallen weg.
  - Zonder patroon blijven: holle en defectieve vormen waarin een wortelletter ontbreekt, en vormen met een voorzetsel, een twijfelachtige koppeling of een samengetrokken verdubbeling na een voorvoegsel.
  - Alleen patronen die minstens 3 keer voorkomen, komen in de index. Zeldzame patronen zijn meestal randgevallen.
- **Wortelpagina (`renderRoot` in `search.js`):**
  - de basisbetekenis
  - de trainer-werkwoorden
  - de woorden per soort, met hun patroon
  - woorden uit lessen die je nog niet begonnen bent, gedimd
- **Ingangen:**
  - zoeken op `ك ت ب` / `ك-ت-ب` (`looksLikeRoot`)
  - een wortellabel (`rootChip`) bij woorden in de les en in de zoekresultaten
  - het woordpaneel van de leesteksten
  - de trainer

## Arabische conventies (kwaliteitseisen)
- **Volledige vocalisatie** in jaar 1 en 2. Controleer elk woord op spelling, harakat, shadda en hamza.
- **Transliteratie** volgens DIN 31635 met j voor ج: ʾ ṯ j ḥ ḫ ḏ š ṣ ḍ ṭ ẓ ʿ ġ q, lange klinkers ā ī ū, lidwoord geassimileerd (aš-šams).
  - Woordenlijsten gebruiken de pausavorm (bi-ḫayr).
  - Voorbeeldzinnen gebruiken de volledige uitspraak (bi-ḫayrin).
  - Darija gebruikt hetzelfde systeem, met ə.
- **Onzeker = markeren, nooit gokken.** Zet `"review": { "status": "onzeker", "note": "wat er gecontroleerd moet worden" }` op het woord, voorbeeld of item.
  - Het item verschijnt dan in de app op de pagina **Controlelijst** (`#/controle`).
  - **Alle Darija-inhoud** krijgt standaard een review-markering.
- Verzin geen regels of vertalingen. Twijfel je over een regionale variant, noem de standaard (MSA) en markeer de rest.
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

## Architectuurafspraken
- **Inhoud ≠ code.** Geen Arabische lesinhoud in JS. Nieuwe inhoud vraagt geen codewijziging.
- **Voortgang ≠ inhoud.** `store.js` (versie 3) bewaart alleen id's, scores, SRS-kaarten (met een kopie van ar/tr/nl, zodat flashcards zonder de lesbestanden werken; met `actief` voor de tweede richting), tags (met `laatste`: de laatste 10 antwoorden), dagtellingen, gelezen teksten en de reeks (`reeks`).
  - Migratie 2 → 3: gekende kaarten krijgen een actieve planning, gespreid over de komende 14 dagen.
  - Verandert het formaat, verhoog dan `VERSION` en schrijf een stap in `migrate()`.
- **Views** schrijven alleen naar `main`. Afgeleide cijfers horen in `progress-model.js`.
- **Oefentype toevoegen:**
  1. Maak een module in `js/exercises/` met `render(item, ctx) → { el, ready(), check() → {ok, gegeven, juist, hint?, deels?}, focus?, autoSubmit? }`.
  2. Registreer de module in `TYPES` in `runner.js`.
  3. Documenteer de module in de tabel hierboven.
- `h()` slaat `null`/`false` over, maar `Element.replaceChildren()` doet dat niet. Geef daar `''` mee in plaats van `null`.
- Voor Nederlandse tekst met losse Arabische stukken: gebruik `rich()` met `{ar|...}`, of `bidi()` voor platte tekst. Anders loopt de leesrichting door elkaar.
- Arabisch altijd met `lang="ar" dir="rtl"`. Het lettertype is Noto Naskh Arabic, met Amiri en Traditional Arabic als fallback. Gebruik een ruime regelafstand (≥ 1.9), zodat harakat niet botsen.

## Design
- **Arabisch is de hoofdzaak:** groot, op een effen vlak; transliteratie en vertaling zijn kleiner. Panelen (`.panel`) zijn papier, geen glas.
- **Glas** alleen op de navigatie: `.brand`, `.tools` en `.rail`. Nooit glas in glas.
- **Sfeer per cursus** (tokens bovenaan `css/app.css`, op `html[data-cursus][data-theme]`):
  | Cursus | Kleur | Titelletter Arabisch | Motief |
  |---|---|---|---|
  | Fusha | diepblauw, inkt | Amiri | dubbele sierrand |
  | Darija | terracotta, zellige | Rakkas | zellige-patroon |
- **Letters:** Literata voor koppen en uitleg, Geist voor de bediening, Noto Naskh Arabic voor Arabisch.
- **Datakleuren:** lesonderdelen (`ui/parts.js`) en goed/fout; die zijn in beide cursussen gelijk van betekenis.
- **Regels:**
  - Velden zijn ingelaten (`.answer-field`, `.inset`).
  - Hover alleen bij `(hover: hover)`.
  - `prefers-reduced-motion` wordt gerespecteerd.
  - Tekstcontrast minstens 4,5:1 in alle vier de combinaties van cursus en thema.

## Fasen en status
| Fase | Inhoud | Status |
|---|---|---|
| 1 | Vier vragen (variant, techniek, tijd, transliteratie) | ✔ 2026-11-01 |
| 2 | `leerplan.md` (3 jaar, 12 periodes, 228 eenheden) | ✔ goedgekeurd 2026-11-01 |
| 3 | Skelet + volledige voorbeeldles L01 + trainer + flashcards + dashboard | ✔ 2026-11-01, getest in de browser (desktop, 375 px, licht/donker) |
| 4 | Overige lessen, blok voor blok, met een controle na elk blok | ✔ 2026-11-03. Alle 228 eenheden uitgewerkt (144 lessen, 36 herhalingen, 30 Darija, 12 periodetoetsen, 6 niveau-evaluaties; ± 2.990 woordkaarten), gevalideerd en elk blok automatisch getest (100%). 684 onderdelen gemarkeerd op de controlelijst voor een moedertaalspreker |

**Automatische inhoudstest (na elk blok):** draai in de browserconsole `const t = await import('/tools/selftest.js'); await t.run(['j1-p1-l05', ...])`. Elk oefen- en toetsitem wordt dan met het juiste antwoord uit het JSON-bestand beantwoord, en elk item moet "Goed!" geven. Zo vang je antwoorden die de normalisatie niet herkent (leestekens, hamza, eindklinker).
- `await t.runFout(await t.ids({ jaar: 1, periode: 2 }))` beantwoordt alles fout en controleert:
  - "Niet goed"
  - de uitleg in de feedback
  - de tag-fout (+1)
  - dat het woord terugkomt in de flashcards (vervaldatum vandaag, lagere ef)
  - in de toets: ✗ met de uitleg

  De voortgang wordt vooraf bewaard en achteraf teruggezet.
- `await t.runPad(['j1-p1-l05', ...])` loopt het lespad van begin tot eind door: hervatten op de juiste stap, het aantal vragen, elke oefenvraag precies één keer, kaarten, afgeronde onderdelen en de toets.
- `await t.runTrainer()` controleert alle werkwoorden van de trainer.
- `await t.runLezen()` opent alle leesteksten. Per tekst:
  - tikt hij een woord aan
  - beantwoordt hij de vragen goed (100%) en daarna fout ("Niet goed" met uitleg)
- `await t.runWortels()` opent elke wortelpagina (809) en controleert het aantal woorden. Daarnaast controleert hij `pattern()` op een vaste set woorden.
- `await t.runHerhalen()` zaait voortgang en speelt een ronde zwakke plekken helemaal af. Hij controleert:
  - de pool (alleen de gekozen tag, ≤ 3 per les)
  - dat er 10 + 5 vragen zijn
  - dat `laatste` bijgewerkt wordt
- `await t.runKaarten()` importeert een voortgang van versie 2 en controleert:
  - de migratie en de aparte planning per richting
  - Nl → Ar met typen (goed en fout, focus, planning), zinskaarten met het juiste woord en de retentietelling
  - de luistermodus
  - de reeks met rustdag en bevriezing, en retentie, prognose en groei op bekende getallen

**Browsertests met Playwright** (`tests/darb.spec.mjs`, `playwright.config.mjs`, `tools/serve.mjs`):
- Ze testen de gebouwde versie (`dist/`, met service worker), op poort 4173.
- Eenmalig installeren: `npm install` en `npx playwright install chromium webkit firefox`.
- `npx playwright test` draait een steekproef van 5 eenheden in Chromium, Safari/WebKit (iPhone 13) en Firefox (± 4 min):
  - alle pagina's zonder consolefouten en zonder horizontaal scrollen op 375 px
  - zoeken en een diepe link
  - de ene knop op Vandaag, de Route en `runPad` op een paar lessen
  - `run`/`runFout` op de steekproef
  - `runTrainer`
  - `runLezen` op 3 teksten (met `DARB_FULL=1` alle 24) en `runHerhalen`
  - `runWortels` op 45 wortels (met `DARB_FULL=1` alle) en het wortellabel in L04
  - `runKaarten`
  - offline na "Alle lessen offline beschikbaar maken", inclusief een leestekst (alleen Chromium)
- `DARB_FULL=1 npx playwright test --project=chromium` test alle 228 eenheden (PowerShell: `$env:DARB_FULL=1`). Dat duurt een paar uur.
- **In GitHub Actions:**
  - `pages.yml` draait de steekproef vóór elke publicatie. Slaagt die niet, dan wordt er niet gepubliceerd.
  - `tests-volledig.yml` draait elke maandag om 03:00 UTC de volledige test. Hij is ook met de hand te starten.
  - Het verslag staat als artefact bij de run.

**Controle na elke ontwikkelfase:**
- Lessen worden correct weergegeven.
- Elk oefentype geeft de juiste feedback, zowel bij goed als bij fout.
- Toetsscores worden opgeslagen en de voortgang blijft na herladen behouden.
- Flashcards en SRS werken.
- RTL en harakat zijn correct.
- Mobiel (375 px) zonder horizontaal scrollen.
- Console zonder fouten.
- Controlelijst bijgewerkt.

**Bekende beperkingen:**
- Audio zonder opname werkt alleen als het systeem of de browser een Arabische stem heeft. Zonder opname en stem tonen de luisteroefeningen de tekst als terugval.
- Darija-TTS is onbetrouwbaar.
