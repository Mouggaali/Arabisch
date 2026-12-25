"""Voegt de werkwoorden van jaar 2 periode 7 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit; eventueel | gebiedend)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
sam | {H} | ص و م | صم=ṣəm; صام=ṣām; صامت=ṣāmət; صامو=ṣāmu | صوم=ṣūm; صومي=ṣūmi; صومو=ṣūmu | vasten
sella | {K} | ص ل ي | صلي=ṣəlli; صلى=ṣəlla; صلات=ṣəllāt; صلاو=ṣəllāw | صلي=ṣəlli; صلي=ṣəlli; صليو=ṣəlliw | bidden
shteh | {R} | ش ط ح | شطح=šṭəḥ; شطح=šṭəḥ; شطحات=šəṭḥat; شطحو=šəṭḥu | شطح=šṭəḥ; شطحي=šəṭḥi; شطحو=šəṭḥu | dansen
ghenna | {K} | غ ن ي | غني=ġənni; غنى=ġənna; غنات=ġənnāt; غناو=ġənnāw | غني=ġənni; غني=ġənni; غنيو=ġənniw | zingen
rbeh | {R} | ر ب ح | ربح=rbəḥ; ربح=rbəḥ; ربحات=rəbḥat; ربحو=rəbḥu | ربح=rbəḥ; ربحي=rəbḥi; ربحو=rəbḥu | winnen, verdienen
khser | {R} | خ س ر | خسر=xsər; خسر=xsər; خسرات=xəsrat; خسرو=xəsru | خسر=xsər; خسري=xəsri; خسرو=xəsru | verliezen
am | {H} | ع و م | عم=ʿəm; عام=ʿām; عامت=ʿāmət; عامو=ʿāmu | عوم=ʿūm; عومي=ʿūmi; عومو=ʿūmu | zwemmen
hajer | {R} | ه ج ر | هاجر=hājər; هاجر=hājər; هاجرات=hājrat; هاجرو=hājru | هاجر=hājər; هاجري=hājri; هاجرو=hājru | emigreren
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
