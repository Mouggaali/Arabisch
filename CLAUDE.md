# Darb, Arabische leeromgeving

Interactieve leermethode Arabisch voor een Nederlandstalige leerling: schrift beheerst, A0 voor grammatica en woordenschat, doel minimaal B1.
Vaste lesopbouw, een systematische grammaticalijn, thematische woordenschat en veel herhaling.
**Alle UI-teksten, uitleg, vertalingen en gesprekken zijn Nederlands.**

**De repository is openbaar.** Een push naar `main` publiceert de site als de tests slagen. Push (en `publiceer.bat`) alleen als de gebruiker erom vraagt.

## Lees eerst wat bij je taak hoort
| Taak | Bestand |
|---|---|
| Les, leestekst, opname, vervoeging of Darija-inhoud maken of corrigeren | [docs/lesinhoud.md](docs/lesinhoud.md) |
| Lespad, kaarten, statistieken, zwakke plekken of wortels aanpassen | [docs/onderdelen.md](docs/onderdelen.md) |
| Weten waar iets staat | [docs/mappen.md](docs/mappen.md) |
| Testen | [docs/testen.md](docs/testen.md) |
| Publiceren, service worker, herinnering | [docs/publiceren.md](docs/publiceren.md) |
| Opbouw van de cursus | `leerplan.md` en `leerplan-darija.md` (de bron van waarheid) |

## Belangrijkste commando's
```bash
node tools/validate.mjs             # controle van alle lesbestanden, na elke inhoudswijziging
node tools/build-curriculum.mjs     # na een wijziging in het leerplan of een nieuwe les
node tools/build-search-index.mjs   # na een wijziging van lesinhoud
npx playwright test                 # browsertests (± 4 min), eerst node tools/build-dist.mjs
```
**Gegenereerd, nooit met de hand wijzigen:** `content/curriculum.json`, `zoekindex.json`, `zinnen.json`, `content/audio/index.json` en `dist/`. `vendor/` ook niet bewerken.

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
- **Werkwoorden:** `content/darija/werkwoorden.json` met `stammen` (uitleg bovenaan `conjugate-darija.js`).

## Vastgelegde keuzes (stap 1, 2026-11-01)
| Onderwerp | Keuze |
|---|---|
| Variant (Fusha-cursus) | **Fusha** als hoofdspoor, met een **Marokkaans Darija**-spoor vanaf jaar 1 periode 3 (D-lessen) |
| Techniek | Vanilla HTML, CSS en JS (ES-modules), **geen build-stap en geen backend**. Voortgang in `localStorage` met export en import (JSON). Lokale server via `start.bat` |
| Tijd | 5–7 uur per week. Ongeveer 1,5 eenheid per week, 40 studieweken per jaar. B1 na 3 jaar |
| Transliteratie | **Optioneel.** Instelling `auto` volgt de les (`translitStandaard`): aan in jaar 1 periode 1–2, daarna uit. Bij Darija altijd aan |
| Design | Sinds 2026-12-26: rustig schoolboek, met een eigen sfeer per cursus (zie "Design"). Glas alleen voor de navigatie. Daarvoor: `scroll-glass`-skill |

Het leerplan staat in **`leerplan.md`** (goedgekeurd). Wijzig de opbouw alleen daar en draai daarna `node tools/build-curriculum.mjs`. Leg elke wijziging vast in het wijzigingslog onderaan `leerplan.md`.

## Starten
- **Online:** https://mouggaali.github.io/Arabisch/ (GitHub Pages, repository `Mouggaali/Arabisch`). Installeerbaar als app en offline bruikbaar.
- **Lokaal:** dubbelklik `start.bat`. Dat start `py -m http.server 8080` en opent http://localhost:8080.
- Een server is nodig: browsers blokkeren `fetch()` van lesbestanden via `file://`.
- In Claude Code: `.claude/launch.json` → configuratie `darb`.
- Na het wijzigen van een bestand cacht de browser soms de oude versie. Doe dan `await fetch(pad, {cache:'reload'})` voor elk gewijzigd bestand, of een harde refresh.
- Voortgang staat per adres in de browser: localhost en de online versie delen niets. Gebruik export/import in Instellingen.

## Arabische conventies (kwaliteitseisen)
- **Volledige vocalisatie** in jaar 1 en 2. Controleer elk woord op spelling, harakat, shadda en hamza.
- **Transliteratie** volgens DIN 31635 met j voor ج: ʾ ṯ j ḥ ḫ ḏ š ṣ ḍ ṭ ẓ ʿ ġ q, lange klinkers ā ī ū, lidwoord geassimileerd (aš-šams).
  - Woordenlijsten gebruiken de pausavorm (bi-ḫayr).
  - Voorbeeldzinnen gebruiken de volledige uitspraak (bi-ḫayrin).
  - Darija gebruikt hetzelfde systeem, met ə.
- **Onzeker = markeren, nooit gokken.** Zet `"review": { "status": "onzeker", "note": "wat er gecontroleerd moet worden" }` op het woord, voorbeeld of item.
  - Het item verschijnt dan in de app op de pagina **Controlelijst** (`#/controle`).
  - **D-lessen in de Fusha-cursus** krijgen standaard een review-markering. In de losse Darija-cursus alleen bij echte twijfel.
- Verzin geen regels of vertalingen. Twijfel je over een regionale variant, noem de standaard (MSA) en markeer de rest.

## Architectuurafspraken
- **Inhoud ≠ code.** Geen Arabische lesinhoud in JS. Nieuwe inhoud vraagt geen codewijziging.
- **Voortgang ≠ inhoud.** `store.js` (versie 3) bewaart alleen id's, scores, SRS-kaarten (met een kopie van ar/tr/nl, zodat flashcards zonder de lesbestanden werken; met `actief` voor de tweede richting), tags (met `laatste`: de laatste 10 antwoorden), dagtellingen, gelezen teksten en de reeks (`reeks`).
  - Migratie 2 → 3: gekende kaarten krijgen een actieve planning, gespreid over de komende 14 dagen.
  - Verandert het formaat, verhoog dan `VERSION` en schrijf een stap in `migrate()`.
- **Views** schrijven alleen naar `main`. Afgeleide cijfers horen in `progress-model.js`.
- **Oefentype toevoegen:**
  1. Maak een module in `js/exercises/` met `render(item, ctx) → { el, ready(), check() → {ok, gegeven, juist, hint?, deels?}, focus?, autoSubmit? }`.
  2. Registreer de module in `TYPES` in `runner.js`.
  3. Documenteer de module in de tabel in `docs/lesinhoud.md`.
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
