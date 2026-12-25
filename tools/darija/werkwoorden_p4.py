"""Voegt de werkwoorden van jaar 1 periode 4 toe aan content/darija/werkwoorden.json (bestaande id's blijven staan)."""
from dlib import ROOT, json, rows
# id | groep | wortel | verleden ik; hij; zij; zij_mv | heden enk; jij_v; mv | nl | notitie   (elke stam: arabisch=translit; eventueel | gebiedend)
R, H, K, D = "Regelmatig", "Hol (ā in het midden)", "Op een klinker", "Verdubbeld"
W = f"""
tlee | {R} | ط ل ع | طلع=ṭləʿ; طلع=ṭləʿ; طلعات=ṭəlʿat; طلعو=ṭəlʿu | طلع=ṭləʿ; طلعي=ṭəlʿi; طلعو=ṭəlʿu | omhooggaan, instappen
nzel | {R} | ن ز ل | نزل=nzəl; نزل=nzəl; نزلات=nəzlat; نزلو=nəzlu | نزل=nzəl; نزلي=nəzli; نزلو=nəzlu | omlaaggaan, uitstappen
lbes | {R} | ل ب س | لبس=lbəs; لبس=lbəs; لبسات=ləbsat; لبسو=ləbsu | لبس=lbəs; لبسي=ləbsi; لبسو=ləbsu | aantrekken, dragen
hbes | {R} | ح ب س | حبس=ḥbəs; حبس=ḥbəs; حبسات=ḥəbsat; حبسو=ḥəbsu | حبس=ḥbəs; حبسي=ḥəbsi; حبسو=ḥəbsu | stoppen, ophouden
jaweb | {R} | ج و ب | جاوب=jāwəb; جاوب=jāwəb; جاوبات=jāwbat; جاوبو=jāwbu | جاوب=jāwəb; جاوبي=jāwbi; جاوبو=jāwbu | antwoorden
sift | {R} | ص ف ط | صيفط=ṣīfəṭ; صيفط=ṣīfəṭ; صيفطات=ṣīfṭat; صيفطو=ṣīfṭu | صيفط=ṣīfəṭ; صيفطي=ṣīfṭi; صيفطو=ṣīfṭu | sturen
jerreb | {D} | ج ر ب | جرب=jərrəb; جرب=jərrəb; جربات=jərrbat; جربو=jərrbu | جرب=jərrəb; جربي=jərrbi; جربو=jərrbu | proberen, passen
beddel | {D} | ب د ل | بدل=bəddəl; بدل=bəddəl; بدلات=bəddlat; بدلو=bəddlu | بدل=bəddəl; بدلي=bəddli; بدلو=bəddlu | veranderen, wisselen
teellem | {D} | ع ل م | تعلم=tʿəlləm; تعلم=tʿəlləm; تعلمات=tʿəllmat; تعلمو=tʿəllmu | تعلم=tʿəlləm; تعلمي=tʿəllmi; تعلمو=tʿəllmu | leren
eeyyet | {D} | ع ي ط | عيط=ʿəyyəṭ; عيط=ʿəyyəṭ; عيطات=ʿəyyṭat; عيطو=ʿəyyṭu | عيط=ʿəyyəṭ; عيطي=ʿəyyṭi; عيطو=ʿəyyṭu | bellen, roepen
hess | {D} | ح س س | حسي=ḥəssi; حس=ḥəss; حسات=ḥəssat; حسو=ḥəssu | حس=ḥəss; حسي=ḥəssi; حسو=ḥəssu | voelen
hka | {K} | ح ك ي | حكي=ḥki; حكا=ḥka; حكات=ḥkāt; حكاو=ḥkāw | حكي=ḥki; حكي=ḥki; حكيو=ḥkiw | vertellen
khella | {K} | خ ل ي | خلي=xəlli; خلى=xəlla; خلات=xəllāt; خلاو=xəllāw | خلي=xəlli; خلي=xəlli; خليو=xəlliw | laten, achterlaten
werra | {K} | و ر ي | وري=wərri; ورى=wərra; ورات=wərrāt; وراو=wərrāw | وري=wərri; وري=wərri; وريو=wərriw | laten zien
wella | {K} | و ل ي | ولي=wəlli; ولى=wəlla; ولات=wəllāt; ولاو=wəllāw | ولي=wəlli; ولي=wəlli; وليو=wəlliw | worden
bae | {H} | ب ي ع | بع=bəʿ; باع=bāʿ; باعت=bāʿət; باعو=bāʿu | بيع=bīʿ; بيعي=bīʿi; بيعو=bīʿu | verkopen
daz | {H} | د و ز | دز=dəz; داز=dāz; دازت=dāzət; دازو=dāzu | دوز=dūz; دوزي=dūzi; دوزو=dūzu | langskomen, voorbijgaan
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
