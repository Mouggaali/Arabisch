"""Voegt de werkwoorden van jaar 2 periode 6 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit; eventueel | gebiedend)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
denn | {D} | ظ ن ن | ضني=ḍənni; ضن=ḍənn; ضنات=ḍənnat; ضنو=ḍənnu | ضن=ḍənn; ضني=ḍənni; ضنو=ḍənnu | denken, vermoeden | Ook gespeld als «ظن».
ban | {H} | ب ي ن | بن=bən; بان=bān; بانت=bānət; بانو=bānu | بان=bān; باني=bāni; بانو=bānu | lijken, zichtbaar zijn
fekker | {D} | ف ك ر | فكر=fəkkər; فكر=fəkkər; فكرات=fəkkrat; فكرو=fəkkru | فكر=fəkkər; فكري=fəkkri; فكرو=fəkkru | nadenken
nseh | {R} | ن ص ح | نصح=nṣəḥ; نصح=nṣəḥ; نصحات=nəṣḥat; نصحو=nəṣḥu | نصح=nṣəḥ; نصحي=nəṣḥi; نصحو=nəṣḥu | aanraden, advies geven
khtar | {H} | خ ي ر | ختر=xtər; ختار=xtār; ختارت=xtārət; ختارو=xtāru | ختار=xtār; ختاري=xtāri; ختارو=xtāru | kiezen
eemmer | {D} | ع م ر | عمر=ʿəmmər; عمر=ʿəmmər; عمرات=ʿəmmrat; عمرو=ʿəmmru | عمر=ʿəmmər; عمري=ʿəmmri; عمرو=ʿəmmru | vullen, invullen
wafeq | {R} | و ف ق | وافق=wāfəq; وافق=wāfəq; وافقات=wāfqat; وافقو=wāfqu | وافق=wāfəq; وافقي=wāfqi; وافقو=wāfqu | akkoord gaan
nqes | {R} | ن ق ص | نقص=nqəṣ; نقص=nqəṣ; نقصات=nəqṣat; نقصو=nəqṣu | نقص=nqəṣ; نقصي=nəqṣi; نقصو=nəqṣu | verminderen, minderen
"""
f = ROOT / "werkwoorden.json"
d = json.load(open(f, encoding="utf-8")); have = {v["id"] for v in d["werkwoorden"]}
stam = lambda s, namen: dict(zip(namen, [x.strip().split("=") for x in s.split(";")]))
for r in rows(W):
    if r[0] in have: continue
    v = stam(r[3], ["ik", "hij", "zij", "zij_mv"]); h = stam(r[4], ["enk", "jij_v", "mv"])
    e = {"id": r[0], "ar": v["hij"][0], "tr": v["hij"][1], "nl": r[5], "groep": r[1], "wortel": r[2].split(), "stammen": {"verleden": v, "heden": h}}
    if len(r) > 6 and r[6]: e["notitie"] = r[6]
    if len(r) > 7: e["stammen"]["gebiedend"] = stam(r[7], ["jij_m", "jij_v", "jullie"])
    d["werkwoorden"].append(e)
with open(f, "w", encoding="utf-8", newline="\n") as o: o.write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print(len(d["werkwoorden"]), "werkwoorden")
