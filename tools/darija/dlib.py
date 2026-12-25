"""Compacte schrijfhulp voor de Darija-lessen (bovenop tools/lesson_lib.py).
- «عربي» in een tekst wordt {ar|عربي}.
- {a/b} in een antwoord geeft alle varianten: "{hoi/hallo}, alles goed?".
- x="woord" (Arabisch, zoals op de kaart) koppelt een item aan de woordkaart; koppelparen doen dat vanzelf.
"""
import glob, itertools, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
sys.stdout.reconfigure(encoding="utf-8")
import lesson_lib as L
from lesson_lib import tekst, tabel, waarom, letop, gram, vv
L.CURSUS = "darija"
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent / "content" / "darija"
IDS = {}  # Arabisch op de kaart -> woord-id, over alle lessen heen
for f in sorted(glob.glob(str(ROOT / "jaar-*/periode-*/*.json"))):
    for _w in json.load(open(f, encoding="utf-8"))["woorden"]:
        IDS[_w["ar"]] = _w["id"]

def expand(s):
    parts = re.split(r"\{([^{}|]*/[^{}|]*)\}", s)
    opts = [p.split("/") if i % 2 else [p] for i, p in enumerate(parts)]
    return [re.sub(r"\s+", " ", "".join(c)).strip() for c in itertools.product(*opts)]
def many(a): return [y for s in (a if isinstance(a, list) else [a]) for y in expand(s)]
def _kw(x, kw):
    if x:
        if x not in IDS: raise KeyError(f"geen woordkaart: {x}")
        kw["woord"] = IDS[x]
    return kw
def rows(s): return [[c.strip() for c in l.split("|")] for l in s.strip().splitlines() if l.strip()]

def woorden(j, p, code, s):
    """Regel: ar | tr | nl;nl | soort | notitie | alt;alt | controlenotitie"""
    lid, out = f"da-j{j}-p{p}-{code.lower()}", []
    for i, r in enumerate(rows(s), 1):
        r += [""] * (7 - len(r))
        d = {"id": f"{lid}-w{i:02d}", "ar": r[0], "tr": r[1], "nl": [x.strip() for x in r[2].split(";")], "soort": r[3]}
        if r[4]: d["notitie"] = r[4]
        if r[5]: d["alt"] = [x.strip() for x in r[5].split(";")]
        if r[6]: d["review"] = {"status": "onzeker", "note": r[6]}
        IDS[r[0]] = d["id"]; out.append(d)
    return out
def vb(s): return L.vb(*[tuple(r) for r in rows(s)])
def mk(tag, vraag, opties, uitleg, x=None, **kw): return L.mk(tag, vraag, opties, uitleg, **_kw(x, kw))
def lu(tag, t, vraag, opties, uitleg): return L.lu(tag, t, vraag, opties, uitleg)
def iv(tag, zin, nl, bank, uitleg, x=None, **kw): return L.iv(tag, zin, nl, bank, bank[0], uitleg, **_kw(x, kw))
def typ(tag, zin, nl, ant, uitleg, x=None, **kw): return L.iv(tag, zin, nl, None, many(ant), uitleg, **_kw(x, kw))
def na(tag, bron, ant, uitleg, x=None): return L.na(tag, bron, many(ant), uitleg, **_kw(x, {}))
def an(tag, bron, tr, ant, uitleg, x=None): return L.an(tag, bron, many(ant), uitleg, tr=tr, **_kw(x, {}))
def ko(tag, s, uitleg="Herhaal de woordenlijst."):
    return L.ko(tag, [(a, n) + ((IDS[a],) if a in IDS else ()) for a, n in rows(s)], uitleg)
def od(tag, nl, zin, uitleg, ook=None):
    it = L.od(tag, nl, zin.split(), uitleg)
    if ook: it["ook"] = [z.split() for z in ook]
    return it
def spreek(tag, opdracht, model, checklist, uitleg): return L.sb(tag, opdracht, rows(model), checklist, uitleg, modus="spreken")

def _ar(o):
    if isinstance(o, str): return re.sub(r"«([^»]*)»", r"{ar|\1}", o)
    if isinstance(o, list): return [_ar(x) for x in o]
    if isinstance(o, tuple): return tuple(_ar(x) for x in o)
    if isinstance(o, dict): return {k: _ar(v) for k, v in o.items()}
    return o
