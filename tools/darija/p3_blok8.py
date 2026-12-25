"""Darija, jaar 1 periode 3 blok 8: L29 t/m L32 en H08.  Gebruik: py tools/darija/p3_blok8.py (na werkwoorden_p3.py)"""
from dlib import *
tags(da_zwak="Werkwoorden op een klinker en holle werkwoorden", da_lichaam="Lichaam en pijn", da_dokter="Bij de dokter")
V, D, Q, TD, PL = "da-woorden", "da-gesprek", "da-vragen", "da-tijd", "da-plaats"
VT, NV, VR, VE, ZW, LI, DO, HD = "da-verleden", "da-niet-verleden", "da-vroeger", "da-vertellen", "da-zwak", "da-lichaam", "da-dokter", "da-heden"

# ───────────────────────────── L29 ─────────────────────────────
wd = woorden(1, 3, "L29", """
مشيت | mšīt | ik ging;ik ben gegaan | werkwoord
جيت | jīt | ik kwam;ik ben gekomen | werkwoord
خديت | xdīt | ik nam;ik heb genomen;ik pakte | werkwoord
شريت | šrīt | ik kocht;ik heb gekocht | werkwoord
كليت | klīt | ik at;ik heb gegeten | werkwoord
قريت | qrīt | ik las;ik studeerde;ik heb gelezen | werkwoord
بديت | bdīt | ik begon;ik ben begonnen | werkwoord
بقيت | bqīt | ik bleef;ik ben gebleven | werkwoord
عطيت | ʿṭīt | ik gaf;ik heb gegeven | werkwoord
تلاقيت | tlāqīt | ik ontmoette;ik heb afgesproken | werkwoord | Iemand ontmoeten: «تلاقيت مع» (*tlāqīt mʿa*).
مطار | maṭār | vliegveld | zelfstandig naamwoord | | لايروبور
طيارة | ṭəyyāra | vliegtuig | zelfstandig naamwoord
باليزة | bālīza | koffer | zelfstandig naamwoord | | فاليزة
تيكي | tiki | kaartje, ticket | zelfstandig naamwoord | Uit het Frans. | ورقة ديال السفر;بيي
أوطيل | uṭīl | hotel | zelfstandig naamwoord | | فندق;اوطيل
طريق | ṭrīq | weg | zelfstandig naamwoord | «ف الطريق» is *onderweg*. Vrouwelijk.
رحلة | riḥla | reis | zelfstandig naamwoord
صيف | ṣīf | zomer | zelfstandig naamwoord
شهر | šhər | maand | zelfstandig naamwoord
العام اللي فات | l-ʿām lli fāt | vorig jaar | uitdrukking
""")
gr = [
    gram("Ging en kwam: de klinker wordt ī",
        vb("""مشيت للمطار ف الطاكسي. | mšīt l-l-maṭār f ṭ-ṭāksi. | Ik ging met de taxi naar het vliegveld.
فوقاش جيتي؟ | fuqāš jīti? | Wanneer ben je gekomen?
كريم مشا وسلمى جات. | Karīm mša u Salma jāt. | Karim is gegaan en Salma is gekomen."""),
        tekst("Werkwoorden die op een klinker eindigen, wisselen in het verleden van klinker: **-a** bij *hij* en *zij*, **-ī-** bij alle andere personen."),
        tabel(["Wie", "Gaan", "Komen"], [[a[0], a[1], b[1]] for a, b in zip(vtabel("msha", "ana nta huwa hiya hna ntuma huma", "verleden", False), vtabel("ja", "ana nta huwa hiya hna ntuma huma", "verleden", False))], [1, 2]),
        waarom("Dit rijtje ken je al helemaal: het is *bġīt, bġīti, bġa, bġāt, bġīna, bġītu, bġāw*. In les 21 leerde je het als *willen*. Nu blijkt het een patroon voor een hele groep: *gaan, komen, eten, kopen, lezen, nemen, beginnen, blijven, geven, vergeten*."),
        letop("Hoor je een *-ī-* voor de uitgang, dan eindigt het werkwoord op een klinker: *šrī-t* hoort bij *šra* (kopen), maar *šrəb-t* bij *šrəb* (drinken).")),
    gram("Heden en verleden van deze groep",
        vb("""كل نهار كانشري الخبز، ولكن البارح ما شريتوش. | kul nhār kanšri l-xubz, walākin l-bārəḥ ma šrītūš. | Ik koop elke dag brood, maar gisteren niet.
خديت التران مع الستة. | xdīt t-trān mʿa s-sətta. | Ik nam de trein van zes uur."""),
        tabel(["Heden (ik)", "Verleden (ik)", "Verleden (hij)"], [
            ["كانمشي|kanmši", "مشيت|mšīt", "مشا|mša"], ["كانشري|kanšri", "شريت|šrīt", "شرا|šra"], ["كاناكل|kanākul", "كليت|klīt", "كلا|kla"], ["كاناخد|kanāxud", "خديت|xdīt", "خدا|xda"], ["كانقرا|kanqra", "قريت|qrīt", "قرا|qra"], ["كانبدا|kanbda", "بديت|bdīt", "بدا|bda"]], [0, 1, 2]),
        waarom("*Eten* en *nemen* zijn een tweeling: in het heden met een lange *ā* vooraan (*kanākul, kanāxud*), in het verleden kort en op een klinker (*kla, xda*). Leer je er één, dan heb je de andere erbij."),
        letop("*Komen* is in het heden «كانجي» (*kanji*).")),
    gram("Naar, van, met, bij",
        vb("""جيت من المدرسة ومشيت عند جدي. | jīt mən l-mədrāsa u mšīt ʿənd jəddi. | Ik kwam van school en ging naar mijn opa.
تلاقيت مع صاحبي ف المحطة. | tlāqīt mʿa ṣāḥbi f l-məḥəṭṭa. | Ik ontmoette mijn vriend op het station."""),
        tekst("*Naar* een plek is «ل», *naar* een persoon is «عند», *van* is «من». Een vervoermiddel neem je met «ف»: «ف الطيارة» (*met het vliegtuig*)."),
        waarom("Letterlijk zit je **in** het vliegtuig, vandaar «ف». «مع» (*met*) bewaar je voor mensen: je reist *mʿa* je zus, maar *f* de trein.")),
    gram("Gesprek: terug van vakantie",
        vb("""على سلامتك! فوقاش جيتي؟ | ʿla slāmtək! fuqāš jīti? | Welkom terug! Wanneer ben je gekomen?
الله يسلمك. جيت البارح ف الليل. | ḷḷāh ysəlləmk. jīt l-bārəḥ f l-līl. | Dank je. Ik ben gisteravond gekomen.
فين مشيتو؟ | fīn mšītu? | Waar zijn jullie heen gegaan?
مشينا لأگادير وبقينا سيمانة ف واحد الأوطيل. | mšīna l-Agādīr u bqīna sīmāna f wāḥəd l-uṭīl. | We zijn naar Agadir gegaan en een week in een hotel gebleven.
شنو شريتي ليا؟ | šnu šrīti liya? | Wat heb je voor mij gekocht?
شريت ليك هاد الزربية الصغيرة! | šrīt līk had z-zərbiyya ṣ-ṣġīra! | Ik heb dit kleine tapijtje voor je gekocht!"""),
        letop("«على سلامتك» zeg je tegen iemand die terugkomt van een reis of net beter is. Het vaste antwoord is «الله يسلمك».")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "مشيت | ik ging\nجيت | ik kwam\nشريت | ik kocht\nكليت | ik at\nبقيت | ik bleef"),
        ko(V, "مطار | vliegveld\nطيارة | vliegtuig\nباليزة | koffer\nأوطيل | hotel\nشهر | maand"),
        lu(V, "بديت", "Wat hoor je?", ["ik begon", "ik kocht", "ik bleef"], "Je hoorde «بديت» (*bdīt*)."),
        mk(V, "Iemand komt terug van een lange reis. Wat zeg je?", ["على سلامتك", "بصحتك", "الله يشافيك"], "Antwoord: «الله يسلمك».", x="رحلة"),
    ]),
    ("De ī verschijnt", [
        vt(ZW, "Zet «مشا» (gaan) in de verleden tijd:", "msha", "ana nta huwa hiya hna", "*-ī-* bij ik, jij, wij; *-a* bij hij en zij."),
        vt(ZW, "Zet «كلا» (eten) in de verleden tijd:", "kla", "ana huwa ntuma huma", "Bij *zij*: *-āw*."),
        iv(ZW, "ختي ___ من طنجة البارح.", "Mijn zus is gisteren uit Tanger gekomen.", ["جات", "جا", "جيت"], "Zij: *jāt*.", x="جيت"),
        iv(ZW, "حنا ___ السباط ف السوق.", "Wij hebben de schoenen op de markt gekocht.", ["شرينا", "شربنا", "شراو"], "Wij: *šrīna*. «شربنا» is *wij dronken*.", x="شريت"),
        mk(ZW, "Welke vorm betekent \"zij (groep) hebben genomen\"?", ["خداو", "خديتو", "كاياخدو"], "*-āw*: zij.", x="خديت"),
        lu(ZW, "قريتي الكتاب؟", "Wat hoor je?", ["Heb je het boek gelezen?", "Heb ik het boek gelezen?", "Lees je het boek?"], "*qrīti*: jij las."),
    ]),
    ("Onderweg", [
        iv(PL, "مشينا ___ جداتي نهار الحد.", "We zijn zondag naar mijn oma gegaan.", ["عند", "ل", "ف"], "Naar een persoon: «عند».", x="جداتي"),
        iv(PL, "سافرت لبلجيكا ___ الطيارة.", "Ik ben met het vliegtuig naar België gereisd.", ["ف", "مع", "على"], "Vervoermiddel: «ف».", x="طيارة"),
        od(VE, "Vorig jaar gingen we met de auto naar Marokko.", "العام اللي فات مشينا للمغرب ف الطوموبيل.", "Tijd, werkwoord, bestemming, vervoer.", ["مشينا للمغرب ف الطوموبيل العام اللي فات."]),
        od(VE, "Ik nam de koffer en ging naar het station.", "خديت الباليزة ومشيت للمحطة.", "Twee werkwoorden met *-īt*."),
    ]),
    ("Vertalen", [
        an(ZW, "بقينا شهر ف المغرب.", "bqīna šhər f l-məġrib.", ["{we/wij} {bleven/zijn} een maand in marokko{/ gebleven}"], "*bqīna*: wij bleven.", x="بقيت"),
        an(ZW, "علاش ما جيتيش للحفلة؟", "ʿlāš ma jītīš l-l-ḥəfla?", ["waarom ben {je/jij} niet naar het {feest/feestje} gekomen?", "waarom kwam {je/jij} niet naar het {feest/feestje}?"], "*ma jītīš*: je kwam niet.", x="حفلة"),
        na(ZW, "Ik ging naar de markt.", "{/أنا }مشيت {للسوق/ل السوق}", "*mšīt l-s-sūq*.", x="مشيت"),
        na(ZW, "Wij hebben veel gegeten.", "{/حنا }كلينا بزاف", "*klīna bəzzāf*.", x="كليت"),
        na(ZW, "Hij kocht een fiets.", "{/هو }شرا {بيسكليت/بيسكليتة/واحد البيسكليت}", "*šra bisklīt*.", x="شريت"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop over een reis: waar je heen ging, hoe, met wie, hoe lang je bleef, wat je at en wat je kocht.",
        """ف الصيف مشيت لإسبانيا مع راجلي. خدينا الطيارة. | f ṣ-ṣīf mšīt l-isbānya mʿa rājli. xdīna ṭ-ṭəyyāra. | In de zomer ging ik met mijn man naar Spanje. We namen het vliegtuig.
بقينا عشر أيام. كلينا الحوت وشريت جاكيطة. | bqīna ʿəšr iyyām. klīna l-ḥūt u šrīt jākīṭa. | We bleven tien dagen. We aten vis en ik kocht een jas.""",
        ["Ik gebruikte *mšīt* of *mšīna*.", "Ik gebruikte vier andere werkwoorden met *-īt* of *-īna*.", "Ik zei het vervoermiddel met *f*.", "Ik vertelde ook iets over *hij* of *zij* (*mša, jāt, šra*)."],
        "Oefen in de trainer de werkwoorden «مشا», «جا» en «خدا» in de verleden tijd.")]),
]
toets = [
    ko(V, "عطيت | ik gaf\nتيكي | kaartje\nطريق | weg\nصيف | zomer\nرحلة | reis"),
    mk(V, "Wat betekent «العام اللي فات»?", ["vorig jaar", "vorige week", "volgend jaar"], "*Het jaar dat voorbijging*.", x="العام اللي فات"),
    mk(ZW, "Welke vorm is \"hij ging\"?", ["مشا", "مشيت", "كايمشي"], "*mša*.", x="مشيت"),
    mk(ZW, "Wat is het verschil tussen «شربت» en «شريت»?", ["*ik dronk* en *ik kocht*", "*ik kocht* en *ik dronk*", "Er is geen verschil."], "Luister naar de *-ī-*: *šrīt* hoort bij *šra*, kopen.", x="شريت"),
    mk(ZW, "Welke vorm is \"jullie begonnen\"?", ["بديتو", "بداو", "بديتي"], "*-ītu*.", x="بديت"),
    lu(ZW, "جاو معطلين", "Wat hoor je?", ["Zij kwamen laat.", "Hij kwam laat.", "Wij kwamen laat."], "*jāw*: zij kwamen."),
    lu(ZW, "خدات الباليزة ومشات", "Wat hoor je?", ["Zij pakte de koffer en ging.", "Hij pakte de koffer en ging.", "Ik pakte de koffer en ging."], "*-āt*: zij."),
    iv(ZW, "الولاد ___ التفاح كامل.", "De kinderen hebben alle appels opgegeten.", ["كلاو", "كلا", "كلينا"], "Zij (groep): *klāw*.", x="كليت"),
    vt(ZW, "Zet «شرا» (kopen) in de verleden tijd:", "shra", "ana hiya hna huma", "*šrīt, šrāt, šrīna, šrāw*."),
    vt(ZW, "Maak ontkennend: «جا» (komen)", "ja", "ana huwa huma", "*ma jītš, ma jāš, ma jāwš*.", niet=True),
    od(VE, "Gisteren sprak ik af met mijn zus in het café.", "البارح تلاقيت مع ختي ف القهوة.", "*Afspreken met*: «تلاقى مع».", ["تلاقيت مع ختي ف القهوة البارح.", "تلاقيت البارح مع ختي ف القهوة."]),
    an(ZW, "عطيت التيكي لمي.", "ʿṭīt t-tiki l-mmi.", ["ik {gaf/heb} {het kaartje/het ticket} aan mijn moeder{/ gegeven}", "ik {gaf/heb} mijn moeder {het kaartje/het ticket}{/ gegeven}"], "«ل» + persoon: *aan*.", x="عطيت"),
    na(ZW, "Wanneer ben je gekomen?", "{فوقاش/وقتاش/إمتى} جيتي", "*fuqāš jīti?*", x="جيت"),
]
les(1, 3, "L29", "Gaan en komen", "Vertellen waar je heen ging", ["vertellen waar ik heen ging en met wie.", "de verleden tijd maken van werkwoorden op een klinker.", "over een reis vertellen."], wd, gr, oef, toets)

