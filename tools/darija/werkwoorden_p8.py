"""Voegt de werkwoorden van jaar 2 periode 8 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit; eventueel | gebiedend)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
sameh | {R} | س م ح | سامح=sāməḥ; سامح=sāməḥ; سامحات=sāmḥat; سامحو=sāmḥu | سامح=sāməḥ; سامحي=sāmḥi; سامحو=sāmḥu | vergeven
hafed | {R} | ح ف ظ | حافظ=ḥāfəḍ; حافظ=ḥāfəḍ; حافظات=ḥāfḍat; حافظو=ḥāfḍu | حافظ=ḥāfəḍ; حافظي=ḥāfḍi; حافظو=ḥāfḍu | beschermen, bewaren | Met «على»: «كانحافظ على».
hreb | {R} | ه ر ب | هرب=hrəb; هرب=hrəb; هربات=hərbat; هربو=hərbu | هرب=hrəb; هربي=hərbi; هربو=hərbu | vluchten, weglopen
kdeb | {R} | ك د ب | كدب=kdəb; كدب=kdəb; كدبات=kədbat; كدبو=kədbu | كدب=kdəb; كدبي=kədbi; كدبو=kədbu | liegen
ash | {H} | ع ي ش | عش=ʿəš; عاش=ʿāš; عاشت=ʿāšət; عاشو=ʿāšu | عيش=ʿīš; عيشي=ʿīši; عيشو=ʿīšu | leven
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
