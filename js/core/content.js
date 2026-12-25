// Laadt de leerinhoud uit content/. De code kent geen lesinhoud; alles komt uit JSON.

import { COURSES } from './course.js';
import { course } from './store.js';

const BASE = course.base; // map van de open cursus
const cache = new Map();

async function getJson(path) {
  if (!cache.has(path)) {
    cache.set(
      path,
      fetch(path, { cache: 'no-cache' }).then((r) => {
        if (!r.ok) throw new Error(`Kon ${path} niet laden (${r.status}).`);
        return r.json();
      })
    );
  }
  try {
    return await cache.get(path);
  } catch (e) {
    cache.delete(path);
    throw e;
  }
}

let curriculum = null;

export const content = {
  async curriculum() {
    if (!curriculum) {
      curriculum = await getJson(BASE + 'curriculum.json');
      // Index voor snel opzoeken, met verwijzing naar jaar en periode.
      curriculum.index = new Map();
      curriculum.order = [];
      for (const jaar of curriculum.jaren) {
        for (const periode of jaar.periodes) {
          for (const unit of periode.eenheden) {
            unit.jaar = jaar.nr;
            unit.periode = periode.nr;
            curriculum.index.set(unit.id, unit);
            curriculum.order.push(unit);
          }
        }
      }
    }
    return curriculum;
  },

  async unit(id) {
    const c = await this.curriculum();
    return c.index.get(id) || null;
  },

  /** Laad het volledige lesbestand; null als de les nog niet uitgewerkt is. */
  async lesson(id) {
    const unit = await this.unit(id);
    if (!unit || !unit.bestand) return null;
    const data = await getJson(BASE + unit.bestand);
    return { ...data, unit };
  },

  /** Alle uitgewerkte lessen (voor de controlelijst). */
  async allLessons() {
    const c = await this.curriculum();
    const built = c.order.filter((u) => u.bestand);
    return Promise.all(built.map((u) => this.lesson(u.id)));
  },

  async verbs() {
    return getJson(BASE + 'werkwoorden.json');
  },

  /** Compacte index voor de zoekpagina (gegenereerd door tools/build-search-index.mjs). */
  /**
   * Zinnen voor zinskaarten (content/zinnen.json, gegenereerd): zinnen voor een woord als
   * [{ ar, tr, nl, les, begin, lengte }]. Leeg als het bestand niet geladen kan worden.
   */
  async sentencesFor(wordId) {
    let z;
    try { z = await getJson(BASE + 'zinnen.json'); } catch { return []; }
    return (z.woorden[wordId] || []).map(([i, begin, lengte]) => {
      const [ar, tr, nl, les] = z.zinnen[i];
      return { ar, tr, nl, les, begin, lengte };
    });
  },

  async searchIndex() {
    return getJson(BASE + 'zoekindex.json');
  },

  /** Lijst van de leesteksten (content/teksten/index.json): [{id, titel, soort, jaar, periode, naLes, bestand}]. */
  async texts() {
    return (await getJson(BASE + 'teksten/index.json')).teksten;
  },

  async text(id) {
    const entry = (await this.texts()).find((t) => t.id === id);
    if (!entry) return null;
    return { ...(await getJson(BASE + 'teksten/' + entry.bestand)), entry };
  },

  /** Id's van alle eenheden van een cursus en hoeveel er uitgewerkt zijn (keuzescherm). */
  async courseSize(id) {
    const c = await getJson(COURSES[id].base + 'curriculum.json');
    const units = c.jaren.flatMap((j) => j.periodes.flatMap((p) => p.eenheden));
    return { totaal: units.length, klaar: units.filter((u) => u.bestand).length };
  },

  /** Alle inhoudsbestanden van alle cursussen (voor offline gebruik). */
  async allFiles() {
    const out = [];
    for (const { base } of Object.values(COURSES)) {
      const c = await getJson(base + 'curriculum.json');
      const t = await getJson(base + 'teksten/index.json');
      out.push(...['curriculum', 'werkwoorden', 'tags', 'zoekindex', 'zinnen'].map((n) => `${base}${n}.json`),
        ...c.jaren.flatMap((j) => j.periodes.flatMap((p) => p.eenheden)).filter((u) => u.bestand).map((u) => base + u.bestand),
        base + 'teksten/index.json', ...t.teksten.map((x) => base + 'teksten/' + x.bestand));
    }
    return out;
  },

  tagLabel(tag) {
    return curriculum?.tags?.[tag] || tag;
  },
};