# ───────────────────────────── L30 ─────────────────────────────
wd = woorden(1, 3, "L30", """
شفت | šəft | ik zag;ik heb gezien | werkwoord
قلت | qəlt | ik zei;ik heb gezegd | werkwoord
جبت | jəbt | ik bracht mee;ik heb meegebracht;ik haalde | werkwoord
درت | dərt | ik deed;ik heb gedaan;ik maakte | werkwoord
فقت | fəqt | ik werd wakker;ik ben wakker geworden | werkwoord
نضت | nəḍt | ik stond op;ik ben opgestaan | werkwoord
طحت | ṭəḥt | ik viel;ik ben gevallen | werkwoord
سقت | səqt | ik reed;ik heb gereden | werkwoord | Zelf een auto besturen.
سولت | səwwəlt | ik vroeg;ik heb gevraagd | werkwoord
جاوبت | jāwəbt | ik antwoordde;ik heb geantwoord | werkwoord
عيطت | ʿəyyəṭt | ik riep;ik belde;ik heb gebeld | werkwoord | Iemand bellen: «عيطت ل» (*ʿəyyəṭt l*).
واحد النهار | wāḥəd n-nhār | op een dag | uitdrukking | Zo begint een verhaal.
ساعتها | sāʿətha | toen, op dat moment | bijwoord | | ساعتها;ديك الساعة
ف اللخر | f l-ləxxər | op het eind, uiteindelijk | uitdrukking | | فالأخير;ف الأخير;فاللخر
بوليس | būlīs | politie | zelfstandig naamwoord
كسيدة | ksīda | ongeluk (in het verkeer) | zelfstandig naamwoord | Uit het Frans (*accident*).
شفار | šəffār | dief | zelfstandig naamwoord
صوت | ṣūt | geluid, stem | zelfstandig naamwoord
غريب | ġrīb | vreemd | bijvoeglijk naamwoord
هرب | hrəb | hij vluchtte, hij rende weg | werkwoord
""")
gr = [
    gram("Zag en zei: de ā wordt kort",
        vb("""شفت كريم ف المحطة. | šəft Karīm f l-məḥəṭṭa. | Ik zag Karim op het station.
شنو قالت ليك؟ | šnu qālət līk? | Wat zei ze tegen je?
جبنا الخبز والحليب. | jəbna l-xubz u l-ḥlīb. | We hebben brood en melk meegebracht."""),
        tekst("Werkwoorden met een lange **ā** in het midden heten *hol*. In het verleden houden *hij* en *zij* die lange klinker. Bij *ik, jij, wij* en *jullie* wordt hij kort:"),
        tabel(["Wie", "Zien", "Zeggen"], [[a[0], a[1], b[1]] for a, b in zip(vtabel("shaf", "ana nta huwa hiya hna ntuma huma", "verleden", False), vtabel("qal", "ana nta huwa hiya hna ntuma huma", "verleden", False))], [1, 2]),
        waarom("Zeg maar eens snel *šāft*: een lange klinker met twee medeklinkers erachter struikelt. Daarom krimpt hij: *šəft*. Bij *šāf* en *šāfu* staat er maar één medeklinker achter, dus daar mag hij lang blijven. De uitgang bepaalt dus de klinker."),
        letop("*Zij* (één vrouw) krijgt hier **-ət**: *šāfət, qālət*. Schrijf je «شافت», dan zit je goed.")),
    gram("Drie tijden van een hol werkwoord",
        tabel(["Heden (ik)", "Verleden (ik)", "Verleden (hij)"], [
            ["كانشوف|kanšūf", "شفت|šəft", "شاف|šāf"], ["كانقول|kanqūl", "قلت|qəlt", "قال|qāl"], ["كاننوض|kannūḍ", "نضت|nəḍt", "ناض|nāḍ"], ["كانسوق|kansūq", "سقت|səqt", "ساق|sāq"], ["كانجيب|kanjīb", "جبت|jəbt", "جاب|jāb"], ["كاندير|kandīr", "درت|dərt", "دار|dār"], ["كانطيح|kanṭīḥ", "طحت|ṭəḥt", "طاح|ṭāḥ"]], [0, 1, 2]),
        vb("""نضت مع السبعة ودرت القهوة. | nəḍt mʿa s-səbʿa u dərt l-qəhwa. | Ik stond om zeven uur op en zette koffie.
الولد طاح من البيسكليت. | l-wəld ṭāḥ mən l-bisklīt. | De jongen viel van de fiets."""),
        waarom("In het heden hoor je *ū* of *ī*, in het verleden altijd *ā* of niets. Het midden van deze werkwoorden is een zwakke plek die steeds van kleur verschiet; de medeklinkers eromheen (*š-f, q-l, j-b*) blijven staan. Luister dus naar de medeklinkers.")),
    gram("Wat zei je tegen wie? līk, liya, lih",
        vb("""قلت ليه: أجي! | qəlt lih: āji! | Ik zei tegen hem: kom!
سولتها، ولكن ما جاوباتش. | səwwəltha, walākin ma jāwbatš. | Ik vroeg het haar, maar ze antwoordde niet."""),
        tabel(["Darija", "Nederlands", "Darija", "Nederlands"], [
            ["ليا|liya", "(aan) mij", "لينا|līna", "(aan) ons"], ["ليك|līk", "(aan) jou", "ليكم|līkum", "(aan) jullie"], ["ليه|lih", "(aan) hem", "ليهم|līhum", "(aan) hen"], ["ليها|līha", "(aan) haar", "", ""]], [0, 2]),
        tekst("*Tegen* of *aan* iemand is «ل» met de uitgangen van «عندي». Je kent al «سمح ليا» en «جيب ليا»."),
        waarom("Weer dezelfde uitgangen: *-k, -h, -ha, -na, -kum, -hum*. Ze werken bij bezit (*dyālək*), bij hebben (*ʿəndək*) en nu bij *aan* (*līk*). Eén rijtje, drie toepassingen.")),
    gram("Gesprek: wat is er gebeurd?",
        vb("""شنو وقع البارح ف الزنقة؟ | šnu wqəʿ l-bārəḥ f z-zənqa? | Wat is er gisteren op straat gebeurd?
كنت ف الدار وسمعت واحد الصوت غريب. | kunt f d-dār u sməʿt wāḥəd ṣ-ṣūt ġrīb. | Ik was thuis en hoorde een vreemd geluid.
وشنو درتي؟ | u šnu dərti? | En wat deed je?
خرجت وشفت واحد الشفار حدا الطوموبيل ديالك! | xrəjt u šəft wāḥəd š-šəffār ḥda ṭ-ṭumubīl dyālək! | Ik ging naar buiten en zag een dief naast jouw auto!
أويلي! وساعتها؟ | awili! u sāʿətha? | O nee! En toen?
عيطت للبوليس. هرب، ولكن ف اللخر شدوه. | ʿəyyəṭt l-l-būlīs. hrəb, walākin f l-ləxxər šəddūh. | Ik belde de politie. Hij vluchtte, maar uiteindelijk hebben ze hem gepakt."""),
        letop("«شدوه» (*šəddūh*) is *ze pakten hem*: *šədd* (vastpakken) + *-u* + *-h* (hem).")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "شفت | ik zag\nقلت | ik zei\nدرت | ik deed\nطحت | ik viel\nسولت | ik vroeg"),
        ko(V, "بوليس | politie\nشفار | dief\nكسيدة | ongeluk\nصوت | geluid\nغريب | vreemd"),
        lu(V, "واحد النهار", "Wat hoor je?", ["op een dag", "elke dag", "vandaag"], "Zo begint een verhaal."),
        mk(V, "Wat is het tegenovergestelde van «سولت»?", ["جاوبت", "عيطت", "سقت"], "Vragen en antwoorden.", x="جاوبت"),
    ]),
    ("Lang of kort?", [
        vt(ZW, "Zet «شاف» (zien) in de verleden tijd:", "shaf", "ana nta huwa hiya hna", "Kort voor *-t, -ti, -na*; lang bij hij en zij."),
        vt(ZW, "Zet «قال» (zeggen) in de verleden tijd:", "qal", "ana huwa ntuma huma", "*qəlt, qāl, qəltu, qālu*."),
        iv(ZW, "با ___ بكري هاد الصباح.", "Mijn vader is vanochtend vroeg wakker geworden.", ["فاق", "فقت", "كايفيق"], "Hij: lange ā.", x="فقت"),
        iv(ZW, "شنو ___ نتوما ف العطلة؟", "Wat hebben jullie in de vakantie gedaan?", ["درتو", "دارو", "درتي"], "Jullie: *dərtu*.", x="درت"),
        mk(ZW, "Welke vorm is \"zij bracht mee\"?", ["جابت", "جبت", "جات"], "*jābət*. «جات» is *zij kwam*.", x="جبت"),
        lu(ZW, "طاحت من الدروج", "Wat hoor je?", ["Zij viel van de trap.", "Ik viel van de trap.", "Hij viel van de trap."], "*ṭāḥət*: zij viel."),
    ]),
    ("Een gebeurtenis", [
        iv(VE, "سولت الراجل، ولكن هو ما ___.", "Ik vroeg het de man, maar hij antwoordde niet.", ["جاوبش", "جاوبت", "كايجاوب"], "Hij: geen uitgang, wel *-š*.", x="جاوبت"),
        iv(VE, "شفت كريم وقلت ___: لاباس؟", "Ik zag Karim en zei tegen hem: alles goed?", ["ليه", "ليك", "ليكم"], "*Tegen hem*: «ليه».", x="قلت"),
        od(VE, "Op een dag zag ik een vreemde man voor de deur.", "واحد النهار شفت واحد الراجل غريب قدام الباب.", "*Een man*: «واحد الراجل»."),
        od(VE, "Uiteindelijk belde mijn zus de politie.", "ف اللخر ختي عيطات للبوليس.", "Bellen naar: «عيط ل».", ["ف اللخر عيطات ختي للبوليس."]),
    ]),
    ("Vertalen", [
        an(ZW, "شنو قلتي ليها؟", "šnu qəlti līha?", ["wat zei {je/jij} tegen haar?", "wat heb {je/jij} {tegen haar/haar} gezegd?", "wat heb {je/jij} gezegd tegen haar?"], "«ليها»: tegen haar.", x="قلت"),
        an(VE, "كانت كسيدة، ولكن حتى واحد ما مات.", "kānət ksīda, walākin ḥtta wāḥəd ma māt.", ["er was een ongeluk{,/} maar {niemand is overleden/niemand is doodgegaan/niemand ging dood/er is niemand overleden/niemand overleed/niemand stierf}"], "«مات» (*māt*) is *hij is overleden*; ook een hol werkwoord.", x="كسيدة"),
        na(ZW, "Ik heb jouw broer gezien.", "{/أنا }شفت خوك", "*šəft xūk*.", x="شفت"),
        na(ZW, "Hij zei: nee.", "{/هو }قال لا", "*qāl: la*.", x="قلت"),
        na(ZW, "Wat heb je gedaan?", "{شنو/آشنو} درتي", "*šnu dərti?*", x="درت"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop een spannende of grappige gebeurtenis, echt of verzonnen. Gebruik een begin, een midden en een eind, en zeg wat mensen tegen elkaar zeiden.",
        """واحد النهار كنت ف السوق وشفت واحد القط كبير. | wāḥəd n-nhār kunt f s-sūq u šəft wāḥəd l-qəṭṭ kbīr. | Op een dag was ik op de markt en zag ik een grote kat.
خدا الحوت وهرب! مول الحانوت قال: شفار! ساعتها ضحكنا كاملين. | xda l-ḥūt u hrəb! mūl l-ḥānūt qāl: šəffār! sāʿətha ḍḥəkna kāmlīn. | Hij pakte de vis en rende weg! De winkelier zei: dief! Toen lachten we allemaal.""",
        ["Ik begon met *wāḥəd n-nhār*.", "Ik gebruikte *šəft*, *qəlt/qāl* en *dərt/dār*.", "Ik gebruikte *sāʿətha* en *f l-ləxxər*.", "Ik zei wat iemand zei, met *liya, lih* of *līha*."],
        "Vertel het verhaal eerst in de *ik*-vorm en daarna nog eens over iemand anders. Let op lang en kort.")]),
]
toets = [
    ko(V, "نضت | ik stond op\nسقت | ik reed\nعيطت | ik belde\nهرب | hij vluchtte"),
    mk(V, "Wat betekent «ف اللخر»?", ["uiteindelijk", "op een dag", "vorige week"], "*f l-ləxxər*: op het eind.", x="ف اللخر"),
    mk(ZW, "Welke vorm is \"ik zag\"?", ["شفت", "شاف", "كانشوف"], "Kort: *šəft*.", x="شفت"),
    mk(ZW, "Waarom is het *šəft* en niet *šāft*?", ["omdat er twee medeklinkers achter elkaar komen", "omdat het een vraag is", "omdat het vrouwelijk is"], "De uitgang *-t* maakt de klinker kort."),
    mk(ZW, "Welke vorm is \"zij (groep) deden\"?", ["دارو", "درتو", "كايديرو"], "*dāru*: lang.", x="درت"),
    lu(ZW, "شنو شفتي؟", "Wat hoor je?", ["Wat heb je gezien?", "Wat heb je gezegd?", "Wat zie je?"], "*šəfti*: jij zag."),
    lu(VE, "ساعتها سمعنا واحد الصوت", "Wat hoor je?", ["Toen hoorden we een geluid.", "Toen hoorden ze een geluid.", "Daarna zagen we een geluid."], "*sāʿətha sməʿna*."),
    iv(ZW, "حنا ___ الماكلة للحفلة.", "Wij hebben het eten naar het feest gebracht.", ["جبنا", "جابو", "جينا"], "*jəbna*. «جينا» is *wij kwamen*.", x="جبت"),
    vt(ZW, "Zet «ناض» (opstaan) in de verleden tijd:", "nad", "ana nta huwa huma", "*nəḍt, nəḍti, nāḍ, nāḍu*."),
    vt(ZW, "Maak ontkennend: «شاف» (zien)", "shaf", "ana hiya hna", "*ma šəftš, ma šāfətš, ma šəfnāš*.", niet=True),
    od(VE, "Mijn moeder zei tegen mij: eet!", "مي قالت ليا: كول!", "*Tegen mij*: «ليا».", ["قالت ليا مي: كول!"]),
    an(VE, "سولنا البوليس على الطريق.", "səwwəlna l-būlīs ʿla ṭ-ṭrīq.", ["{we/wij} vroegen de politie naar de weg", "{we/wij} vroegen de politie de weg", "{we/wij} {vroegen de weg aan de politie/hebben de politie de weg gevraagd/hebben de politie naar de weg gevraagd/hebben de weg aan de politie gevraagd}"], "*Vragen naar*: «سول على».", x="سولت"),
    na(ZW, "Ik ben gevallen.", "{/أنا }طحت", "*ṭəḥt*.", x="طحت"),
]
les(1, 3, "L30", "Zien en zeggen", "Een gebeurtenis navertellen", ["een gebeurtenis navertellen.", "de verleden tijd maken van holle werkwoorden zoals *šāf* en *qāl*.", "zeggen wat iemand tegen mij zei."], wd, gr, oef, toets)

