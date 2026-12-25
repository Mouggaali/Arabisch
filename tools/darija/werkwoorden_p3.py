"""Voegt de werkwoorden van jaar 1 periode 3 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit; eventueel | gebiedend)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
kan | {H} | ك و ن | كن=kun; كان=kān; كانت=kānət; كانو=kānu | كون=kūn; كوني=kūni; كونو=kūnu | zijn (in verleden en toekomst)
khda | {K} | ا خ د | خدي=xdi; خدا=xda; خدات=xdāt; خداو=xdāw | اخد=āxud; اخدي=āxdi; اخدو=āxdu | nemen, pakken | | خود=xūd; خودي=xūdi; خودو=xūdu
bda | {K} | ب د ا | بدي=bdi; بدا=bda; بدات=bdāt; بداو=bdāw | بدا=bda; بداي=bdāy; بداو=bdāw | beginnen
bqa | {K} | ب ق ي | بقي=bqi; بقا=bqa; بقات=bqāt; بقاو=bqāw | بقا=bqa; بقاي=bqāy; بقاو=bqāw | blijven
nsa | {K} | ن س ي | نسي=nsi; نسا=nsa; نسات=nsāt; نساو=nsāw | نسا=nsa; نساي=nsāy; نساو=nsāw | vergeten
lqa | {K} | ل ق ي | لقي=lqi; لقا=lqa; لقات=lqāt; لقاو=lqāw | لقا=lqa; لقاي=lqāy; لقاو=lqāw | vinden
tlaqa | {K} | ل ق ي | تلاقي=tlāqi; تلاقى=tlāqa; تلاقات=tlāqāt; تلاقاو=tlāqāw | تلاقى=tlāqa; تلاقاي=tlāqāy; تلاقاو=tlāqāw | elkaar ontmoeten, afspreken
tsenna | {K} | س ن ي | تسني=tsənni; تسنى=tsənna; تسنات=tsənnāt; تسناو=tsənnāw | تسنى=tsənna; تسناي=tsənnāy; تسناو=tsənnāw | wachten
zar | {H} | ز و ر | زر=zər; زار=zār; زارت=zārət; زارو=zāru | زور=zūr; زوري=zūri; زورو=zūru | bezoeken
saq | {H} | س و ق | سق=səq; ساق=sāq; ساقت=sāqət; ساقو=sāqu | سوق=sūq; سوقي=sūqi; سوقو=sūqu | rijden, besturen
tah | {H} | ط ي ح | طح=ṭəḥ; طاح=ṭāḥ; طاحت=ṭāḥət; طاحو=ṭāḥu | طيح=ṭīḥ; طيحي=ṭīḥi; طيحو=ṭīḥu | vallen
wsel | {R} | و ص ل | وصل=wṣəl; وصل=wṣəl; وصلات=wəṣlat; وصلو=wəṣlu | وصل=wṣəl; وصلي=wəṣli; وصلو=wəṣlu | aankomen
rkeb | {R} | ر ك ب | ركب=rkəb; ركب=rkəb; ركبات=rəkbat; ركبو=rəkbu | ركب=rkəb; ركبي=rəkbi; ركبو=rəkbu | instappen, opstappen
gles | {R} | ج ل س | گلس=gləs; گلس=gləs; گلسات=gəlsat; گلسو=gəlsu | گلس=gləs; گلسي=gəlsi; گلسو=gəlsu | zitten, gaan zitten
weqef | {R} | و ق ف | وقف=wqəf; وقف=wqəf; وقفات=wəqfat; وقفو=wəqfu | وقف=wqəf; وقفي=wəqfi; وقفو=wəqfu | stoppen, gaan staan
qder | {R} | ق د ر | قدر=qdər; قدر=qdər; قدرات=qədrat; قدرو=qədru | قدر=qdər; قدري=qədri; قدرو=qədru | kunnen
dkhel | {R} | د خ ل | دخل=dxəl; دخل=dxəl; دخلات=dəxlat; دخلو=dəxlu | دخل=dxəl; دخلي=dəxli; دخلو=dəxlu | binnenkomen
safer | {R} | س ف ر | سافر=sāfər; سافر=sāfər; سافرات=sāfrat; سافرو=sāfru | سافر=sāfər; سافري=sāfri; سافرو=sāfru | reizen
tferrej | {D} | ف ر ج | تفرج=tfərrəj; تفرج=tfərrəj; تفرجات=tfərrjat; تفرجو=tfərrju | تفرج=tfərrəj; تفرجي=tfərrji; تفرجو=tfərrju | kijken (tv, film)
sewwel | {D} | س و ل | سول=səwwəl; سول=səwwəl; سولات=səwwlat; سولو=səwwlu | سول=səwwəl; سولي=səwwli; سولو=səwwlu | vragen
sedd | {D} | س د د | سدي=səddi; سد=sədd; سدات=səddat; سدو=səddu | سد=sədd; سدي=səddi; سدو=səddu | dichtdoen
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
