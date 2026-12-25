"""Voegt de werkwoorden van jaar 2 periode 5 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit; eventueel | gebiedend)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
hett | {D} | ح ط ط | حطي=ḥəṭṭi; حط=ḥəṭṭ; حطات=ḥəṭṭat; حطو=ḥəṭṭu | حط=ḥəṭṭ; حطي=ḥəṭṭi; حطو=ḥəṭṭu | neerleggen, neerzetten
redd | {D} | ر د د | ردي=rəddi; رد=rədd; ردات=rəddat; ردو=rəddu | رد=rədd; ردي=rəddi; ردو=rəddu | teruggeven
qettee | {D} | ق ط ع | قطع=qəṭṭəʿ; قطع=qəṭṭəʿ; قطعات=qəṭṭʿat; قطعو=qəṭṭʿu | قطع=qəṭṭəʿ; قطعي=qəṭṭʿi; قطعو=qəṭṭʿu | snijden
khellet | {D} | خ ل ط | خلط=xəlləṭ; خلط=xəlləṭ; خلطات=xəllṭat; خلطو=xəllṭu | خلط=xəlləṭ; خلطي=xəllṭi; خلطو=xəllṭu | mengen
kherrej | {D} | خ ر ج | خرج=xərrəj; خرج=xərrəj; خرجات=xərrjat; خرجو=xərrju | خرج=xərrəj; خرجي=xərrji; خرجو=xərrju | naar buiten brengen, eruit halen
dekhkhel | {D} | د خ ل | دخل=dəxxəl; دخل=dəxxəl; دخلات=dəxxlat; دخلو=dəxxlu | دخل=dəxxəl; دخلي=dəxxli; دخلو=dəxxlu | naar binnen brengen
fiyeq | {D} | ف ي ق | فيق=fiyyəq; فيق=fiyyəq; فيقات=fiyyqat; فيقو=fiyyqu | فيق=fiyyəq; فيقي=fiyyqi; فيقو=fiyyqu | wakker maken
qerra | {K} | ق ر ي | قري=qərri; قرى=qərra; قرات=qərrāt; قراو=qərrāw | قري=qərri; قري=qərri; قريو=qərriw | lesgeven
neqqa | {K} | ن ق ي | نقي=nəqqi; نقى=nəqqa; نقات=nəqqāt; نقاو=nəqqāw | نقي=nəqqi; نقي=nəqqi; نقيو=nəqqiw | schoonmaken
kra | {K} | ك ر ي | كري=kri; كرا=kra; كرات=krāt; كراو=krāw | كري=kri; كري=kri; كريو=kriw | huren, verhuren
bka | {K} | ب ك ي | بكي=bki; بكا=bka; بكات=bkāt; بكاو=bkāw | بكي=bki; بكي=bki; بكيو=bkiw | huilen
jra | {K} | ج ر ي | جري=jri; جرا=jra; جرات=jrāt; جراو=jrāw | جري=jri; جري=jri; جريو=jriw | rennen
sala | {K} | س ل ي | سالي=sāli; سالا=sāla; سالات=sālāt; سالاو=sālāw | سالي=sāli; سالي=sāli; ساليو=sāliw | klaar zijn, afronden
tfahem | {R} | ف ه م | تفاهم=tfāhəm; تفاهم=tfāhəm; تفاهمات=tfāhmat; تفاهمو=tfāhmu | تفاهم=tfāhəm; تفاهمي=tfāhmi; تفاهمو=tfāhmu | het eens worden, met elkaar opschieten
tkhasem | {R} | خ ص م | تخاصم=txāṣəm; تخاصم=txāṣəm; تخاصمات=txāṣmat; تخاصمو=txāṣmu | تخاصم=txāṣəm; تخاصمي=txāṣmi; تخاصمو=txāṣmu | ruziemaken
therres | {D} | ه ر س | تهرس=thərrəs; تهرس=thərrəs; تهرسات=thərrsat; تهرسو=thərrsu | تهرس=thərrəs; تهرسي=thərrsi; تهرسو=thərrsu | breken, stukgaan
sebbegh | {D} | ص ب غ | صبغ=ṣəbbəġ; صبغ=ṣəbbəġ; صبغات=ṣəbbġat; صبغو=ṣəbbġu | صبغ=ṣəbbəġ; صبغي=ṣəbbġi; صبغو=ṣəbbġu | verven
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
