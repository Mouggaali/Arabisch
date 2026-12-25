// Service worker: maakt de app installeerbaar en offline bruikbaar.
// - App-schil (html, css, js, vendor): in productie cache-first; tools/build-dist.mjs vult VERSION en SHELL in.
// - Lesinhoud (content/*.json): eerst uit de cache, op de achtergrond ververst (stale-while-revalidate).
// - Opnames (content/audio/*.mp3): cache-first, Range-verzoeken uit de cache beantwoord (zie audio()).
// - Lettertypen van Google Fonts: runtimecache.
// Lokaal (VERSION 'dev') gaat alles eerst naar het netwerk, zodat wijzigingen meteen zichtbaar zijn;
// de cache is dan alleen terugval als de server uit staat.

const VERSION = 'dev';
const SHELL = ['./', 'index.html'];
const SHELL_CACHE = 'darb-shell-' + VERSION;
const CONTENT_CACHE = 'darb-content';
const FONT_CACHE = 'darb-fonts';

self.addEventListener('install', (e) => {
  // cache: 'reload' slaat de HTTP-cache over (GitHub Pages cachet 10 minuten), anders kan een
  // nieuwe versie deels oude bestanden bevatten.
  e.waitUntil(caches.open(SHELL_CACHE).then((c) => c.addAll(SHELL.map((u) => new Request(u, { cache: 'reload' })))));
  if (VERSION === 'dev') self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k.startsWith('darb-shell-') && k !== SHELL_CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

// De pagina vraagt om de nieuwe versie te activeren (knop "Herladen").
self.addEventListener('message', (e) => {
  if (e.data?.type === 'SKIP_WAITING') self.skipWaiting();
});

// Herinnering (Periodic Background Sync, alleen Chrome/Android met geïnstalleerde app).
// De pagina schrijft in cache 'darb-status' wanneer er voor het laatst geoefend is (de service worker
// kan localStorage niet lezen). Is dat niet vandaag en is er vandaag nog geen melding geweest, dan volgt een melding.
const STATUS_CACHE = 'darb-status';
const STATUS_URL = 'status.json';

self.addEventListener('periodicsync', (e) => {
  if (e.tag === 'darb-herinnering') e.waitUntil(remind());
});

async function remind() {
  const cache = await caches.open(STATUS_CACHE);
  const res = await cache.match(STATUS_URL);
  if (!res) return;
  const status = await res.json();
  const vandaag = new Date().toLocaleDateString('sv-SE');
  if (!status.herinnering || status.laatsteActiviteit === vandaag || status.laatsteMelding === vandaag) return;
  if (new Date().getHours() < 9) return; // niet 's nachts
  if ((status.rustdagen || []).includes(new Date().getDay())) return; // rustdag
  await self.registration.showNotification('Tijd voor Arabisch', {
    body: status.reeks > 1 ? `Houd je reeks van ${status.reeks} dagen vast: herhaal even je flashcards.` : 'Je flashcards staan klaar. Een kwartiertje is genoeg.',
    icon: 'icons/icon-192.png', badge: 'icons/icon-192.png', tag: 'darb-herinnering', data: { url: './#/kaarten' },
  });
  await cache.put(STATUS_URL, new Response(JSON.stringify({ ...status, laatsteMelding: vandaag }), { headers: { 'Content-Type': 'application/json' } }));
}

self.addEventListener('notificationclick', (e) => {
  e.notification.close();
  const url = new URL(e.notification.data?.url || './', self.registration.scope).href;
  e.waitUntil((async () => {
    const wins = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
    const open = wins.find((w) => w.url.startsWith(self.registration.scope));
    if (open) { await open.navigate(url).catch(() => null); return open.focus(); }
    return self.clients.openWindow(url);
  })());
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(staleWhileRevalidate(req, FONT_CACHE));
    return;
  }
  if (url.origin !== self.location.origin) return;

  if (url.pathname.includes('/content/audio/') && url.pathname.endsWith('.mp3')) {
    e.respondWith(audio(req));
    return;
  }
  if (url.pathname.includes('/content/')) {
    e.respondWith(VERSION === 'dev' ? networkFirst(req, CONTENT_CACHE) : staleWhileRevalidate(req, CONTENT_CACHE));
    return;
  }
  if (req.mode === 'navigate') {
    e.respondWith(networkFirst(req, SHELL_CACHE, 'index.html'));
    return;
  }
  e.respondWith(VERSION === 'dev' ? networkFirst(req, SHELL_CACHE) : cacheFirst(req, SHELL_CACHE));
});

async function cacheFirst(req, name) {
  const hit = await caches.match(req, { ignoreSearch: true });
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) (await caches.open(name)).put(req, res.clone());
  return res;
}

async function networkFirst(req, name, fallback) {
  try {
    const res = await fetch(req);
    if (res.ok) (await caches.open(name)).put(req, res.clone());
    return res;
  } catch (err) {
    const hit = (await caches.match(req, { ignoreSearch: true })) || (fallback && (await caches.match(fallback)));
    if (hit) return hit;
    throw err;
  }
}

async function staleWhileRevalidate(req, name) {
  const cache = await caches.open(name);
  const hit = await cache.match(req, { ignoreSearch: true });
  const update = fetch(req).then((res) => {
    if (res.ok || res.type === 'opaque') cache.put(req, res.clone());
    return res;
  }).catch(() => null);
  return hit || (await update) || Response.error();
}

/**
 * Opnames (content/audio/*.mp3): de naam komt uit de tekst, dus een opname verandert nooit. Eerst uit de cache;
 * anders het hele bestand ophalen (zonder Range) en bewaren. Een Range-verzoek van de mediaspeler (Safari doet
 * dat altijd) krijgt een 206-antwoord met het gevraagde stuk; een deel-antwoord kan zelf niet in de cache.
 */
async function audio(req) {
  const cache = await caches.open(CONTENT_CACHE);
  let res = await cache.match(req.url, { ignoreSearch: true });
  if (!res) {
    res = await fetch(req.url);
    if (!res.ok) return res;
    await cache.put(req.url, res.clone());
  }
  const range = req.headers.get('range');
  const m = range && /bytes=(\d*)-(\d*)/.exec(range);
  if (!m) return res;
  const buf = await res.arrayBuffer();
  const size = buf.byteLength;
  let start = m[1] === '' ? Math.max(0, size - Number(m[2])) : Number(m[1]);
  let end = m[1] !== '' && m[2] !== '' ? Math.min(Number(m[2]), size - 1) : size - 1;
  if (start >= size || start > end) {
    return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${size}` } });
  }
  return new Response(buf.slice(start, end + 1), {
    status: 206,
    headers: {
      'Content-Type': res.headers.get('Content-Type') || 'audio/mpeg',
      'Content-Range': `bytes ${start}-${end}/${size}`,
      'Content-Length': String(end - start + 1),
      'Accept-Ranges': 'bytes',
    },
  });
}
