"""Voegt de werkwoorden van jaar 1 periode 2 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
faq | {H} | ف ي ق | فق=fəq; فاق=fāq; فاقت=fāqət; فاقو=fāqu | فيق=fīq; فيقي=fīqi; فيقو=fīqu | wakker worden
fter | {R} | ف ط ر | فطر=fṭər; فطر=fṭər; فطرات=fəṭrat; فطرو=fəṭru | فطر=fṭər; فطري=fəṭri; فطرو=fəṭru | ontbijten
rjee | {R} | ر ج ع | رجع=rjəʿ; رجع=rjəʿ; رجعات=rəjʿat; رجعو=rəjʿu | رجع=rjəʿ; رجعي=rəjʿi; رجعو=rəjʿu | terugkomen
hder | {R} | ه ض ر | هضر=hḍər; هضر=hḍər; هضرات=həḍrat; هضرو=həḍru | هضر=hḍər; هضري=həḍri; هضرو=həḍru | praten
smee | {R} | س م ع | سمع=sməʿ; سمع=sməʿ; سمعات=səmʿat; سمعو=səmʿu | سمع=sməʿ; سمعي=səmʿi; سمعو=səmʿu | horen, luisteren
ghsel | {R} | غ س ل | غسل=ġsəl; غسل=ġsəl; غسلات=ġəslat; غسلو=ġəslu | غسل=ġsəl; غسلي=ġəsli; غسلو=ġəslu | wassen
sken | {R} | س ك ن | سكن=skən; سكن=skən; سكنات=səknat; سكنو=səknu | سكن=skən; سكني=səkni; سكنو=səknu | wonen
dhek | {R} | ض ح ك | ضحك=ḍḥək; ضحك=ḍḥək; ضحكات=ḍəḥkat; ضحكو=ḍəḥku | ضحك=ḍḥək; ضحكي=ḍəḥki; ضحكو=ḍəḥku | lachen
tiyeb | {D} | ط ي ب | طيب=ṭəyyəb; طيب=ṭəyyəb; طيبات=ṭəyybat; طيبو=ṭəyybu | طيب=ṭəyyəb; طيبي=ṭəyybi; طيبو=ṭəyybu | koken
khelles | {D} | خ ل ص | خلص=xəlləṣ; خلص=xəlləṣ; خلصات=xəllṣat; خلصو=xəllṣu | خلص=xəlləṣ; خلصي=xəllṣi; خلصو=xəllṣu | betalen
awen | {R} | ع و ن | عاون=ʿāwən; عاون=ʿāwən; عاونات=ʿāwnat; عاونو=ʿāwnu | عاون=ʿāwən; عاوني=ʿāwni; عاونو=ʿāwnu | helpen
shra | {K} | ش ر ي | شري=šri; شرا=šra; شرات=šrāt; شراو=šrāw | شري=šri; شري=šri; شريو=šriw | kopen
kma | {K} | ك م ي | كمي=kmi; كما=kma; كمات=kmāt; كماو=kmāw | كمي=kmi; كمي=kmi; كميو=kmiw | roken
bgha | {K} | ب غ ي | بغي=bġi; بغا=bġa; بغات=bġāt; بغاو=bġāw | بغي=bġi; بغي=bġi; بغيو=bġiw | willen, houden van | Voor \"ik wil\" gebruik je de verleden vorm: بغيت.
ata | {K} | ع ط ي | عطي=ʿṭi; عطا=ʿṭa; عطات=ʿṭāt; عطاو=ʿṭāw | عطي=ʿṭi; عطي=ʿṭi; عطيو=ʿṭiw | geven
teccha | {K} | ع ش ي | تعشي=tʿəšši; تعشى=tʿəšša; تعشات=tʿəššāt; تعشاو=tʿəššāw | تعشى=tʿəšša; تعشاي=tʿəššāy; تعشاو=tʿəššāw | avondeten
"""
f = ROOT / "werkwoorden.json"
d = json.load(open(f, encoding="utf-8")); have = {v["id"] for v in d["werkwoorden"]}
stam = lambda s, namen: dict(zip(namen, [x.strip().split("=") for x in s.split(";")]))
for r in rows(W):
    if r[0] in have: continue
    v = stam(r[3], ["ik", "hij", "zij", "zij_mv"]); h = stam(r[4], ["enk", "jij_v", "mv"])
    e = {"id": r[0], "ar": v["hij"][0], "tr": v["hij"][1], "nl": r[5], "groep": r[1], "wortel": r[2].split(), "stammen": {"verleden": v, "heden": h}}
    if len(r) > 6: e["notitie"] = r[6]
    d["werkwoorden"].append(e)
with open(f, "w", encoding="utf-8", newline="\n") as o: o.write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print(len(d["werkwoorden"]), "werkwoorden")