# ───────────────────────────── L31 ─────────────────────────────
wd = woorden(1, 3, "L31", """
راس | rās | hoofd | zelfstandig naamwoord
وجه | wjəh | gezicht | zelfstandig naamwoord
عين | ʿīn | oog | zelfstandig naamwoord | Vrouwelijk. Meer: «عينين».
ودن | wdən | oor | zelfstandig naamwoord | Vrouwelijk. Meer: «ودنين» (*wədnīn*).
نيف | nīf | neus | zelfstandig naamwoord
فم | fəmm | mond | zelfstandig naamwoord
سنان | snān | tanden | zelfstandig naamwoord (meervoud)
لسان | lsān | tong | zelfstandig naamwoord
عنق | ʿənq | nek, hals | zelfstandig naamwoord
كتف | ktəf | schouder | zelfstandig naamwoord
ضهر | ḍhər | rug | zelfstandig naamwoord | | ظهر
صدر | ṣdər | borst | zelfstandig naamwoord
كرش | kərš | buik | zelfstandig naamwoord | Vrouwelijk.
قلب | qəlb | hart | zelfstandig naamwoord
يد | yədd | hand | zelfstandig naamwoord | Vrouwelijk.
يدين | yəddīn | handen | zelfstandig naamwoord (meervoud)
دراع | drāʿ | arm | zelfstandig naamwoord | | ذراع
صبع | ṣbəʿ | vinger | zelfstandig naamwoord
رجل | rjəl | been, voet | zelfstandig naamwoord | Vrouwelijk. Het Darija maakt meestal geen verschil tussen been en voet.
رجلين | rəjlīn | benen, voeten | zelfstandig naamwoord (meervoud)
ركبة | rəkba | knie | zelfstandig naamwoord
دم | dəmm | bloed | zelfstandig naamwoord
كايضرني | kayḍərrni | het doet me pijn (mannelijk ding) | werkwoord
كاتضرني | katḍərrni | het doet me pijn (vrouwelijk ding) | werkwoord
حريق الراس | ḥrīq r-rās | hoofdpijn | uitdrukking | «فيا حريق الراس» (*fiya ḥrīq r-rās*): ik heb hoofdpijn.
""")
gr = [
    gram("Mijn hoofd, jouw hand: de uitgang direct eraan",
        vb("""راسي كبير بحال با! | rāsi kbīr b-ḥāl ba! | Mijn hoofd is groot, net als dat van mijn vader!
عطيني يدك. | ʿṭīni yəddək. | Geef me je hand.
كريم غسل وجهو. | Karīm ġsəl wəjhu. | Karim waste zijn gezicht."""),
        tekst("Lichaamsdelen krijgen net als familie de uitgang **direct**, zonder «ديال»:"),
        tabel(["Wie", "Hoofd", "Hand"], [
            ["mijn", "راسي|rāsi", "يدي|yəddi"], ["jouw", "راسك|rāsək", "يدك|yəddək"], ["zijn", "راسو|rāsu", "يدو|yəddu"], ["haar", "راسها|rāsha", "يدها|yəddha"], ["ons", "راسنا|rāsna", "يدنا|yəddna"]], [1, 2]),
        waarom("In les 13 leerde je: spullen krijgen *dyāl*, want die kun je weggeven. Familie en je lichaam horen altijd bij je, dus die zitten letterlijk aan je vast. De grammatica volgt de werkelijkheid."),
        letop("Bij korte woorden springt de ə weer: *wjəh → wəjhi, ḍhər → ḍəhri, ktəf → kətfi, rjəl → rəjli*.")),
    gram("Het doet pijn: kayḍərrni",
        vb("""كايضرني راسي. | kayḍərrni rāsi. | Ik heb pijn aan mijn hoofd.
كاتضرني كرشي. | katḍərrni kərši. | Ik heb pijn in mijn buik.
كايضروني سناني. | kayḍərrūni snāni. | Mijn tanden doen pijn."""),
        tekst("Je zegt *mijn hoofd doet mij pijn*. Het lichaamsdeel is wie het doet: mannelijk **kay-**, vrouwelijk **kat-**, meer dan één **kay-…-u-**. Achteraan staat wie de pijn voelt: *-ni, -k, -u, -ha*."),
        waarom("Het is dezelfde bouw als «كايعجبني» (*het bevalt mij*). Daar deed het eten iets met jou, hier doet je hoofd dat. Eén constructie, twee heel verschillende gevoelens."),
        letop("Lichaamsdelen die je in **tweetallen** hebt, zijn vrouwelijk: *ʿīn, wdən, yədd, rjəl, rəkba*. Ook «كرش» is vrouwelijk. *Rās, nīf, ḍhər* en *qəlb* zijn mannelijk.")),
    gram("Twee handen, twee ogen",
        tabel(["Eén", "Twee of meer", "Mijn …"], [
            ["عين|ʿīn", "عينين|ʿīnīn", "عيني|ʿīni"], ["يد|yədd", "يدين|yəddīn", "يدي|yəddi"], ["رجل|rjəl", "رجلين|rəjlīn", "رجلي|rəjli"], ["ودن|wdən", "ودنين|wədnīn", "ودني|wədni"]], [0, 1, 2]),
        vb("""غسلي يديك! | ġəsli yəddīk! | Was je handen! (tegen een vrouw)
كايضروني رجليا. | kayḍərrūni rəjliyya. | Mijn voeten doen pijn."""),
        tekst("Het meervoud eindigt op **-īn**. Krijgt het een bezitter, dan valt de *n* weg: *yəddīn → yəddīk* (jouw handen), *ʿīnīn → ʿīnīha* (haar ogen)."),
        waarom("Die *-īn* is een overblijfsel van een oude **tweevoudsvorm**: niet *handen*, maar *twee handen*. In het Darija leeft hij alleen voort bij het lichaam en bij tijd, zoals «يومين» (*twee dagen*)."),
        letop("*Mijn handen* is «يديا» (*yəddiyya*) en *mijn benen* «رجليا» (*rəjliyya*).")),
    gram("Gesprek: gevallen",
        vb("""مالك؟ علاش كاتبكي؟ | mālək? ʿlāš katbki? | Wat is er? Waarom huil je?
طحت من البيسكليت. كاتضرني ركبتي. | ṭəḥt mən l-bisklīt. katḍərrni rkəbti. | Ik ben van de fiets gevallen. Mijn knie doet pijn.
وريني. آه، كاين شوية د الدم. | wərrīni. āh, kāyn šwiyya d d-dəmm. | Laat eens zien. O, er zit een beetje bloed.
ويدي حتى هي كاتضرني. | u yəddi ḥtta hiya katḍərrni. | En mijn hand doet ook pijn.
واش كايضرك راسك؟ | wāš kayḍərrək rāsək? | Heb je pijn aan je hoofd?
لا، راسي لاباس. | la, rāsi lābās. | Nee, mijn hoofd is in orde.
الحمد لله. أجي، غادي نغسلوها. | l-ḥəmdu li-llāh. āji, ġādi nġəslūha. | Gelukkig. Kom, we gaan hem wassen."""),
        letop("«وريني» (*wərrīni*) is *laat me zien*. Een handige zin, ook in de winkel.")),
]
oef = [
    ("Lichaamsdelen", [
        ko(LI, "راس | hoofd\nنيف | neus\nفم | mond\nودن | oor\nسنان | tanden"),
        ko(LI, "كرش | buik\nضهر | rug\nكتف | schouder\nركبة | knie\nصبع | vinger"),
        lu(LI, "قلب", "Wat hoor je?", ["hart", "hoofd", "hond"], "Je hoorde «قلب» (*qəlb*). Hond is *kəlb*: luister naar de diepe q."),
        mk(LI, "Waarmee eet je?", ["بالفم", "بالودن", "بالركبة"], "*b-l-fəmm*: met de mond.", x="فم"),
        lu(LI, "يدين", "Wat hoor je?", ["handen", "hand", "benen"], "*-īn*: twee."),
    ]),
    ("Mijn en jouw", [
        vv(LI, "Zet de uitgang eraan:", [("mijn hoofd", "راسي", "rāsi"), ("jouw buik", "كرشك", "kəršək"), ("zijn neus", "نيفو", "nīfu"), ("haar hart", "قلبها", "qəlbha")], "*-i, -ək, -u, -ha*, zonder «ديال»."),
        iv(LI, "غسل ___ قبل الماكلة!", "Was je handen voor het eten! (tegen een man)", ["يديك", "يدين", "يدو"], "*yəddīn* + *-k*: de *n* valt weg.", x="يدين"),
        mk(LI, "Hoe zeg je \"mijn rug\"?", ["ضهري", "الضهر ديالي", "ضهرو"], "Lichaamsdelen: direct eraan.", x="ضهر"),
    ]),
    ("Waar doet het pijn?", [
        iv(LI, "___ كرشي.", "Mijn buik doet pijn.", ["كاتضرني", "كايضرني", "كايضروني"], "«كرش» is vrouwelijk.", x="كاتضرني"),
        iv(LI, "___ راسي.", "Mijn hoofd doet pijn.", ["كايضرني", "كاتضرني", "فيا"], "«راس» is mannelijk.", x="كايضرني"),
        mk(LI, "Hoe vraag je of iemand pijn aan zijn hoofd heeft?", ["واش كايضرك راسك؟", "واش كايضرني راسي؟", "واش عندك راس؟"], "*Doet jou pijn*: *-ək*.", x="راس"),
        od(LI, "Mijn oma heeft pijn aan haar knie.", "جداتي كاتضرها ركبتها.", "*Doet haar pijn*: *-ha*."),
        od(LI, "Gisteren deed mijn rug pijn.", "البارح كان كايضرني ضهري.", "*Kān* + heden: het deed (een tijd) pijn.", ["كان كايضرني ضهري البارح."]),
        lu(LI, "كاتضرني عيني", "Wat doet pijn?", ["het oog", "het oor", "de nek"], "*ʿīni*: mijn oog."),
    ]),
    ("Vertalen", [
        an(LI, "فيا حريق الراس من البارح.", "fiya ḥrīq r-rās mən l-bārəḥ.", ["ik heb {/al }{sinds gisteren hoofdpijn/hoofdpijn sinds gisteren}", "ik heb al sinds gisteren hoofdpijn"], "«من البارح» is *sinds gisteren*.", x="حريق الراس"),
        an(LI, "الولد طاح وكاتضرو يدو.", "l-wəld ṭāḥ u katḍərru yəddu.", ["de jongen {viel/is gevallen} en {zijn hand doet pijn/heeft pijn aan zijn hand}"], "*katḍərru*: het doet hem pijn.", x="يد"),
        na(LI, "Mijn hoofd doet pijn.", ["كايضرني راسي", "راسي كايضرني"], "*kayḍərrni rāsi*.", x="راس"),
        na(LI, "Mijn been doet pijn.", ["كاتضرني رجلي", "رجلي كاتضرني"], "«رجل» is vrouwelijk: *kat-*.", x="رجل"),
        na(LI, "jouw hart", "قلبك", "*qəlbək*.", x="قلب"),
    ]),
    ("Zelf spreken", [spreek(LI, "Wijs je eigen lichaam van boven naar beneden aan en noem hardop twaalf delen met *mijn*. Speel daarna een gesprek: iemand is gevallen, jij vraagt waar het pijn doet.",
        """راسي، عيني، نيفي، فمي، عنقي، كتفي… | rāsi, ʿīni, nīfi, fəmmi, ʿənqi, kətfi… | Mijn hoofd, mijn oog, mijn neus, mijn mond, mijn nek, mijn schouder…
مالك؟ فين كايضرك؟ — كاتضرني رجلي. | mālək? fīn kayḍərrək? — katḍərrni rəjli. | Wat is er? Waar doet het pijn? — Mijn been doet pijn.""",
        ["Ik noemde twaalf lichaamsdelen met een uitgang.", "Ik gebruikte *kayḍərrni* en *katḍərrni* bij het juiste woord.", "Ik vroeg *fīn kayḍərrək?*", "Ik gebruikte *-ək* voor *jouw*."],
        "Doe dit een week lang elke ochtend voor de spiegel.")]),
]
toets = [
    ko(LI, "وجه | gezicht\nلسان | tong\nصدر | borst\nدراع | arm\nدم | bloed"),
    mk(LI, "Wat betekent «عنق»?", ["nek", "neus", "schouder"], "*ʿənq*.", x="عنق"),
    mk(LI, "Hoe zeg je \"haar gezicht\"?", ["وجهها", "وجهو", "الوجه ديالك"], "*wjəh* + *-ha*.", x="وجه"),
    mk(LI, "Waarom krijgt «راس» geen «ديال»?", ["omdat het vast bij je lichaam hoort", "omdat het mannelijk is", "omdat het een kort woord is"], "Lichaam en familie krijgen de uitgang direct."),
    mk(LI, "Welk lichaamsdeel is vrouwelijk?", ["يد", "راس", "نيف"], "Wat je in tweetallen hebt, is vrouwelijk.", x="يد"),
    lu(LI, "كايضرني ضهري", "Wat hoor je?", ["Mijn rug doet pijn.", "Mijn hoofd doet pijn.", "Zijn rug doet pijn."], "*ḍəhri*: mijn rug."),
    lu(LI, "رجلين", "Wat hoor je?", ["benen", "been", "handen"], "*rəjlīn*."),
    iv(LI, "كريم ___ كرشو.", "Karim heeft pijn in zijn buik.", ["كاتضرو", "كاتضرني", "كايضرها"], "Buik is vrouwelijk (*kat-*), hem (*-u*).", x="كرش"),
    vv(LI, "Zet de uitgang eraan:", [("mijn mond", "فمي", "fəmmi"), ("jouw hand", "يدك", "yəddək"), ("haar hoofd", "راسها", "rāsha")], "*-i, -ək, -ha*."),
    od(LI, "Hij viel en zijn knie doet pijn.", "طاح وكاتضرو ركبتو.", "*katḍərru*: het doet hem pijn."),
    an(LI, "واش كاتضرك ودنك؟", "wāš katḍərrək wədnək?", ["doet {je/jouw} oor pijn?", "heb {je/jij} {pijn aan je oor/oorpijn/pijn in je oor}?"], "*-ək*: jou, jouw.", x="ودن"),
    na(LI, "Mijn buik doet pijn.", ["كاتضرني كرشي", "كرشي كاتضرني"], "*katḍərrni kərši*.", x="كرش"),
    na(LI, "Ik heb hoofdpijn.", ["فيا {حريق الراس/الراس/حريق راس}", "كايضرني راسي", "راسي كايضرني", "عندي حريق الراس"], "*fiya ḥrīq r-rās*.", x="حريق الراس"),
]
les(1, 3, "L31", "Het lichaam", "Zeggen waar het pijn doet", ["de delen van het lichaam noemen.", "zeggen waar het pijn doet.", "vragen waar iemand pijn heeft."], wd, gr, oef, toets)

