# Mappenstructuur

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
    path.js             lespad: buildPath(les) → stappen, wordQuestions, grammarQuestions (zie "Lespad" in onderdelen.md)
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
tools/build-audio.mjs        maakt opnames met Azure Speech (zie "Opnames" in lesinhoud.md) en schrijft content/audio/index.json
tools/build-search-index.mjs content/*.json → content/zoekindex.json en content/zinnen.json; draai na het wijzigen van lesinhoud
tools/validate.mjs           structuurcontrole van alle lesbestanden (node tools/validate.mjs)
tools/serve.mjs              statische server voor dist/ (+ tools/selftest.js) voor de Playwright-tests
tests/darb.spec.mjs          Playwright-browsertests; playwright.config.mjs, package.json (alleen voor de tests)
tools/dedupe-words.py        verwijdert woordkaarten die validate.mjs als dubbel meldt uit de nieuwere les, plus verwijzingen ernaar (py tools/dedupe-words.py)
tools/lesson_lib.py          Python-helpers om lesbestanden compact te genereren (mk, iv, vv, words, save …)
tools/add_words.py           voegt woordkaarten toe aan een bestaand lesbestand (na dedupe)
```