def _streep(o):
    """Een uitgang als -i mag niet na het streepje afbreken: vast streepje (U+2011) in titels en uitleg van de grammatica."""
    if isinstance(o, str): return re.sub(r"(?<![\w‑])-(?=[^\W\d])", "\u2011", o)
    if isinstance(o, list): return [_streep(x) for x in o]
    return {k: _streep(v) if k in ("titel", "md", "blokken") else v for k, v in o.items()}
def les(j, p, code, titel, thema, doelen, wd, gr, oef, toets, typ="les", uitleg=None):
    L.save(j, p, code, typ, titel, thema, _ar(doelen), _ar(wd), _streep(_ar(gr)), _ar(oef), _ar(toets), woordenUitleg=uitleg)

def tags(**nieuw):
    f = ROOT / "tags.json"
    t = json.load(open(f, encoding="utf-8"))
    t.update({k.replace("_", "-"): v for k, v in nieuw.items()})
    with open(f, "w", encoding="utf-8", newline="\n") as out:
        out.write(json.dumps(t, ensure_ascii=False, indent=2) + "\n")

# ── werkwoorden: zelfde vormen als js/core/conjugate-darija.js ──
_PRE = dict(ana=("ن", "n"), nta=("ت", "t"), nti=("ت", "t"), huwa=("ي", "y"), hiya=("ت", "t"), hna=("ن", "n"), ntuma=("ت", "t"), huma=("ي", "y"))
_NL = dict(ana="ik", nta="jij (man)", nti="jij (vrouw)", huwa="hij", hiya="zij (één vrouw)", hna="wij", ntuma="jullie", huma="zij (groep)")
_VERL = dict(ana=("ت", "t"), nta=("تي", "ti"), nti=("تي", "ti"), hna=("نا", "na"), ntuma=("تو", "tu"))
_STAM = dict(nti="jij_v", hna="mv", ntuma="mv", huma="mv")
_KL = "aeiouāēīōūə"
def _lang(t): return t[:-1] + dict(a="ā", i="ī", u="ū").get(t[-1], t[-1])
def vorm(werkwoord, persoon, tijd="heden", niet=False):
    """(arabisch, translit) van een trainer-werkwoord; tijd: heden, verleden, kaal, toekomst of gebiedend."""
    st = next(v for v in json.load(open(ROOT / "werkwoorden.json", encoding="utf-8"))["werkwoorden"] if v["id"] == werkwoord)["stammen"]
    if tijd == "gebiedend":
        a, t = st["gebiedend"][{"nta": "jij_m", "nti": "jij_v", "ntuma": "jullie"}[persoon]] if "gebiedend" in st else st["heden"][_STAM.get(persoon, "enk")]
    elif tijd == "verleden":
        if persoon in _VERL: a, t = st["verleden"]["ik"][0] + _VERL[persoon][0], _lang(st["verleden"]["ik"][1]) + _VERL[persoon][1]
        else: a, t = st["verleden"][dict(huwa="hij", hiya="zij", huma="zij_mv")[persoon]]
    else:
        a, t = st["heden"][_STAM.get(persoon, "enk")]
        pa, pt = _PRE[persoon]
        if tijd == "heden": a, t = "كا" + pa + a, "ka" + pt + t
        else: a, t = pa + a, pt + ("ə" if t[0] not in _KL and t[1:2] and t[1] not in _KL else "") + t
        if tijd == "toekomst": a, t = "غادي " + a, "ġādi " + t
    return (f"ما {re.sub('ى$', 'ا', a)}ش", f"ma {_lang(t)}š") if niet else (a, t)
def heden(werkwoord, persoon, niet=False): return vorm(werkwoord, persoon, "heden", niet)
def vh(tag, vraag, werkwoord, personen, uitleg, niet=False, tijd="heden"):
    """Vervoegoefening met een trainer-werkwoord; personen als 'ana nta huwa'."""
    return vv(tag, vraag, [(_NL[p],) + vorm(werkwoord, p, tijd, niet) for p in personen.split()], uitleg)
_JIJ = {**_NL, "nta": "jij (man of vrouw)"}
def vt(tag, vraag, werkwoord, personen, uitleg, niet=False):
    """Vervoegoefening in de verleden tijd ('jij' is één vorm voor man en vrouw)."""
    return vv(tag, vraag, [(_JIJ[p],) + vorm(werkwoord, p, "verleden", niet) for p in personen.split()], uitleg)
def vtabel(werkwoord, personen, tijd, niet=True):
    """Tabelrijen: persoon | wel | niet."""
    n = _JIJ if tijd == "verleden" else _NL
    return [[n[p]] + ["|".join(vorm(werkwoord, p, tijd, k)) for k in ((False, True) if niet else (False,))] for p in personen.split()]