# ───────────────────────────── L32 ─────────────────────────────
wd = woorden(1, 3, "L32", """
فيا السخانة | fiya s-sxāna | ik heb koorts | uitdrukking
فيا الرواح | fiya r-rwāḥ | ik ben verkouden | uitdrukking
كحة | kəḥḥa | hoest | zelfstandig naamwoord | «فيا الكحة» (*fiya l-kəḥḥa*): ik hoest.
دوخة | dūxa | duizeligheid | zelfstandig naamwoord | «فيا الدوخة» (*fiya d-dūxa*): ik ben duizelig.
حساسية | ḥəssāsiyya | allergie | zelfstandig naamwoord
كانحس | kanḥəss | ik voel;ik voel me | werkwoord | «كانحس براسي عيان» (*kanḥəss b-rāsi ʿəyyān*): ik voel me moe.
خاصني | xəṣṣni | ik moet;ik heb nodig | werkwoord
خاصك | xəṣṣək | je moet;je hebt nodig | werkwoord
دوا | dwa | medicijn | zelfstandig naamwoord | | الدواء
كينة | kīna | pil, tablet | zelfstandig naamwoord | | فانيد;كاشي
سيرو | sīru | siroop, hoestdrank | zelfstandig naamwoord
ليبرة | lībra | prik, injectie;naald | zelfstandig naamwoord | | إبرة;شوكة
سبيطار | sbīṭār | ziekenhuis | zelfstandig naamwoord
كابيني | kābīni | praktijk (van een dokter) | zelfstandig naamwoord | Uit het Frans (*cabinet*). | عيادة
فرملية | fərməliyya | verpleegster | zelfstandig naamwoord | Een man: «فرملي» (*fərməli*).
من فوقاش | mən fuqāš | sinds wanneer | vraagwoord | | من إمتى
قبل الماكلة | qbəl l-mākla | voor het eten | uitdrukking
بعد | bəʿd | na | voorzetsel | Ook: «من بعد» (*mən bəʿd*).
نرتاح | nərtāḥ | ik rust uit, uitrusten | werkwoord | Kale vorm, na «خاصني». Familie van «مرتاح».
حسن | ḥsən | beter | bijvoeglijk naamwoord | | أحسن
ما تخافش | ma txāfš | wees niet bang | uitdrukking | Tegen een vrouw: «ما تخافيش» (*ma txāfīš*).
الله يجيب الشفا | ḷḷāh yjīb š-šfa | moge God genezing brengen | uitdrukking | Zegt de apotheker of dokter bij het afscheid. Antwoord: «آمين» (*āmīn*). | الله يجيب الشفاء
""")
gr = [
    gram("Ik heb last van: fiya",
        vb("""فيا السخانة والكحة. | fiya s-sxāna u l-kəḥḥa. | Ik heb koorts en ik hoest.
ولدي فيه الرواح. | wəldi fih r-rwāḥ. | Mijn zoon is verkouden.
شنو فيك؟ | šnu fīk? | Wat heb je?"""),
        tekst("Je kent «فيا الجوع» (*ik heb honger*). Zo zeg je ook wat je mankeert: **«ف» met een uitgang + de klacht met lidwoord**."),
        tabel(["Wie", "Darija", "Wie", "Darija"], [
            ["ik", "فيا|fiya", "wij", "فينا|fīna"], ["jij", "فيك|fīk", "jullie", "فيكم|fīkum"], ["hij", "فيه|fih", "zij (groep)", "فيهم|fīhum"], ["zij", "فيها|fīha", "", ""]], [1, 3]),
        waarom("«ف» is *in*. De koorts zit letterlijk **in** jou. «عندي» gebruik je voor wat je bezit, «فيا» voor wat je overvalt. Vandaar *fiya l-jūʿ* en *fiya s-sxāna*, maar *ʿəndi ḥəssāsiyya*: een allergie heb je altijd."),
        letop("Het rijtje is hetzelfde als «ليا، ليك، ليه» uit les 30, maar dan met *f*.")),
    gram("Je moet: xəṣṣək + werkwoord zonder ka-",
        vb("""خاصك ترتاح. | xəṣṣək tərtāḥ. | Je moet uitrusten.
خاصني نمشي عند الطبيب. | xəṣṣni nəmši ʿənd ṭ-ṭbīb. | Ik moet naar de dokter.
خاصك تاخد الدوا بعد الماكلة. | xəṣṣək tāxud d-dwa bəʿd l-mākla. | Je moet het medicijn na het eten nemen."""),
        tekst("*Moeten* is «خاص» met de persoon erachter: *xəṣṣni* (ik), *xəṣṣək* (jij). Het werkwoord dat volgt, verliest **ka-** maar houdt zijn persoonsletter: *kan-mši → nə-mši*, *kat-āxud → t-āxud*."),
        waarom("*Ka-* betekent: dit gebeurt nu echt. Maar wat je *moet* doen, gebeurt nog niet. Dus valt het seintje *ka-* weg en blijft het kale werkwoord over. In les 34 leer je dit uitgebreid; hier heb je de zinnen voor bij de dokter."),
        letop("«خاصني» zonder werkwoord is *ik heb nodig*: «خاصني الدوا» (*ik heb medicijnen nodig*).")),
    gram("Sinds wanneer en hoe vaak",
        vb("""من فوقاش فيك السخانة؟ | mən fuqāš fīk s-sxāna? | Sinds wanneer heb je koorts?
من نهار الحد. | mən nhār l-ḥədd. | Sinds zondag.
جوج كينات تلاتة د المرات ف النهار. | jūj kīnāt tlāta d l-mərrāt f n-nhār. | Twee pillen, drie keer per dag."""),
        tekst("*Sinds* is «من», *per dag* is «ف النهار». Zo begrijp je wat de apotheker zegt."),
        waarom("«من» is *van(af)*: vanaf een plek (*mən fās*) of vanaf een moment (*mən l-bārəḥ*). Tijd wordt in het Darija net zo behandeld als een plaats.")),
    gram("Gesprek: bij de dokter",
        vb("""السلام عليكم دكتور. | s-salāmu ʿlīkum duktūr. | Goedendag dokter.
وعليكم السلام. گلسي. شنو فيك؟ | u ʿlīkum s-salām. gəlsi. šnu fīk? | Goedendag. Ga zitten. Wat scheelt eraan?
فيا السخانة وكايضرني راسي بزاف. | fiya s-sxāna u kayḍərrni rāsi bəzzāf. | Ik heb koorts en erge hoofdpijn.
من فوقاش؟ | mən fuqāš? | Sinds wanneer?
من أول البارح. وما كليت والو. | mən uwwəl l-bārəḥ. u ma klīt wālu. | Sinds eergisteren. En ik heb niets gegeten.
ما تخافيش، غير الرواح. خاصك ترتاحي وتشربي بزاف د الما. | ma txāfīš, ġīr r-rwāḥ. xəṣṣək tərtāḥi u tšərbi bəzzāf d l-ma. | Wees niet bang, het is maar een verkoudheid. Je moet uitrusten en veel water drinken.
واش خاصني الدوا؟ | wāš xəṣṣni d-dwa? | Heb ik medicijnen nodig?
إييه، كينة ف الصباح وكينة ف الليل. الله يجيب الشفا. | iyyəh, kīna f ṣ-ṣbāḥ u kīna f l-līl. ḷḷāh yjīb š-šfa. | Ja, 's ochtends een pil en 's avonds een pil. Beterschap.""")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "دوا | medicijn\nكينة | pil\nسيرو | siroop\nليبرة | prik\nسبيطار | ziekenhuis"),
        ko(V, "كحة | hoest\nدوخة | duizeligheid\nحساسية | allergie\nفرملية | verpleegster\nحسن | beter"),
        lu(DO, "فيا السخانة", "Wat heeft deze persoon?", ["koorts", "honger", "een allergie"], "Je hoorde *fiya s-sxāna*."),
        mk(DO, "De apotheker zegt «الله يجيب الشفا». Wat antwoord je?", ["آمين", "بصحتك", "بلا جميل"], "*Amen*: moge het zo zijn.", x="الله يجيب الشفا"),
    ]),
    ("Klachten", [
        iv(DO, "بنتي ___ الرواح.", "Mijn dochter is verkouden.", ["فيها", "عندها", "فيه"], "*In haar*: «فيها».", x="فيا الرواح"),
        iv(DO, "___ حساسية من الحليب.", "Ik heb een allergie voor melk.", ["عندي", "فيا", "خاصني"], "Een allergie heb je altijd: «عندي».", x="حساسية"),
        vv(DO, "Geef de vorm van \"ik heb last van\" (ف + uitgang):", [("ik", "فيا", "fiya"), ("jij", "فيك", "fīk"), ("hij", "فيه", "fih"), ("wij", "فينا", "fīna")], "Zelfde rijtje als «ليا»."),
        mk(DO, "Hoe vraagt de dokter wat er is?", ["شنو فيك؟", "شكون فيك؟", "شنو بغيتي؟"], "*Wat zit er in je?*"),
        lu(DO, "من فوقاش كايضرك راسك؟", "Wat vraagt de dokter?", ["Sinds wanneer heb je hoofdpijn?", "Waarom heb je hoofdpijn?", "Heb je hoofdpijn?"], "*mən fuqāš*: sinds wanneer."),
    ]),
    ("Advies", [
        iv(DO, "خاصك ___ بزاف د الما.", "Je moet veel water drinken.", ["تشرب", "كاتشرب", "شربتي"], "Na «خاصك» geen *ka-*.", x="خاصك"),
        iv(DO, "خاصني ___ عند الطبيب.", "Ik moet naar de dokter.", ["نمشي", "كانمشي", "مشيت"], "*kan-mši → nəmši*.", x="خاصني"),
        lu(DO, "خود الدوا قبل الماكلة", "Wanneer neem je het medicijn?", ["voor het eten", "na het eten", "'s avonds"], "*qbəl*: voor."),
        od(DO, "Je moet deze pil na het eten nemen.", "خاصك تاخد هاد الكينة بعد الماكلة.", "«خاصك» + *tāxud*."),
        od(DO, "Wees niet bang, het is niets.", "ما تخافش، ما كاين والو.", "*Er is niets*: «ما كاين والو»."),
    ]),
    ("Vertalen", [
        an(DO, "خاصك ترتاح اليوم.", "xəṣṣək tərtāḥ l-yūm.", ["{je/jij} moet {vandaag uitrusten/uitrusten vandaag/vandaag rusten}"], "*tərtāḥ*: uitrusten, zonder *ka-*.", x="نرتاح"),
        an(DO, "ولدي فيه السخانة من البارح.", "wəldi fih s-sxāna mən l-bārəḥ.", ["mijn zoon heeft {/al }sinds gisteren koorts", "mijn zoon heeft koorts sinds gisteren"], "«فيه»: in hem.", x="فيا السخانة"),
        na(DO, "Ik heb koorts.", ["فيا {السخانة/سخانة}", "عندي السخانة"], "*fiya s-sxāna*.", x="فيا السخانة"),
        na(DO, "Ik heb een medicijn nodig.", "خاصني {الدوا/شي دوا/الدواء/دوا}", "*xəṣṣni d-dwa*.", x="دوا"),
        na(DO, "Waar is het ziekenhuis?", "فين {/كاين }{السبيطار/سبيطار}", "*fīn s-sbīṭār?*", x="سبيطار"),
    ]),
    ("Zelf spreken", [spreek(DO, "Speel hardop een bezoek aan de dokter: groeten, drie klachten, sinds wanneer, een vraag over de medicijnen en afscheid. Speel ook de dokter.",
        """شنو فيك؟ — فيا الكحة وكايضرني صدري من السبت. | šnu fīk? — fiya l-kəḥḥa u kayḍərrni ṣədri mən s-səbt. | Wat heb je? — Ik hoest en heb sinds zaterdag pijn op mijn borst.
خاصك ترتاح وتاخد هاد السيرو. — شحال د المرات ف النهار؟ | xəṣṣək tərtāḥ u tāxud had s-sīru. — šḥāl d l-mərrāt f n-nhār? | Je moet uitrusten en deze siroop nemen. — Hoeveel keer per dag?""",
        ["Ik noemde drie klachten met *fiya* of *kayḍərrni*.", "Ik zei sinds wanneer.", "De dokter gaf advies met *xəṣṣək* + werkwoord zonder *ka-*.", "Ik vroeg hoe vaak ik het medicijn neem."],
        "Bij de dokter helpt het om eerst thuis hardop te oefenen, ook in je moedertaal.")]),
]
toets = [
    ko(V, "كابيني | praktijk\nبعد | na\nكانحس | ik voel\nما تخافش | wees niet bang"),
    mk(V, "Wat betekent «فيا الرواح»?", ["ik ben verkouden", "ik ben moe", "ik heb het warm"], "*fiya r-rwāḥ*.", x="فيا الرواح"),
    mk(DO, "Waar haal je medicijnen?", ["ف الفرماسيان", "ف البوسطة", "ف السينما"], "De apotheek.", x="فرماسيان"),
    mk(DO, "Welke zin is goed?", ["خاصك تنعس", "خاصك كاتنعس", "كاخاصك تنعس"], "Na «خاصك» het kale werkwoord.", x="خاصك"),
    mk(DO, "Wat is het verschil tussen «فيا» en «عندي»?", ["wat je overkomt en wat je hebt", "wat je hebt en wat je overkomt", "Er is geen verschil."], "*fiya l-jūʿ*, maar *ʿəndi ktāb*."),
    lu(DO, "خاصك كينة ف الصباح", "Wat hoor je?", ["Je hebt 's ochtends een pil nodig.", "Je hebt 's avonds een pil nodig.", "Je hebt 's ochtends een prik nodig."], "*kīna f ṣ-ṣbāḥ*."),
    lu(DO, "جدي ف السبيطار", "Waar is opa?", ["in het ziekenhuis", "bij de apotheek", "in de praktijk"], "*s-sbīṭār*."),
    iv(DO, "ختي ___ الدوخة.", "Mijn zus is duizelig.", ["فيها", "فيك", "عندو"], "*In haar*.", x="دوخة"),
    iv(DO, "خاصني ___ شوية.", "Ik moet even uitrusten.", ["نرتاح", "كانرتاح", "رتاح"], "Kale vorm voor ik: *n-*.", x="نرتاح"),
    od(DO, "Sinds wanneer heb je deze hoest?", "من فوقاش فيك هاد الكحة؟", "Vraagwoord vooraan."),
    an(DO, "الحمد لله، اليوم أنا حسن.", "l-ḥəmdu li-llāh, l-yūm āna ḥsən.", ["{gelukkig/godzijdank}{,/} vandaag {ben ik/gaat het} beter{/ met mij}", "{gelukkig/godzijdank}{,/} {ik ben/het gaat} vandaag beter{/ met mij}", "{gelukkig/godzijdank}{,/} vandaag voel ik me beter"], "«حسن» is *beter*.", x="حسن"),
    na(DO, "Je moet uitrusten. (tegen een man)", "خاصك {ترتاح/ترتاح شوية}", "*xəṣṣək tərtāḥ*.", x="خاصك"),
    na(DO, "Mijn zoon heeft koorts.", ["ولدي فيه {السخانة/سخانة}", "ولدي عندو السخانة"], "*wəldi fih s-sxāna*.", x="فيا السخانة"),
]
les(1, 3, "L32", "Bij de dokter", "Klachten beschrijven en advies begrijpen", ["klachten beschrijven bij de dokter.", "advies van een dokter of apotheker begrijpen.", "zeggen wat iemand moet doen."], wd, gr, oef, toets)

