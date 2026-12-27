# Hoe de onderdelen van de app werken

## Vandaag en menu
- **Menu:** Vandaag, Route (`#/lessen`), Oefenen (`#/oefenen`: kaarten, werkwoorden, leesteksten, zwakke plekken, woordenboek) en Voortgang. Zoeken en instellingen staan bovenaan.
- **Vandaag** heeft één knop. `todayPlan()` in `progress-model.js` bepaalt de volgorde: kaarten, les, zwakke plekken. `nextStep()` kiest de eerste die niet klaar is; `LES_PER_DAG` stappen van het lespad is genoeg voor een dag. Planning en cijfers staan bij Voortgang.

## Lespad (`#/les/<id>`, `core/path.js`)
- **Stappen:** `buildPath(les)` maakt van het lesbestand één pad: een groepje van ± 5 woorden (`w0…`), een grammaticapunt (`g0…`), de oefensets (`s0…`) en de toets (`t`). Het lesbestand verandert niet.
- **Vragen:** na elk groepje woorden twee vragen. Na een grammaticapunt hooguit twee, gekozen uit de oefensets op woordoverlap of gemaakt van een voorbeeld; bij sommige punten past er maar één of geen. Een vraag die hier gesteld is, komt niet terug in de set.
- **Voortgang:** `store.lesson(id).pad` (sleutels van gedane stappen, `store.markStep`) en de dagtellers `stappen` en `zwak`. De sleutels moeten stabiel blijven: verander de groepsgrootte niet zomaar.
- **Naslag:** `#/les/<id>/woorden|grammatica|oefeningen|toets` toont de hele les per onderdeel; een afgeronde les opent daar.
- **Telefoon:** `body.is-focus` verbergt de balken. `.dock` houdt feedback en knop onderaan; `--kbd-h` schuift hem boven het Arabische toetsenbord.

## Flashcards (`#/kaarten`)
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

## Statistieken en reeks (`progress-model.js`, Voortgang → "Geheugen en tempo")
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

## Zwakke plekken oefenen (`#/herhalen`)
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

## Wortels en woordfamilies (`#/wortel/<letters>`)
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
