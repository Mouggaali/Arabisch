# Online, offline en publiceren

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