# ───────────────────────────── H08 ─────────────────────────────
gr = [
    gram("Overzicht: drie soorten verleden tijd",
        tabel(["Wie", "Gewoon", "Op een klinker", "Hol"], [[a[0].replace(" (man of vrouw)", ""), a[1], b[1], c[1]] for a, b, c in zip(*[vtabel(w, "ana nta huwa hiya hna ntuma huma", "verleden", False) for w in ("kteb", "msha", "shaf")])], [1, 2, 3]),
        waarom("De uitgangen zijn overal gelijk: *-t, -ti, –, -t, -na, -tu, -u*. Alleen het midden beweegt. Bij *mša* wordt de laatste klinker *ī*, bij *šāf* krimpt de *ā*. Kijk dus eerst naar *hij*: eindigt die op een klinker, of heeft hij er een in het midden?")),
    gram("Overzicht: vier zinnen met een omweg",
        tabel(["Darija", "Letterlijk", "Nederlands"], [
            ["كايعجبني|kayʿjəbni", "het bevalt mij", "ik vind het leuk"], ["كايضرني|kayḍərrni", "het doet mij pijn", "ik heb pijn"], ["فيا|fiya", "in mij is", "ik heb last van"], ["خاصني|xəṣṣni", "mij is nodig", "ik moet"]], [0]),
        waarom("In al deze zinnen ben jij niet degene die iets doet, maar degene die iets overkomt. Het Darija laat dat zien door jou achteraan te zetten.")),
    gram("Een volledig gesprek",
        vb("""فين كنتي؟ عيطت ليك البارح. | fīn kunti? ʿəyyəṭt līk l-bārəḥ. | Waar was je? Ik heb je gisteren gebeld.
سمح ليا، كنت ف السبيطار. | sməḥ liya, kunt f s-sbīṭār. | Sorry, ik was in het ziekenhuis.
أويلي! شنو وقع؟ | awili! šnu wqəʿ? | O nee! Wat is er gebeurd?
خويا طاح من الدروج. كانت كاتضرو رجلو. | xūya ṭāḥ mən d-drūj. kānət katḍərru rəjlu. | Mijn broer is van de trap gevallen. Zijn been deed pijn.
وشنو قال الطبيب؟ | u šnu qāl ṭ-ṭbīb? | En wat zei de dokter?
قال ليه: خاصك ترتاح سيمانة. | qāl lih: xəṣṣək tərtāḥ sīmāna. | Hij zei tegen hem: je moet een week rust houden.
الله يشافيه. جبت ليه شوية د الحلوة. | ḷḷāh yšāfih. jəbt lih šwiyya d l-ḥəlwa. | Beterschap voor hem. Ik heb wat koekjes voor hem meegebracht."""),
        letop("«الله يشافيه» is *beterschap voor hem*. Voor haar zeg je «الله يشافيها».")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "مطار | vliegveld\nسبيطار | ziekenhuis\nأوطيل | hotel\nطريق | weg\nباليزة | koffer"),
        ko(LI, "عين | oog\nيد | hand\nضهر | rug\nكرش | buik\nسنان | tanden"),
        lu(VE, "شفت الشفار وعيطت للبوليس", "Wat deed deze persoon?", ["de politie bellen", "wegrennen", "de dief vangen"], "*ʿəyyəṭt l-l-būlīs*."),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["شهر", "كينة", "سيرو"], "«شهر» is een maand; de andere twee zijn medicijnen.", x="شهر"),
    ]),
    ("De juiste vorm", [
        vt(ZW, "Zet «جا» (komen) in de verleden tijd:", "ja", "ana nta huwa hna huma", "*jīt, jīti, ja, jīna, jāw*."),
        vt(ZW, "Zet «دار» (doen) in de verleden tijd:", "dar", "ana huwa hiya hna", "Kort bij ik en wij, lang bij hij en zij."),
        iv(ZW, "مي ___ الكسكسو نهار الجمعة.", "Mijn moeder heeft vrijdag couscous gemaakt.", ["دارت", "درت", "دار"], "Zij: *dārət*.", x="درت"),
        iv(ZW, "نتي ___ التران ولا الطوبيس؟", "Heb jij de trein of de bus genomen?", ["خديتي", "خدات", "خديت"], "Jij: *xdīti*.", x="خديت"),
        mk(ZW, "Wat is het verschil tussen «جبنا» en «جينا»?", ["*wij brachten* en *wij kwamen*", "*wij kwamen* en *wij brachten*", "*wij brachten* en *zij kwamen*"], "*jāb* (brengen) en *ja* (komen).", x="جبت"),
    ]),
    ("Pijn, last en moeten", [
        iv(LI, "___ ركبتي ملي طحت.", "Mijn knie doet pijn sinds ik viel.", ["كاتضرني", "كايضرني", "فيا"], "«ركبة» is vrouwelijk.", x="كاتضرني"),
        mk(DO, "Iemand heeft koorts. Welk advies past?", ["خاصك ترتاح", "خاصك تلعب الكورة", "خاصك تسوق"], "*Je moet uitrusten.*", x="خاصك"),
        od(DO, "Mijn zoon is verkouden en heeft medicijnen nodig.", "ولدي فيه الرواح وخاصو الدوا.", "*Hij heeft nodig*: «خاصو»."),
        od(VE, "Ik vroeg de dokter en hij zei tegen mij: wees niet bang.", "سولت الطبيب وقال ليا: ما تخافش.", "*Hij zei tegen mij*: «قال ليا»."),
    ]),
    ("Vertalen", [
        an(ZW, "شنو كليتو ف الأوطيل؟", "šnu klītu f l-uṭīl?", ["wat {hebben jullie in het hotel gegeten/aten jullie in het hotel}?"], "*-ītu*: jullie.", x="أوطيل"),
        an(VE, "ما شفناش الكسيدة، ولكن سمعنا الصوت.", "ma šəfnāš l-ksīda, walākin sməʿna ṣ-ṣūt.", ["{we/wij} {zagen het ongeluk niet/hebben het ongeluk niet gezien}{,/} maar {we/wij} {hoorden het geluid/hebben het geluid gehoord/hoorden wel het geluid}", "{we/wij} hebben het ongeluk niet gezien{,/} maar {wel /}het geluid gehoord"], "Twee keer *-na*.", x="كسيدة"),
        na(ZW, "Wat heb je gezegd?", "{شنو/آشنو} قلتي", "*šnu qəlti?*", x="قلت"),
        na(ZW, "Zij (één vrouw) ging naar huis.", "{/هي }مشات {للدار/ل الدار}", "*mšāt l-d-dār*.", x="مشيت"),
        na(LI, "Mijn hand doet pijn.", ["كاتضرني يدي", "يدي كاتضرني"], "*katḍərrni yəddi*.", x="يد"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop een verhaal van minstens tien zinnen: iemand ging op reis, er gebeurde iets en hij of zij moest naar de dokter.",
        """العام اللي فات خويا مشا للجبل وطاح. | l-ʿām lli fāt xūya mša l-j-jbəl u ṭāḥ. | Vorig jaar ging mijn broer naar de bergen en viel hij.
خديناه للسبيطار. الطبيب شافو وقال: خاصك ليبرة! | xdīnāh l-s-sbīṭār. ṭ-ṭbīb šāfu u qāl: xəṣṣək lībra! | We brachten hem naar het ziekenhuis. De dokter bekeek hem en zei: je hebt een prik nodig!""",
        ["Ik gebruikte *mša, ja* of *xda*.", "Ik gebruikte *šāf, qāl* of *ṭāḥ*.", "Ik gebruikte *kayḍərru* of *katḍərrha*.", "Ik gebruikte *xəṣṣ-* met een werkwoord zonder *ka-*."],
        "Neem jezelf op en luister of je de korte en lange klinkers goed zegt: *šəft – šāf*.")]),
]
toets = [
    ko(V, "بديت | ik begon\nنضت | ik stond op\nجاوبت | ik antwoordde\nدوا | medicijn\nغريب | vreemd"),
    mk(ZW, "Welke vorm is \"wij hebben gezien\"?", ["شفنا", "شافو", "مشينا"], "*šəfna*.", x="شفت"),
    mk(ZW, "Welke vorm is \"zij (groep) hebben gelezen\"?", ["قراو", "قرينا", "كايقراو"], "*qrāw*.", x="قريت"),
    mk(LI, "Hoe zeg je \"zijn been\"?", ["رجلو", "رجلها", "الرجلين"], "*rəjlu*.", x="رجل"),
    mk(DO, "Welke zin is goed?", ["خاصني ناخد الدوا", "خاصني كاناخد الدوا", "خاصني خديت الدوا"], "Na «خاصني» het kale werkwoord.", x="خاصني"),
    lu(ZW, "جابت ليا القهوة", "Wat hoor je?", ["Zij bracht mij koffie.", "Ik bracht haar koffie.", "Hij bracht mij koffie."], "*jābət liya*."),
    lu(DO, "فيه السخانة وكايضرو راسو", "Wat heeft hij?", ["koorts en hoofdpijn", "koorts en buikpijn", "hoest en hoofdpijn"], "*s-sxāna … rāsu*."),
    iv(PL, "مشيت ___ الطبيب.", "Ik ging naar de dokter.", ["عند", "ل", "ف"], "Naar een persoon: «عند».", x="طبيب"),
    iv(ZW, "شكون ___ هاد الزربية؟", "Wie heeft dit tapijt gekocht?", ["شرا", "شرب", "شريت"], "*Wie* gedraagt zich als *hij*.", x="شريت"),
    vt(ZW, "Zet «خدا» (nemen) in de verleden tijd:", "khda", "ana hiya hna", "*xdīt, xdāt, xdīna*."),
    vt(ZW, "Maak ontkennend: «قال» (zeggen)", "qal", "ana huwa huma", "*ma qəltš, ma qālš, ma qālūš*.", niet=True),
    od(VE, "Op een dag vond ik geld op straat.", "واحد النهار لقيت الفلوس ف الزنقة.", "*Ik vond*: «لقيت».", ["لقيت الفلوس ف الزنقة واحد النهار."]),
    an(ZW, "بقات ف الدار حيت كانت مريضة.", "bqāt f d-dār ḥīt kānət mrīḍa.", ["{ze/zij} {bleef thuis/is thuisgebleven/is thuis gebleven} {omdat ze ziek was/omdat zij ziek was/want ze was ziek/want zij was ziek}"], "*-āt*: zij.", x="بقيت"),
    na(ZW, "Ik heb brood gekocht.", "{/أنا }شريت {الخبز/خبز}", "*šrīt l-xubz*.", x="شريت"),
]
les(1, 3, "H08", "Herhaling blok 8", "Zwakke werkwoorden, lichaam en dokter", ["vertellen waar ik heen ging, wat ik zag en wat iemand zei.", "zeggen waar het pijn doet en wat ik nodig heb.", "de drie soorten verleden tijd uit elkaar houden."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 29 tot en met 32 in je flashcards; hieronder komen ze door elkaar terug.")
