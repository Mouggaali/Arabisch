# Testen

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
