"""Darija, jaar 1 periode 4 blok 10: L37 t/m L40 en H10.  Gebruik: py tools/darija/p4_blok10.py (na werkwoorden_p4.py)"""
from dlib import *
tags(da_hem_haar="Mij, jou, hem, haar aan het werkwoord", da_aan_wie="Aan wie: liya, līk, lih", da_souk="Afdingen en hoeveelheden", da_vergelijken="Vergelijken", da_kleding="Kleding en maten")
V, D, VE, PR = "da-woorden", "da-gesprek", "da-vertellen", "da-prijzen"
HH, AW, SK, VG, KL, NV = "da-hem-haar", "da-aan-wie", "da-souk", "da-vergelijken", "da-kleding", "da-niet-verleden"

# ───────────────────────────── L37 ─────────────────────────────
wd = woorden(1, 4, "L37", """
شفتو | šəftu | ik zag hem;ik heb hem gezien | werkwoord
شفتها | šəftha | ik zag haar;ik heb haar gezien | werkwoord
شفتك | šəftək | ik zag je;ik heb je gezien | werkwoord
شفتهم | šəfthum | ik zag hen;ik heb ze gezien | werkwoord
شافني | šāfni | hij zag mij;hij heeft me gezien | werkwoord
شريتو | šrītu | ik kocht hem;ik heb het gekocht | werkwoord
نسيتها | nsītha | ik vergat haar;ik ben haar vergeten | werkwoord
لقيتو | lqītu | ik vond hem;ik heb het gevonden | werkwoord
كانعرفك | kanʿərfək | ik ken je | werkwoord
كانعرفو | kanʿərfu | ik ken hem;wij kennen | werkwoord | Kan ook *wij kennen* zijn. De situatie maakt het duidelijk.
كانعرفها | kanʿrəfha | ik ken haar | werkwoord
كانبغيك | kanbġīk | ik houd van je | werkwoord
توحشتك | twəḥḥəštək | ik heb je gemist, ik mis je | werkwoord
عاوني | ʿāwənni | help me | werkwoord
عقلتي عليا؟ | ʿqəlti ʿliya? | herken je me nog?, weet je nog wie ik ben? | uitdrukking
قلبت على | qəlləbt ʿla | ik zocht (naar) | werkwoord
خليت | xəllīt | ik liet, ik liet achter | werkwoord
حطيت | ḥəṭṭīt | ik legde neer, ik zette neer | werkwoord
هاهو | hāhuwa | hier is hij, daar is hij | uitdrukking | | ها هو
هاهي | hāhiya | hier is ze, daar is ze | uitdrukking | | ها هي
""")
gr = [
    gram("Hem en haar plakken aan het werkwoord",
        vb("""فين الكتاب؟ شفتو ف الصالون. | fīn l-ktāb? šəftu f ṣ-ṣālūn. | Waar is het boek? Ik heb het in de woonkamer gezien.
هادي نادية. كانعرفها مزيان. | hādi Nādya. kanʿrəfha məzyān. | Dit is Nadia. Ik ken haar goed.
كريم شافني ف السوق. | Karīm šāfni f s-sūq. | Karim heeft me op de markt gezien."""),
        tekst("Wil je iemand of iets niet steeds herhalen, dan plak je een uitgang achter het werkwoord:"),
        tabel(["Wie", "Uitgang", "Hij zag …"], [
            ["mij", "ـني|-ni", "شافني|šāfni"], ["jou", "ـك|-k", "شافك|šāfək"], ["hem, het", "ـو|-u", "شافو|šāfu"], ["haar", "ـها|-ha", "شافها|šāfha"], ["ons", "ـنا|-na", "شافنا|šāfna"], ["jullie", "ـكم|-kum", "شافكم|šāfkum"], ["hen, ze", "ـهم|-hum", "شافهم|šāfhum"]], [1, 2]),
        waarom("Je kent dit rijtje al van *ʿəndək, ʿəndu, ʿəndha*. Alleen *mij* is anders: **-ni** in plaats van *-i*, zoals in *kayʿjəbni*. Zonder die *n* zou *mij* op de *-i* van een vrouw lijken: *šūfi* is *kijk!*, *šūfni* is *kijk naar mij!*"),
        letop("In het Darija heeft elk ding een geslacht. *Het* bestaat dus niet: een boek is *-u*, een auto *-ha*.")),
    gram("Na een klinker: -h",
        vb("""الولاد؟ شافوه البارح. | l-wlād? šāfūh l-bārəḥ. | De kinderen? Die hebben hem gisteren gezien.
هاد الفيلم؟ ما شفناهش. | had l-film? ma šəfnāhš. | Deze film? Die hebben we niet gezien."""),
        tabel(["Werkwoord", "+ hem", "+ haar"], [
            ["شفت|šəft", "شفتو|šəftu", "شفتها|šəftha"], ["شفنا|šəfna", "شفناه|šəfnāh", "شفناها|šəfnāha"], ["شافو|šāfu", "شافوه|šāfūh", "شافوها|šāfūha"], ["كانشري|kanšri", "كانشريه|kanšrīh", "كانشريها|kanšrīha"]], [0, 1, 2]),
        tekst("Eindigt het werkwoord al op een klinker, dan wordt *hem* **-h** en klinkt die klinker lang."),
        waarom("Twee klinkers botsen, dat heb je eerder gezien (*xūya*). *Šāfu + u* zou niet te horen zijn. De *-h* maakt het verschil: *šāfu* is *zij zagen* of *hij zag hem*, *šāfūh* is altijd *zij zagen hem*.")),
    gram("Niet: de sandwich gaat om alles heen",
        vb("""ما شفتهاش. | ma šəfthāš. | Ik heb haar niet gezien.
ما كانعرفوش. | ma kanʿərfūš. | Ik ken hem niet.
ما لقيتهمش. | ma lqīthumš. | Ik heb ze niet gevonden."""),
        tekst("De volgorde is vast: **«ما» + werkwoord + wie + «ش»**."),
        waarom("De uitgang hoort bij het werkwoord en is er één woord mee geworden. De sandwich pakt dus het hele woord in."),
        letop("«ما كانعرفوش» is *ik ken hem niet* én *wij kennen niet*. Twijfel je? Zeg er «أنا» of «حنا» bij.")),
    gram("Gesprek: lang niet gezien",
        vb("""نادية! عقلتي عليا؟ | Nādya! ʿqəlti ʿliya? | Nadia! Weet je nog wie ik ben?
كريم! طبعا عقلت عليك. توحشتك! | Karīm! ṭəbʿan ʿqəlt ʿlīk. twəḥḥəštək! | Karim! Natuurlijk weet ik dat nog. Ik heb je gemist!
حتى أنا. واش كاتشوفي سلمى؟ | ḥtta āna. wāš katšūfi Salma? | Ik jou ook. Zie je Salma nog?
إييه، شفتها السيمانة اللي فاتت. | iyyəh, šəftha s-sīmāna lli fātət. | Ja, ik heb haar vorige week gezien.
سلمي عليها. فين الولاد؟ | səllmi ʿlīha. fīn l-wlād? | Doe haar de groeten. Waar zijn de kinderen?
خليتهم مع مي. آه، هاهي مي جات! | xəllīthum mʿa mmi. āh, hāhiya mmi jāt! | Die heb ik bij mijn moeder gelaten. O, daar is mijn moeder!"""),
        letop("«توحشتك» (*ik heb je gemist*) hoor je bij elk weerzien, ook tussen vrienden.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "شفتو | ik zag hem\nشفتها | ik zag haar\nشفتك | ik zag je\nشفتهم | ik zag hen\nشافني | hij zag mij"),
        ko(V, "توحشتك | ik heb je gemist\nكانبغيك | ik houd van je\nعاوني | help me\nحطيت | ik legde neer\nهاهو | hier is hij"),
        lu(HH, "كانعرفها", "Wat hoor je?", ["ik ken haar", "ik ken hem", "ik ken je"], "*-ha*: haar."),
        mk(V, "Je ziet een oude vriend na jaren. Wat zeg je?", ["توحشتك", "نسيتها", "شافني"], "*Ik heb je gemist.*", x="توحشتك"),
    ]),
    ("De juiste uitgang", [
        vv(HH, "Zeg het met «شاف» (hij zag …):", [("hij zag mij", "شافني", "šāfni"), ("hij zag jou", "شافك", "šāfək"), ("hij zag haar", "شافها", "šāfha"), ("hij zag ons", "شافنا", "šāfna")], "*-ni, -ək, -ha, -na*."),
        iv(HH, "فين السوارت؟ ___ فوق الطبلة.", "Waar zijn de sleutels? Ik heb ze op tafel gelegd.", ["حطيتهم", "حطيتو", "حطيتك"], "Meer dan één: *-hum*.", x="حطيت"),
        iv(HH, "الطوموبيل غالية، ما ___.", "De auto is duur, ik heb hem niet gekocht.", ["شريتهاش", "شريتوش", "شريتهمش"], "«طوموبيل» is vrouwelijk: *-ha*.", x="شريتو"),
        mk(HH, "Hoe zeg je \"zij (groep) zagen hem\"?", ["شافوه", "شافها", "شفتو"], "Na een klinker: *-h*."),
        mk(HH, "Waarom is \"mij\" hier *-ni* en niet *-i*?", ["omdat het aan een werkwoord vastzit", "omdat het verleden tijd is", "omdat een man spreekt"], "Bij een ding *-i* (*rāsi*), bij een werkwoord *-ni*."),
        lu(HH, "ما نسيتكش", "Wat hoor je?", ["Ik ben je niet vergeten.", "Ik ben haar niet vergeten.", "Je bent me niet vergeten."], "*-k*: jou."),
    ]),
    ("Zinnen bouwen", [
        od(HH, "Ik ken jouw broer, ik zag hem gisteren.", "كانعرف خوك، شفتو البارح.", "Eerst de persoon, daarna *-u*."),
        od(HH, "Mijn telefoon? Ik heb hem niet gevonden.", "التيليفون ديالي؟ ما لقيتوش.", "«ما» + werkwoord + *-u* + «ش»."),
        iv(HH, "قلبت ___ الكتاب ف الدار كاملة.", "Ik heb in het hele huis naar het boek gezocht.", ["على", "من", "مع"], "Zoeken naar: «قلب على».", x="قلبت على"),
        iv(HH, "___! جا الطوبيس.", "Daar is hij! De bus is er.", ["هاهو", "هاهي", "هادو"], "«طوبيس» is mannelijk.", x="هاهو"),
    ]),
    ("Vertalen", [
        an(HH, "عاوني، عافاك. خليت الباليزة ف التران.", "ʿāwənni, ʿāfāk. xəllīt l-bālīza f t-trān.", ["help me{,/} {alsjeblieft/alstublieft}. ik {heb/liet} {de/mijn} koffer in de trein {laten staan/laten liggen/achtergelaten/gelaten/achter/staan/liggen}"], "*-ni*: mij.", x="خليت"),
        an(HH, "واش كاتعرفني؟", "wāš katʿrəfni?", ["ken {je/jij} {me/mij}?"], "*kat-…-ni*: jij … mij.", x="كانعرفك"),
        na(HH, "Ik heb haar gezien.", "{/أنا }شفتها", "*šəftha*.", x="شفتها"),
        na(HH, "Ik ken hem niet.", "{/أنا }{ما /ما}كانعرفوش", "*ma kanʿərfūš*.", x="كانعرفو"),
        na(HH, "Ik houd van je.", "{/أنا }كانبغيك", "*kanbġīk*.", x="كانبغيك"),
    ]),
    ("Zelf spreken", [spreek(HH, "Kies vijf dingen in huis en vijf mensen. Zeg bij elk ding waar je het hebt gekocht of gelegd, en bij elke persoon of je die kent of hebt gezien. Herhaal het woord zelf niet.",
        """هاد الكرسي؟ شريتو من طنجة. الورقة؟ حطيتها ف الصاك. | had l-kursi? šrītu mən ṭanja. l-wərqa? ḥəṭṭītha f ṣ-ṣāk. | Deze stoel? Die heb ik in Tanger gekocht. Het papier? Dat heb ik in de tas gelegd.
جاري؟ كانعرفو مزيان. خالتي؟ ما شفتهاش هادي شهر. | jāri? kanʿərfu məzyān. xālti? ma šəfthāš hādi šhər. | Mijn buurman? Die ken ik goed. Mijn tante? Die heb ik al een maand niet gezien.""",
        ["Ik gebruikte *-u* en *-ha* bij het juiste geslacht.", "Ik gebruikte *-hum* voor meer dingen of mensen.", "Ik ontkende twee keer (*ma šəftūš*).", "Ik herhaalde het woord zelf niet."],
        "Vraag jezelf steeds af: mannelijk of vrouwelijk? De uitgang volgt dan vanzelf.")]),
]
toets = [
    ko(V, "لقيتو | ik vond hem\nنسيتها | ik vergat haar\nخليت | ik liet achter\nهاهي | hier is ze"),
    mk(HH, "Wat betekent «شافنا»?", ["hij zag ons", "wij zagen", "hij zag mij"], "*-na* aan *šāf*: ons. *Wij zagen* is «شفنا».", x="شافني"),
    mk(HH, "Hoe zeg je \"ik zag je\"?", ["شفتك", "شفتها", "شافك"], "*-t* ik, *-ək* jou.", x="شفتك"),
    mk(HH, "Je praat over «الماكلة». Hoe zeg je \"ik heb het gekocht\"?", ["شريتها", "شريتو", "شريتهم"], "«ماكلة» is vrouwelijk.", x="شريتو"),
    mk(HH, "Waar staat «ش» in \"ik zag haar niet\"?", ["na *-ha*", "voor *-ha*", "nergens"], "*ma šəft-hā-š*."),
    lu(HH, "كانعرفهم", "Wat hoor je?", ["ik ken hen", "ik ken haar", "zij kennen"], "*-hum*: hen."),
    lu(HH, "توحشتكم", "Wat hoor je?", ["Ik heb jullie gemist.", "Ik heb jou gemist.", "Ik heb hen gemist."], "*-kum*: jullie."),
    iv(HH, "شكون هاد الراجل؟ ما ___.", "Wie is deze man? Ik ken hem niet.", ["كانعرفوش", "كانعرفهاش", "كانعرفكش"], "Hem: *-u*.", x="كانعرفو"),
    vv(HH, "Zeg het met «شفت» (ik zag …):", [("ik zag hem", "شفتو", "šəftu"), ("ik zag haar", "شفتها", "šəftha"), ("ik zag hen", "شفتهم", "šəfthum")], "*-u, -ha, -hum*."),
    od(HH, "Waar is de foto? Ik legde haar in het boek.", "فين التصويرة؟ حطيتها ف الكتاب.", "«تصويرة» is vrouwelijk."),
    an(HH, "الشفار؟ البوليس لقاوه.", "š-šəffār? l-būlīs lqāwh.", ["de dief? de politie {heeft hem gevonden/vond hem}"], "*lqāw* + *-h*: ze vonden hem.", x="لقيتو"),
    na(HH, "Ik heb hem gezien.", "{/أنا }شفتو", "*šəftu*.", x="شفتو"),
    na(HH, "Help me!", "{عاوني/عاونيني/عاونوني}", "*ʿāwənni*. Tegen een vrouw: *ʿāwnīni*.", x="عاوني"),
]
les(1, 4, "L37", "Ik zie hem", "Verwijzen zonder te herhalen", ["*mij, jou, hem* en *haar* aan een werkwoord plakken.", "zeggen wie ik ken, zag of mis.", "dezelfde zinnen ontkennen."], wd, gr, oef, toets)

# ───────────────────────────── L38 ─────────────────────────────
wd = woorden(1, 4, "L38", """
ليا | liya | aan mij, voor mij | voornaamwoord
ليك | līk | aan jou, voor jou | voornaamwoord
ليه | lih | aan hem, voor hem | voornaamwoord | | لو
ليها | līha | aan haar, voor haar | voornaamwoord
لينا | līna | aan ons, voor ons | voornaamwoord
ليكم | līkum | aan jullie, voor jullie | voornaamwoord
ليهم | līhum | aan hen, voor hen | voornaamwoord
حكيت | ḥkīt | ik vertelde;ik heb verteld | werkwoord
صيفطت | ṣīfəṭt | ik stuurde;ik heb gestuurd | werkwoord
وريت | wərrīt | ik liet zien;ik heb laten zien | werkwoord
سلفت | səlləft | ik leende uit;ik heb uitgeleend | werkwoord
رديت | rəddīt | ik gaf terug;ik heb teruggegeven | werkwoord
شرحت | šrəḥt | ik legde uit;ik heb uitgelegd | werkwoord
وعدت | wʿədt | ik beloofde;ik heb beloofd | werkwoord
سلم على | səlləm ʿla | doe de groeten aan | werkwoord | «سلم عليه» (*səlləm ʿlīh*): doe hem de groeten.
سر | sərr | geheim | zelfstandig naamwoord
نصيحة | nṣīḥa | advies, raad | zelfstandig naamwoord
كدوب | kdūb | leugens | zelfstandig naamwoord | | كذوب
الحقيقة | l-ḥaqīqa | de waarheid | zelfstandig naamwoord
عنوان | ʿunwān | adres | zelfstandig naamwoord | | لادريس
""")
gr = [
    gram("Aan wie? liya, līk, lih",
        vb("""عطيت ليها الكتاب. | ʿṭīt līha l-ktāb. | Ik heb haar het boek gegeven.
شنو قال ليك؟ | šnu qāl līk? | Wat zei hij tegen je?
صيفط ليا العنوان، عافاك. | ṣīfəṭ liya l-ʿunwān, ʿāfāk. | Stuur me het adres, alsjeblieft."""),
        tekst("Bij *geven, zeggen, vertellen, sturen* en *laten zien* is er iemand die iets **krijgt**. Die zet je achter het werkwoord met «ل» en een uitgang. Je kent het rijtje uit les 30; nu ga je het zelf gebruiken."),
        tabel(["Wie", "Darija", "Wie", "Darija"], [
            ["aan mij", "ليا|liya", "aan ons", "لينا|līna"], ["aan jou", "ليك|līk", "aan jullie", "ليكم|līkum"], ["aan hem", "ليه|lih", "aan hen", "ليهم|līhum"], ["aan haar", "ليها|līha", "", ""]], [1, 3]),
        waarom("In les 37 zat het voornaamwoord **vast** aan het werkwoord: *šəftha*, ik zag haar. Nu staat er *l-* voor, want zij is niet het ding dat je geeft, maar de ontvanger. Het Nederlands maakt dat verschil niet: *ik zag haar, ik gaf haar*. Test: kun je *aan* zeggen? Dan *līha*.")),
    gram("Aan een persoon met een naam",
        vb("""عطيت الكتاب لسلمى. | ʿṭīt l-ktāb l-Salma. | Ik heb het boek aan Salma gegeven.
قلت لمي الحقيقة. | qəlt l-mmi l-ḥaqīqa. | Ik heb mijn moeder de waarheid verteld."""),
        tekst("Noem je de persoon, dan staat «ل» vast voor de naam: «لسلمى», «لمي», «للأستاذ» (*l-l-ʾustād*)."),
        waarom("Je ziet «ل» nu in drie rollen: *naar* een plek (*l-d-dār*), *aan* iemand (*l-Salma*) en *tot* (*ḥtta l-*). In alle drie wijst het een richting aan. Een cadeau gaat net zo goed ergens heen als een reiziger.")),
    gram("Niet geven, en samen met het",
        vb("""ما قلتش ليه السر. | ma qəltš lih s-sərr. | Ik heb hem het geheim niet verteld.
وريتو ليهم. | wərrītu līhum. | Ik heb het hun laten zien."""),
        tekst("De «ش» komt na het werkwoord en **voor** «ليه»: «ما قلتش ليه». Zeg je ook *het*, dan plakt dat aan het werkwoord en volgt «ليه» los: «عطيتو ليها» (*ik gaf het haar*)."),
        waarom("Het ding zit dichter bij het werkwoord dan de ontvanger. Daarom plakt *-u* en blijft *līha* een los woordje dat buiten de sandwich valt."),
        letop("Je hoort ook «ما قلتليهش», met alles aan elkaar. Dat betekent hetzelfde; je hoeft het alleen te herkennen.")),
    gram("Gesprek: een geheim",
        vb("""شنو قالت ليك نادية؟ | šnu qālət līk Nādya? | Wat heeft Nadia tegen je gezegd?
ما نقدرش نقول ليك. سر! | ma nəqdərš nqūl līk. sərr! | Dat kan ik je niet vertellen. Geheim!
عافاك، غير ليا! | ʿāfāk, ġīr liya! | Alsjeblieft, alleen aan mij!
واخا، ولكن ما تقوليش لخوك. | wāxxa, walākin ma tqūlīš l-xūk. | Oké, maar vertel het niet aan je broer.
وعدتك. | wʿədtək. | Dat beloof ik je.
شرات لينا الباليزات: غادي نسافرو كاملين! | šrāt līna l-bālīzāt: ġādi nsāfru kāmlīn! | Ze heeft koffers voor ons gekocht: we gaan allemaal op reis!
وعلاش سر؟ أنا غادي نحكي ليه دابا! | u ʿlāš sərr? āna ġādi nəḥki lih dāba! | En waarom is dat geheim? Ik ga het hem nu vertellen!"""),
        letop("Bij *beloven* zit de persoon direct aan het werkwoord: «وعدتك», ik beloofde (het) je.")),
]
oef = [
    ("Woorden herkennen", [
        ko(AW, "ليا | aan mij\nليك | aan jou\nليها | aan haar\nلينا | aan ons\nليهم | aan hen"),
        ko(V, "سر | geheim\nنصيحة | advies\nعنوان | adres\nالحقيقة | de waarheid\nكدوب | leugens"),
        lu(V, "صيفطت", "Wat hoor je?", ["ik stuurde", "ik vertelde", "ik liet zien"], "Je hoorde «صيفطت» (*ṣīfəṭt*)."),
        mk(V, "Wat is het tegenovergestelde van «الحقيقة»?", ["كدوب", "سر", "نصيحة"], "Waarheid en leugens.", x="كدوب"),
    ]),
    ("Aan wie?", [
        vv(AW, "Zeg het met «قال» (hij zei tegen …):", [("tegen mij", "قال ليا", "qāl liya"), ("tegen jou", "قال ليك", "qāl līk"), ("tegen haar", "قال ليها", "qāl līha"), ("tegen hen", "قال ليهم", "qāl līhum")], "*l-* met de uitgangen van *ʿəndi*."),
        iv(AW, "ختي مريضة. شريت ___ الدوا.", "Mijn zus is ziek. Ik heb medicijnen voor haar gekocht.", ["ليها", "ليك", "ليهم"], "*Voor haar*.", x="ليها"),
        iv(AW, "عطيت الفلوس ___ مول الحانوت.", "Ik gaf het geld aan de winkelier.", ["ل", "ليه", "من"], "Een persoon die je noemt: «ل».", x="عطيت"),
        mk(AW, "Kies: \"ik heb haar gezien\".", ["شفتها", "شفت ليها", "شفت ليك"], "Zij krijgt niets: direct aan het werkwoord.", x="شفتها"),
        mk(AW, "Kies: \"ik heb haar geantwoord dat ik kom\" (ik zei tegen haar).", ["قلت ليها", "قلتها", "قلت معاها"], "*Tegen haar*: «ليها».", x="ليها"),
        lu(AW, "حكات لينا كلشي", "Wat hoor je?", ["Zij heeft ons alles verteld.", "Zij heeft jou alles verteld.", "Wij hebben alles verteld."], "*līna*: aan ons."),
    ]),
    ("Zinnen bouwen", [
        od(AW, "Hij heeft mij zijn huis laten zien.", "ورى ليا الدار ديالو.", "Werkwoord, ontvanger, ding."),
        od(AW, "Ik heb hem de waarheid niet verteld.", "ما قلتش ليه الحقيقة.", "«ش» voor «ليه»."),
        iv(AW, "سلم ___ باك!", "Doe de groeten aan je vader!", ["على", "ليه", "مع"], "Groeten: «سلم على».", x="سلم على"),
        iv(AW, "سلفت ليه الكتاب، ولكن ما ___ ليا.", "Ik heb hem het boek geleend, maar hij heeft het me niet teruggegeven.", ["ردوش", "رديتوش", "ردهاش"], "*rədd* + *-u* + *-š*: hij gaf het niet terug.", x="رديت"),
    ]),
    ("Vertalen", [
        an(AW, "الأستاذ شرح لينا الكلمة.", "l-ʾustād šrəḥ līna l-kəlma.", ["de {leraar/docent} {legde/heeft} {ons het woord/het woord aan ons} {uit/uitgelegd}"], "*līna*: aan ons.", x="شرحت"),
        an(AW, "واش تقدر تعطيني نصيحة؟", "wāš təqdər təʿṭīni nṣīḥa?", ["{kun/kan} {je/jij} {me/mij} {/een }{advies/raad} geven?"], "*Geef mij* mag ook met *-ni*: «عطيني».", x="نصيحة"),
        na(AW, "Wat zei hij tegen jou?", "{شنو/آشنو} قال ليك", "*šnu qāl līk?*", x="ليك"),
        na(AW, "Ik heb haar een brief gestuurd.", "{/أنا }صيفطت ليها {رسالة/شي رسالة/واحد الرسالة}", "*ṣīfəṭt līha risāla*.", x="صيفطت"),
        na(AW, "Ik vertelde hun alles.", "{/أنا }{حكيت/قلت} ليهم كلشي", "*ḥkīt līhum kulši*.", x="ليهم"),
    ]),
    ("Zelf spreken", [spreek(AW, "Vertel hardop over de laatste cadeaus die je gaf en kreeg: aan wie, wat, en wat er gezegd werd. Minstens acht zinnen.",
        """ف العيد شريت لمي خاتم. عطيتو ليها ف الدار. | f l-ʿīd šrīt l-mmi xātəm. ʿṭītu līha f d-dār. | Op het feest kocht ik een ring voor mijn moeder. Ik gaf hem haar thuis.
قالت ليا: زوين بزاف! وراتو لينا كاملين. | qālət liya: zwīn bəzzāf! wərrātu līna kāmlīn. | Ze zei tegen me: heel mooi! Ze liet hem ons allemaal zien.""",
        ["Ik gebruikte minstens vier vormen van *liya, līk, lih …*", "Ik gebruikte *l-* voor een persoon met een naam.", "Ik vertelde wat iemand tegen me zei.", "Ik gebruikte één keer *ma … š* met *lih* of *līha*."],
        "Maak de *aan*-test: kun je in het Nederlands *aan* of *tegen* zeggen, dan heb je *l-* nodig.")]),
]
toets = [
    ko(V, "حكيت | ik vertelde\nوريت | ik liet zien\nسلفت | ik leende uit\nرديت | ik gaf terug\nوعدت | ik beloofde"),
    mk(AW, "Wat betekent «ليكم»?", ["aan jullie", "aan jou", "aan hen"], "*-kum*: jullie.", x="ليكم"),
    mk(AW, "Hoe zeg je \"voor ons\"?", ["لينا", "ليهم", "عندنا"], "*-na*: ons.", x="لينا"),
    mk(AW, "Welke zin betekent \"Ik gaf het hem\" (het boek)?", ["عطيتو ليه", "عطيت ليها", "عطيتها ليك"], "Eerst *-u* (het), dan *lih* (hem).", x="ليه"),
    mk(AW, "Waar staat «ش» in \"ik zei het niet tegen haar\"?", ["voor «ليها»", "na «ليها»", "voor «قلت»"], "«ما قلتش ليها».", x="ليها"),
    lu(AW, "صيفط ليا النمرة ديالك", "Wat hoor je?", ["Stuur me je nummer.", "Ik stuurde je mijn nummer.", "Stuur haar je nummer."], "*liya*: aan mij."),
    lu(AW, "شرينا ليهم هدية", "Wat hoor je?", ["We hebben een cadeau voor hen gekocht.", "Ze hebben een cadeau voor ons gekocht.", "We hebben een cadeau voor jou gekocht."], "*šrīna līhum*."),
    iv(AW, "سمحي ___، نسيت العنوان.", "Vergeef me, ik ben het adres vergeten.", ["ليا", "ليك", "ليكم"], "*sməḥ liya*: vergeef mij.", x="ليا"),
    vv(AW, "Geef de vorm van \"aan\":", [("aan jou", "ليك", "līk"), ("aan ons", "لينا", "līna"), ("aan jullie", "ليكم", "līkum")], "*l-* + uitgang."),
    od(AW, "Mijn oma vertelde ons een mooi verhaal.", "جداتي حكات لينا حكاية زوينة.", "Werkwoord, ontvanger, verhaal.", ["حكات لينا جداتي حكاية زوينة."]),
    an(AW, "علاش ما قلتيش ليا؟", "ʿlāš ma qəltīš liya?", ["waarom {heb/zei} {je/jij} {het /dat /}{niet tegen me gezegd/niet tegen mij gezegd/me niet gezegd/mij niet gezegd/niet tegen me/niet tegen mij/me niet verteld}"+"?"], "«ش» voor «ليا».", x="ليا"),
    na(AW, "Ik heb hem het geld gegeven.", "{/أنا }عطيت{ ليه/و} {الفلوس/فلوس}", "*ʿṭīt lih l-flūs*.", x="ليه"),
    na(AW, "Doe de groeten aan je moeder.", "{سلم/سلمي} على {مك/يماك/الواليدة}", "*səlləm ʿla mmək*.", x="سلم على"),
]
les(1, 4, "L38", "Geven en vertellen", "Zeggen aan wie", ["zeggen aan wie ik iets geef, stuur of vertel.", "het verschil horen tussen *šəftha* en *qəlt līha*.", "iemand de groeten doen."], wd, gr, oef, toets)

# ───────────────────────────── L39 ─────────────────────────────
wd = woorden(1, 4, "L39", """
هاد | had | deze, dit (met een woord erachter) | aanwijzend woord | Voor alles gelijk: man, vrouw en meervoud.
داك | dāk | die, dat (mannelijk, met een woord erachter) | aanwijzend woord | | هداك
ديك | dīk | die, dat (vrouwelijk, met een woord erachter) | aanwijzend woord | | هديك
دوك | dūk | die (meer dan één, met een woord erachter) | aanwijzend woord | | هدوك
نقص شوية | nqəṣ šwiyya | doe er iets af | uitdrukking | Tegen een vrouw: «نقصي شوية» (*nəqṣi šwiyya*).
آخر تمن | āxir taman | laatste prijs | uitdrukking | | اخر تمن;اللخر
مول الحانوت | mūl l-ḥānūt | winkelier | zelfstandig naamwoord | «مول» is *eigenaar van*.
بياع | bəyyāʿ | verkoper | zelfstandig naamwoord
كليان | kliyān | klant | zelfstandig naamwoord | Uit het Frans.
كيلو | kīlu | kilo | zelfstandig naamwoord
نص كيلو | nəṣṣ kīlu | een halve kilo, een pond | uitdrukking
عبر | ʿbər | weeg af! | werkwoord
ميزان | mīzān | weegschaal | zelfstandig naamwoord
ميكة | mīka | plastic zak | zelfstandig naamwoord | Sinds 2016 verboden in winkels. Neem een eigen tas mee.
كاش | kāš | contant | bijwoord
كارط | kārṭ | bankpas | zelfstandig naamwoord | | لاكارط
قميجة | qmijja | overhemd | zelfstandig naamwoord | | قاميجة
فرماج | fərmāj | kaas | zelfstandig naamwoord
عنب | ʿnəb | druiven | zelfstandig naamwoord
تمر | tmər | dadels | zelfstandig naamwoord
لوز | lūz | amandelen | zelfstandig naamwoord
عطرية | ʿəṭriyya | kruiden | zelfstandig naamwoord
كمون | kəmmūn | komijn | zelfstandig naamwoord
صابون | ṣābūn | zeep | zelfstandig naamwoord
طري | ṭri | vers | bijvoeglijk naamwoord | Vrouwelijk: «طرية» (*ṭriyya*).
""")
gr = [
    gram("Deze en die: had, dāk, dīk",
        vb("""بشحال هاد القميجة؟ | bəšḥāl had l-qmijja? | Hoeveel kost dit overhemd?
وريني داك السباط. | wərrīni dāk ṣ-ṣəbbāṭ. | Laat me die schoenen zien.
ديك الزربية زوينة. | dīk z-zərbiyya zwīna. | Dat tapijt is mooi."""),
        tekst("*Deze* of *dit* voor een woord is altijd **«هاد» + lidwoord**. *Die* of *dat* past zich wel aan: «داك» mannelijk, «ديك» vrouwelijk, «دوك» meervoud."),
        tabel(["Los (dit is …)", "Voor een woord", "Nederlands"], [
            ["هادا كتاب|hāda ktāb", "هاد الكتاب|had l-ktāb", "dit is een boek / dit boek"], ["هادي دار|hādi dār", "هاد الدار|had d-dār", "dit is een huis / dit huis"], ["هداك راجل|hadāk rājəl", "داك الراجل|dāk r-rājəl", "dat is een man / die man"]], [0, 1]),
        waarom("«هادا» en «هادي» ken je uit les 8. Daar was het een hele zin: *dit is …* Nu hoort het bij het woord, en dan slijt het af tot *had*. Het lidwoord erachter is het signaal: *hāda ktāb* (dit **is** een boek) tegenover *had l-ktāb* (**dit** boek)."),
        letop("Vergeet het lidwoord niet. «هاد كتاب» bestaat niet.")),
    gram("Hoeveel wil je? Maten en gewichten",
        vb("""عطيني كيلو د العنب. | ʿṭīni kīlu d l-ʿnəb. | Geef me een kilo druiven.
بغيت نص كيلو د الفرماج. | bġīt nəṣṣ kīlu d l-fərmāj. | Ik wil een pond kaas.
شوية د الكمون، عافاك. | šwiyya d l-kəmmūn, ʿāfāk. | Een beetje komijn, alsjeblieft."""),
        tekst("Tussen de hoeveelheid en het product staat **«د» + lidwoord**: «جوج كيلو د البطاطا», «قرعة د الزيت», «بزاف د الناس»."),
        waarom("Het Nederlands zet hoeveelheid en product gewoon naast elkaar: *een kilo druiven*. Het Darija zegt *een kilo van de druiven*, zoals het Frans *un kilo de*. Je kent de «د» al van «تلاتة د الدراهم».")),
    gram("Afdingen in vier stappen",
        vb("""بشحال هادي؟ بميتين؟ غالية بزاف! | bəšḥāl hādi? b-myatayn? ġālya bəzzāf! | Hoeveel kost deze? Tweehonderd? Veel te duur!
نقص شوية، الله يخليك. | nqəṣ šwiyya, ḷḷāh yxəllīk. | Doe er iets af, alstublieft.
شنو آخر تمن؟ | šnu āxir taman? | Wat is de laatste prijs?
واخا، غادي ناخدها. | wāxxa, ġādi nāxudha. | Goed, ik neem hem."""),
        tekst("Vraag de prijs, schrik een beetje, vraag om korting en noem zelf een bedrag. Loop je weg en roept de verkoper je terug, dan zit je goed."),
        waarom("Afdingen is een gesprek, geen ruzie. Je toont dat je de waarde kent en de verkoper toont dat hij je graag helpt. In supermarkten, bakkerijen en cafés zijn de prijzen vast. Bied alleen als je echt wilt kopen: een geaccepteerd bod trek je niet terug.")),
    gram("Gesprek: op de souk",
        vb("""السلام عليكم. بشحال هاد البلغة؟ | s-salāmu ʿlīkum. bəšḥāl had l-bəlġa? | Goedendag. Hoeveel kosten deze sloffen?
مرحبا! بميتين وخمسين. جلد مزيان! | mərḥba! b-myatayn u xəmsīn. jəld məzyān! | Welkom! Tweehonderdvijftig. Goed leer!
لا، غالية عليا. نقص شوية. | la, ġālya ʿliya. nqəṣ šwiyya. | Nee, dat is me te duur. Doe er iets af.
شحال بغيتي تعطي؟ | šḥāl bġīti təʿṭi? | Hoeveel wil je geven?
مية وعشرين. | myya u ʿəšrīn. | Honderdtwintig.
لا أ خويا! مية وتمانين، آخر تمن. | la a xūya! myya u tmānīn, āxir taman. | Nee joh! Honderdtachtig, laatste prijs.
مية وخمسين، وناخد جوج. | myya u xəmsīn, u nāxud jūj. | Honderdvijftig, en dan neem ik er twee.
واخا، الله يربح. هاك الميكة. | wāxxa, ḷḷāh yrəbbəḥ. hāk l-mīka. | Goed, afgesproken. Hier is je tasje."""),
        letop("«الله يربح» (*ḷḷāh yrəbbəḥ*) is *moge God winst geven*: zo sluit je een koop af. Koper en verkoper zeggen het allebei.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "عنب | druiven\nتمر | dadels\nلوز | amandelen\nفرماج | kaas\nكمون | komijn"),
        ko(SK, "مول الحانوت | winkelier\nكليان | klant\nميزان | weegschaal\nكاش | contant\nآخر تمن | laatste prijs"),
        lu(SK, "نقص شوية", "Wat hoor je?", ["Doe er iets af.", "Doe er iets bij.", "Weeg het af."], "Je hoorde *nqəṣ šwiyya*."),
        mk(V, "Wat zeg je over goede vis op de markt?", ["طري", "قديم", "خاسر"], "*ṭri* is *vers*.", x="طري"),
    ]),
    ("Deze en die", [
        iv(SK, "بشحال ___ الصابون؟", "Hoeveel kost deze zeep?", ["هاد", "ديك", "دوك"], "*Deze* voor een woord: «هاد».", x="هاد"),
        iv(SK, "شفتي ___ المرا؟", "Zie je die vrouw?", ["ديك", "داك", "دوك"], "*Die* bij een vrouwelijk woord.", x="ديك"),
        mk(SK, "Wat betekent «هاد القميجة زوينة»?", ["Dit overhemd is mooi.", "Dit is een mooi overhemd.", "Die overhemden zijn mooi."], "«هاد» + lidwoord: *dit overhemd*.", x="قميجة"),
        mk(SK, "Hoe zeg je \"die kinderen\"?", ["دوك الولاد", "داك الولاد", "هادو ولاد"], "Meer dan één: «دوك».", x="دوك"),
        lu(SK, "داك الراجل بياع", "Wat hoor je?", ["Die man is verkoper.", "Deze man is verkoper.", "Die man is klant."], "*dāk r-rājəl … bəyyāʿ*."),
    ]),
    ("Hoeveelheden en afdingen", [
        iv(SK, "عطيني جوج كيلو ___ البطاطا.", "Geef me twee kilo aardappelen.", ["د", "من", "ف"], "Hoeveelheid + «د» + lidwoord.", x="كيلو"),
        od(SK, "Weeg een pond druiven voor me af, alsjeblieft.", "عبر ليا نص كيلو د العنب، عافاك.", "*Voor me*: «ليا».", ["عافاك. عبر ليا نص كيلو د العنب،"]),
        od(SK, "Deze kaas is te duur, doe er iets af.", "هاد الفرماج غالي بزاف، نقص شوية.", "Eerst de reden, dan de vraag."),
        lu(PR, "آخر تمن مية وستين درهم", "Wat is de laatste prijs?", ["160 dirham", "106 dirham", "600 dirham"], "*myya u səttīn*."),
        mk(SK, "De koop is rond. Wat zeg je?", ["الله يربح", "الله يشافيك", "بصحتك"], "Zo sluit je een koop af."),
        iv(SK, "غادي نخلص ب___، ما عنديش الكاش.", "Ik betaal met de pas, ik heb geen contant geld.", ["الكارط", "الميكة", "الميزان"], "Pas of contant.", x="كارط"),
    ]),
    ("Vertalen", [
        an(SK, "هاد التمر طري وحلو.", "had t-tmər ṭri u ḥlu.", ["deze dadels zijn vers en zoet"], "«تمر» is in het Darija enkelvoud.", x="تمر"),
        an(SK, "واش كاين شي حاجة رخيصة؟", "wāš kāyn ši ḥāja rxīṣa?", ["{is/hebt/heeft/heb} {er iets goedkoops/u iets goedkoops/je iets goedkoops/er iets goedkoop}?", "is er iets {goedkopers/goedkoper}?"], "«شي حاجة»: iets.", x="حاجة"),
        na(SK, "Hoeveel kost dit overhemd?", "{بشحال/شحال} هاد القميجة", "*bəšḥāl had l-qmijja?*", x="قميجة"),
        na(SK, "Geef me een kilo dadels.", "عطيني {/واحد ال}كيلو {د/ديال} التمر", "*ʿṭīni kīlu d t-tmər*.", x="كيلو"),
        na(SK, "die man", "{داك/هداك} الراجل", "*dāk r-rājəl*.", x="داك"),
    ]),
    ("Zelf spreken", [spreek(SK, "Speel hardop een aankoop op de souk: groet, vraag naar drie producten met *had*, koop iets per kilo en ding af op iets anders. Speel ook de verkoper.",
        """بشحال هاد اللوز؟ — تمانين درهم للكيلو. — عبر ليا نص كيلو. | bəšḥāl had l-lūz? — tmānīn dərhəm l-l-kīlu. — ʿbər liya nəṣṣ kīlu. | Hoeveel kosten deze amandelen? — Tachtig dirham per kilo. — Weeg een pond voor me af.
وديك الزربية؟ — ألف درهم. — نقص شوية، الله يخليك! | u dīk z-zərbiyya? — ʾaləf dərhəm. — nqəṣ šwiyya, ḷḷāh yxəllīk! | En dat tapijt? — Duizend dirham. — Doe er iets af, alstublieft!""",
        ["Ik gebruikte *had*, *dāk* en *dīk* met een lidwoord.", "Ik gebruikte *kīlu d l-…*", "Ik vroeg om korting en noemde een bedrag.", "Ik sloot af met *ḷḷāh yrəbbəḥ*."],
        "Oefen vooraf je getallen; op de souk gaan ze snel.")]),
]
toets = [
    ko(V, "ميكة | plastic zak\nعطرية | kruiden\nصابون | zeep\nبياع | verkoper\nنص كيلو | een pond"),
    mk(SK, "Hoe zeg je \"dit huis\"?", ["هاد الدار", "هادي دار", "هاد دار"], "«هاد» + lidwoord.", x="هاد"),
    mk(SK, "Wat betekent «هادي دار»?", ["Dit is een huis.", "dit huis", "dat huis"], "Zonder lidwoord is het een hele zin.", x="هادي"),
    mk(SK, "Wat hoort bij «شنو آخر تمن؟»", ["vragen naar de laagste prijs", "vragen naar het gewicht", "vragen of het vers is"], "*Laatste prijs*.", x="آخر تمن"),
    mk(SK, "Welk woord past: \"… الكتوبة\" (die boeken)?", ["دوك", "ديك", "داك"], "Meervoud.", x="دوك"),
    lu(SK, "بغيت كيلو د المطيشة وشوية د الكمون", "Wat koopt deze persoon?", ["tomaten en komijn", "tomaten en kaas", "uien en komijn"], "*l-maṭīša … l-kəmmūn*."),
    lu(PR, "هاد السباط بتلاتمية درهم", "Hoeveel kosten de schoenen?", ["300 dirham", "130 dirham", "200 dirham"], "*tlātmyya*: drie-honderd."),
    iv(SK, "عطيني قرعة ___ الزيت.", "Geef me een fles olie.", ["د", "ب", "مع"], "Hoeveelheid + «د».", x="زيت"),
    vv(SK, "Geef het aanwijswoord (met een woord erachter):", [("deze", "هاد", "had"), ("die (vrouwelijk)", "ديك", "dīk"), ("die (meervoud)", "دوك", "dūk")], "Alleen *die* past zich aan."),
    od(SK, "Laat me dat groene overhemd zien.", "وريني ديك القميجة الخضرة.", "«قميجة» is vrouwelijk: «ديك … الخضرة»."),
    an(SK, "مول الحانوت نقص ليا عشرين درهم.", "mūl l-ḥānūt nqəṣ liya ʿəšrīn dərhəm.", ["de winkelier deed er {twintig/20} dirham{/ voor me/ voor mij} af", "de winkelier {gaf/heeft} me {twintig/20} dirham korting{/ gegeven}"], "*nqəṣ*: hij deed eraf.", x="مول الحانوت"),
    na(SK, "Doe er iets af!", "{نقص/نقصي} {شوية/ليا شوية/ليا}", "*nqəṣ šwiyya*.", x="نقص شوية"),
    na(SK, "Dit brood is vers.", "هاد الخبز طري", "*had l-xubz ṭri*.", x="طري"),
]
les(1, 4, "L39", "Op de souk", "Afdingen en betalen", ["een ding aanwijzen met *deze* en *die*.", "zeggen hoeveel ik van iets wil.", "afdingen en een koop afsluiten."], wd, gr, oef, toets)

# ───────────────────────────── L40 ─────────────────────────────
wd = woorden(1, 4, "L40", """
كبر من | kbər mən | groter dan, ouder dan | uitdrukking
صغر من | ṣġər mən | kleiner dan, jonger dan | uitdrukking
حسن من | ḥsən mən | beter dan | uitdrukking | | أحسن من
رخص من | rxəṣ mən | goedkoper dan | uitdrukking
غلى من | ġla mən | duurder dan | uitdrukking | | غلا من;أغلى من
طول من | ṭwəl mən | langer dan | uitdrukking
بحال | b-ḥāl | zoals, net als | voorzetsel
سروال | sərwāl | broek | zelfstandig naamwoord
كسوة | kəswa | jurk | zelfstandig naamwoord
جلابة | jəllāba | djellaba | zelfstandig naamwoord | Lang gewaad met capuchon, voor mannen en vrouwen.
قفطان | qəfṭān | kaftan | zelfstandig naamwoord | Feestelijke jurk, vooral op bruiloften.
بلغة | bəlġa | leren sloffen, babouches | zelfstandig naamwoord
تقاشر | tqāšər | sokken | zelfstandig naamwoord (meervoud)
تريكو | trīku | trui, shirt | zelfstandig naamwoord
كاسكيطة | kaskīṭa | pet | zelfstandig naamwoord
صندالة | ṣəndāla | sandalen | zelfstandig naamwoord
قياس | qyās | maat | zelfstandig naamwoord | | النمرة;القياس
واسع | wāsəʿ | wijd, ruim | bijvoeglijk naamwoord
مزير | mzəyyər | strak, nauw | bijvoeglijk naamwoord
كانلبس | kanlbəs | ik draag;ik trek aan | werkwoord
جربت | jərrəbt | ik paste;ik probeerde | werkwoord
جات معايا | jāt mʿāya | het staat me goed, het past bij me | uitdrukking | Bij een mannelijk ding: «جا معايا» (*ja mʿāya*).
قطن | qṭən | katoen | zelfstandig naamwoord
جلد | jəld | leer, huid | zelfstandig naamwoord
""")
gr = [
    gram("Groter dan: kbər mən",
        vb("""خويا كبر مني. | xūya kbər mənni. | Mijn broer is ouder dan ik.
هاد السروال رخص من داك. | had s-sərwāl rxəṣ mən dāk. | Deze broek is goedkoper dan die.
القطن حسن من الپلاستيك. | l-qṭən ḥsən mən l-plāstīk. | Katoen is beter dan plastic."""),
        tekst("Vergelijken gaat met een korte vorm van het bijvoeglijk naamwoord en **«من»** (*dan*):"),
        tabel(["Gewoon", "Vergelijkend", "Nederlands"], [
            ["كبير|kbīr", "كبر من|kbər mən", "groter dan"], ["صغير|ṣġīr", "صغر من|ṣġər mən", "kleiner dan"], ["طويل|ṭwīl", "طول من|ṭwəl mən", "langer dan"], ["رخيص|rxīṣ", "رخص من|rxəṣ mən", "goedkoper dan"], ["غالي|ġāli", "غلى من|ġla mən", "duurder dan"], ["زوين، مزيان|zwīn, məzyān", "حسن من|ḥsən mən", "mooier, beter dan"]], [0, 1]),
        waarom("De lange *ī* verdwijnt en er blijven drie medeklinkers over: *k-b-r, ṣ-ġ-r, ṭ-w-l*. Die vorm verandert **niet** voor man, vrouw of groep: *xti kbər mənni*. En «من» is letterlijk *vanaf*: groot, gemeten vanaf mij."),
        letop("*Goed* is in elke taal onregelmatig: *goed – beter*, *məzyān – ḥsən*.")),
    gram("Dan ik, dan jij: mənni, mənnək",
        vb("""نتي حسن مني ف الدارجة. | nti ḥsən mənni f d-dārija. | Jij bent beter dan ik in Darija.
بنتي طول منها. | bənti ṭwəl mənha. | Mijn dochter is langer dan zij."""),
        tabel(["Wie", "Darija", "Wie", "Darija"], [
            ["dan ik", "مني|mənni", "dan wij", "منا|mənna"], ["dan jij", "منك|mənnək", "dan jullie", "منكم|mənkum"], ["dan hij", "منو|mənnu", "dan zij (groep)", "منهم|mənhum"], ["dan zij", "منها|mənha", "", ""]], [1, 3]),
        waarom("Weer hetzelfde rijtje uitgangen, nu aan «من». De *n* klinkt dubbel voor een klinker (*mənni, mənnək*), zodat hij niet verdwijnt.")),
    gram("Net zo, minder en het meest",
        vb("""هاد الكسوة بحال ديك. | had l-kəswa b-ḥāl dīk. | Deze jurk is net als die.
كريم ماشي طول مني. | Karīm māši ṭwəl mənni. | Karim is niet langer dan ik.
هادا أحسن مطعم ف كازا. | hāda ʾaḥsən məṭʿəm f kāza. | Dit is het beste restaurant van Casablanca."""),
        tekst("*Net als* is «بحال». *Minder … dan* omzeil je met «ماشي»: *niet langer dan*. Het **meest** maak je met *a-* ervoor en het woord erachter: «أحسن مطعم», «أكبر دار» (*het grootste huis*)."),
        waarom("Een apart woord voor *minder* heb je zelden nodig. Is de ene niet groter, dan is de andere het wel: je draait de zin om.")),
    gram("Gesprek: in de kledingwinkel",
        vb("""بغيت هاد السروال. شنو القياس؟ | bġīt had s-sərwāl. šnu l-qyās? | Ik wil deze broek. Welke maat is het?
ربعين. بغيتي تجربو؟ | rəbʿīn. bġīti tjərrbu? | Veertig. Wil je hem passen?
إييه… مزير عليا. واش كاين كبر منو؟ | iyyəh… mzəyyər ʿliya. wāš kāyn kbər mənnu? | Ja… Hij zit me te strak. Is er een grotere?
هاك تنين وربعين. جا معاك! | hāk tnīn u rəbʿīn. ja mʿāk! | Hier is tweeënveertig. Hij staat je goed!
حسن، ولكن غلى من لاخر. | ḥsən, walākin ġla mən l-āxur. | Beter, maar hij is duurder dan de andere.
حيت قطن. غادي ندير ليك تمن مزيان. | ḥīt qṭən. ġādi ndīr līk taman məzyān. | Omdat het katoen is. Ik maak een goede prijs voor je.
واخا، غادي ناخدو. | wāxxa, ġādi nāxdu. | Goed, ik neem hem."""),
        letop("«عليا» bij kleding is *voor mij*: «مزير عليا» (*te strak voor mij*), «كبير عليا» (*te groot voor mij*). *Te* heeft geen eigen woord.")),
]
oef = [
    ("Woorden herkennen", [
        ko(KL, "سروال | broek\nكسوة | jurk\nتقاشر | sokken\nتريكو | trui\nكاسكيطة | pet"),
        ko(KL, "قياس | maat\nواسع | wijd\nمزير | strak\nقطن | katoen\nجلد | leer"),
        lu(KL, "جلابة", "Wat hoor je?", ["djellaba", "kaftan", "sloffen"], "Je hoorde «جلابة» (*jəllāba*)."),
        mk(KL, "Wat draagt een vrouw vaak op een bruiloft?", ["قفطان", "كاسكيطة", "تقاشر"], "Een kaftan.", x="قفطان"),
    ]),
    ("Groter, kleiner, beter", [
        vv(VG, "Maak de vergelijkende vorm (met «من»):", [("كبير", "كبر من", "kbər mən"), ("صغير", "صغر من", "ṣġər mən"), ("طويل", "طول من", "ṭwəl mən"), ("رخيص", "رخص من", "rxəṣ mən")], "De lange *ī* valt weg."),
        iv(VG, "ختي ___ مني.", "Mijn zus is ouder dan ik.", ["كبر", "كبيرة", "كبار"], "De vorm verandert niet voor een vrouw.", x="كبر من"),
        iv(VG, "الطوموبيل غلى ___ البيسكليت.", "De auto is duurder dan de fiets.", ["من", "على", "بحال"], "*Dan* is «من».", x="غلى من"),
        mk(VG, "Hoe zeg je \"beter dan jij\"?", ["حسن منك", "مزيان منك", "حسن مني"], "*ḥsən mənnək*.", x="حسن من"),
        mk(VG, "Ik ben 1.80, Karim is 1.70. Welke zin klopt?", ["أنا طول من كريم", "كريم طول مني", "أنا صغر من كريم"], "Langer dan Karim.", x="طول من"),
        lu(VG, "هاد القهوة رخص من ديك", "Wat hoor je?", ["Dit café is goedkoper dan dat.", "Dit café is duurder dan dat.", "Dit café is beter dan dat."], "*rxəṣ mən*: goedkoper dan."),
    ]),
    ("Passen en kopen", [
        iv(KL, "هاد السروال مزير، بغيت واحد ___ منو.", "Deze broek is strak, ik wil een grotere.", ["كبر", "صغر", "بحال"], "*Groter dan deze*.", x="مزير"),
        iv(KL, "هاد التريكو ___ داك.", "Deze trui is net als die.", ["بحال", "من", "حسن"], "*Net als*: «بحال».", x="بحال"),
        od(KL, "Ik paste de jurk, maar ze is te wijd voor me.", "جربت الكسوة، ولكن واسعة عليا.", "*Te … voor me*: «عليا»."),
        od(KL, "Heb je deze djellaba in een andere kleur?", "واش عندك هاد الجلابة ف لون آخر؟", "«لون آخر»: een andere kleur."),
    ]),
    ("Vertalen", [
        an(VG, "السيمانة الجاية حسن من غدا.", "s-sīmāna j-jāyya ḥsən mən ġədda.", ["volgende week is beter dan morgen"], "«حسن من»: beter dan.", x="حسن من"),
        an(KL, "ف العرس لبست القفطان والبلغة.", "f l-ʿərs lbəst l-qəfṭān u l-bəlġa.", ["op de bruiloft {droeg ik/had ik} {de/een} kaftan en {de/} {sloffen/babouches/leren sloffen}{/ aan}"], "*lbəst*: ik droeg.", x="بلغة"),
        na(VG, "Mijn broer is ouder dan ik.", "خويا {كبر/أكبر} مني", "*xūya kbər mənni*.", x="كبر من"),
        na(VG, "Dit huis is kleiner.", "هاد الدار {صغر/أصغر}{/ من ديك/ من هديك}", "*had d-dār ṣġər*.", x="صغر من"),
        na(KL, "Ik wil deze broek passen.", "{/أنا }بغيت نجرب هاد السروال", "*bġīt njərrəb had s-sərwāl*.", x="سروال"),
    ]),
    ("Zelf spreken", [spreek(VG, "Vergelijk hardop drie familieleden (leeftijd, lengte) en drie dingen (prijs, grootte). Speel daarna een gesprek in een kledingwinkel waarin iets niet past.",
        """ختي صغر مني، ولكن طول مني! | xti ṣġər mənni, walākin ṭwəl mənni! | Mijn zus is jonger dan ik, maar langer!
هاد السباط صغير عليا. واش كاين كبر منو؟ | had ṣ-ṣəbbāṭ ṣġīr ʿliya. wāš kāyn kbər mənnu? | Deze schoenen zijn te klein voor me. Is er een grotere maat?""",
        ["Ik maakte zes vergelijkingen met *mən*.", "Ik gebruikte *mənni, mənnək* of *mənha*.", "Ik gebruikte *b-ḥāl*.", "Ik zei dat iets te groot of te klein was met *ʿliya*."],
        "Kijk om je heen en vergelijk steeds twee dingen. Dat kan overal, ook in de trein.")]),
]
toets = [
    ko(KL, "بلغة | leren sloffen\nصندالة | sandalen\nقميجة | overhemd\nكانلبس | ik draag\nجربت | ik paste"),
    mk(KL, "Wat zegt de verkoper als iets je goed staat?", ["جا معاك", "مزير عليك", "رخص منك"], "*Het past bij je.*", x="جات معايا"),
    mk(VG, "Wat is de vergelijkende vorm van «مزيان»?", ["حسن", "مزين", "زوين"], "Onregelmatig, zoals *goed – beter*.", x="حسن من"),
    mk(VG, "Welke zin is goed?", ["بنتي كبر من ولدي", "بنتي كبيرة من ولدي", "بنتي كبرة من ولدي"], "De vorm blijft gelijk voor een vrouw.", x="كبر من"),
    mk(VG, "Hoe zeg je \"het beste restaurant\"?", ["أحسن مطعم", "المطعم مزيان", "مطعم حسن من"], "*a-* ervoor, het woord erachter.", x="مطعم"),
    lu(VG, "نتا طول منو", "Wat hoor je?", ["Jij bent langer dan hij.", "Hij is langer dan jij.", "Jij bent langer dan zij."], "*mənnu*: dan hij."),
    lu(KL, "هاد السروال واسع بزاف", "Wat is er met de broek?", ["te wijd", "te strak", "te duur"], "*wāsəʿ*: wijd."),
    iv(VG, "هاد الدار ___ من دارنا.", "Dit huis is duurder dan ons huis.", ["غلى", "رخص", "غالية"], "*ġla mən*.", x="غلى من"),
    vv(VG, "Zeg het met «كبر» (ouder dan …):", [("ouder dan ik", "كبر مني", "kbər mənni"), ("ouder dan jij", "كبر منك", "kbər mənnək"), ("ouder dan zij (één vrouw)", "كبر منها", "kbər mənha")], "*mən* + uitgang."),
    od(VG, "Mijn oma is ouder dan mijn opa.", "جداتي كبر من جدي.", "«كبر من» verandert niet."),
    an(VG, "التران حسن من الطوبيس، ولكن غلى منو.", "t-trān ḥsən mən ṭ-ṭūbīs, walākin ġla mənnu.", ["de trein is beter dan de bus{,/} maar {/hij is /ook }duurder{/ dan de bus/ dan die}"], "*mənnu*: dan hij.", x="تران"),
    na(VG, "Jij bent beter dan ik.", "{نتا/نتي} {حسن/أحسن} مني", "*nta ḥsən mənni*.", x="حسن من"),
    na(VG, "Deze is goedkoper dan die.", ["{هادا/هادي} رخص من {هداك/هديك/داك/ديك}"], "*hāda rxəṣ mən hadāk*.", x="رخص من"),
]
les(1, 4, "L40", "Kleding en maten", "Passen, kopen en vergelijken", ["kleding passen en kopen.", "twee dingen of mensen vergelijken.", "zeggen dat iets te groot of te klein is."], wd, gr, oef, toets)

# ───────────────────────────── H10 ─────────────────────────────
gr = [
    gram("Overzicht: één rijtje, vijf plekken",
        tabel(["Wie", "Hij zag …", "Aan …", "Dan …"], [
            ["ik, mij", "شافني|šāfni", "ليا|liya", "مني|mənni"], ["jij, jou", "شافك|šāfək", "ليك|līk", "منك|mənnək"], ["hij, hem", "شافو|šāfu", "ليه|lih", "منو|mənnu"], ["zij, haar", "شافها|šāfha", "ليها|līha", "منها|mənha"], ["wij, ons", "شافنا|šāfna", "لينا|līna", "منا|mənna"], ["jullie", "شافكم|šāfkum", "ليكم|līkum", "منكم|mənkum"], ["zij, hen", "شافهم|šāfhum", "ليهم|līhum", "منهم|mənhum"]], [1, 2, 3]),
        waarom("Voeg daar *ʿəndi* en *dyāli* uit de eerste helft van het jaar bij, en je hebt vijf rijtjes met steeds dezelfde uitgangen. Eén keer goed leren, vijf keer gebruiken. Alleen *mij* wisselt: *-i, -ya* of *-ni*.")),
    gram("Direct of met l-?",
        tabel(["Direct aan het werkwoord", "Met l-"], [
            ["شفتها|šəftha", "قلت ليها|qəlt līha"], ["كانعرفو|kanʿərfu", "عطيت ليه|ʿṭīt lih"], ["توحشتك|twəḥḥəštək", "صيفطت ليك|ṣīfəṭt līk"], ["عاونتهم|ʿāwənthum", "حكيت ليهم|ḥkīt līhum"]], [0, 1]),
        waarom("Links **overkomt** het de persoon: gezien, gekend, geholpen worden. Rechts **krijgt** de persoon iets: woorden, een ding, een bericht.")),
    gram("Een volledig gesprek",
        vb("""شفتي نادية؟ شرات كسوة جديدة. | šəfti Nādya? šrāt kəswa jdīda. | Heb je Nadia gezien? Ze heeft een nieuwe jurk gekocht.
إييه، وراتها ليا. زوينة بزاف! | iyyəh, wərrātha liya. zwīna bəzzāf! | Ja, ze heeft hem me laten zien. Heel mooi!
قالت ليك بشحال شراتها؟ | qālət līk bəšḥāl šrātha? | Heeft ze je verteld voor hoeveel ze hem heeft gekocht?
بتلاتمية. مول الحانوت نقص ليها. | b-tlātmyya. mūl l-ḥānūt nqəṣ līha. | Driehonderd. De winkelier heeft er iets af gedaan voor haar.
أنا شفت ديك الكسوة ف حانوت آخر، رخص منها! | āna šəft dīk l-kəswa f ḥānūt āxur, rxəṣ mənha! | Ik heb die jurk in een andere winkel gezien, goedkoper!
ما تقوليهاش ليها! | ma tqūlīhāš līha! | Zeg dat maar niet tegen haar!"""),
        letop("«تلاتمية» (*tlātmyya*) is 300, «ربعمية» 400, «خمسمية» 500. Je plakt *-myya* achter het getal.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "سر | geheim\nقياس | maat\nعنوان | adres\nعطرية | kruiden\nجلد | leer"),
        ko(V, "صيفطت | ik stuurde\nجربت | ik paste\nحطيت | ik legde neer\nشرحت | ik legde uit\nكانلبس | ik draag"),
        lu(SK, "عبر ليا كيلو د اللوز", "Wat hoor je?", ["Weeg een kilo amandelen voor me af.", "Geef me een kilo druiven.", "Weeg een pond amandelen voor me af."], "*kīlu d l-lūz*."),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["ميزان", "سروال", "تريكو"], "«ميزان» is een weegschaal; de andere twee draag je.", x="ميزان"),
    ]),
    ("De juiste vorm", [
        vv(HH, "Zeg het met «كانعرف» (ik ken …):", [("ik ken je", "كانعرفك", "kanʿərfək"), ("ik ken haar", "كانعرفها", "kanʿrəfha"), ("ik ken hen", "كانعرفهم", "kanʿrəfhum")], "*-ək, -ha, -hum*."),
        iv(AW, "با، شفت خويا وقلت ___ الحقيقة.", "Papa, ik zag mijn broer en zei hem de waarheid.", ["ليه", "ليك", "ليهم"], "*Tegen hem*.", x="ليه"),
        iv(HH, "فين الولاد؟ ___ ف الجردة.", "Waar zijn de kinderen? Ik zag ze in de tuin.", ["شفتهم", "شفت ليهم", "شافوهم"], "Direct: *-hum*.", x="شفتهم"),
        mk(AW, "Welke zin betekent \"Ik gaf haar de jas\"?", ["عطيت ليها الجاكيطة", "عطيت الجاكيطة ديالها", "شفتها ف الجاكيطة"], "*līha*: aan haar.", x="ليها"),
        mk(VG, "Welke zin is goed?", ["الطيارة غلى من التران", "الطيارة غالية من التران", "الطيارة غلى بحال التران"], "Vergelijken: *ġla mən*.", x="غلى من"),
    ]),
    ("Op de markt", [
        iv(SK, "___ البلغة حسن من ديك.", "Deze sloffen zijn beter dan die.", ["هاد", "هادي", "دوك"], "*Deze* voor een woord: «هاد».", x="هاد"),
        lu(SK, "ما كانبيعش بالكارط، غير كاش", "Wat zegt de verkoper?", ["alleen contant", "alleen met de pas", "geen korting"], "*ġīr kāš*."),
        od(SK, "Ik paste de schoenen en heb ze gekocht.", "جربت السباط وشريتو.", "«سباط» is enkelvoud mannelijk: *-u*."),
        od(HH, "Mijn oma heb ik lang niet gezien.", "جداتي ما شفتهاش هادي شحال.", "*ma šəfthāš hādi šḥāl*.", ["هادي شحال. ما شفتهاش جداتي"]),
    ]),
    ("Vertalen", [
        an(HH, "نسيت التيليفون ف الدار، خليتو فوق الطبلة.", "nsīt t-tilifūn f d-dār, xəllītu fūq ṭ-ṭəbla.", ["ik {ben/heb/vergat} {mijn/de} telefoon {thuis vergeten/thuis}{,/} ik {heb/liet} hem op {/de }tafel {laten liggen/gelaten/liggen/achtergelaten}"], "*-u*: hem.", x="خليت"),
        an(VG, "الماكلة ديال مك حسن من المطعم.", "l-mākla dyāl mmək ḥsən mən l-məṭʿəm.", ["het eten van {je/jouw} moeder is beter dan {het/in het/dat van het} restaurant"], "Een compliment dat altijd goed valt.", x="حسن من"),
        na(HH, "Ik heb hen gezien.", "{/أنا }شفتهم", "*šəfthum*.", x="شفتهم"),
        na(AW, "Laat me zien!", "{وريني/وري ليا}", "*wərrīni*.", x="وريت"),
        na(VG, "Hij is langer dan jij.", "{/هو }{طول/أطول} منك", "*huwa ṭwəl mənnək*.", x="طول من"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel hardop over een middag winkelen met iemand: wat jullie zagen, wat je paste, wat de verkoper tegen je zei en wat je kocht. Minstens tien zinnen.",
        """مشيت مع ختي للسوق. شفنا واحد الجلابة، جربتها ختي. | mšīt mʿa xti l-s-sūq. šəfna wāḥəd j-jəllāba, jərrbətha xti. | Ik ging met mijn zus naar de markt. We zagen een djellaba en mijn zus paste hem.
البياع قال لينا: ربعمية! قلت ليه: نقص شوية. ف اللخر خديناها. | l-bəyyāʿ qāl līna: rəbʿmyya! qəlt lih: nqəṣ šwiyya. f l-ləxxər xdīnāha. | De verkoper zei: vierhonderd! Ik zei: doe er iets af. Uiteindelijk namen we hem.""",
        ["Ik gebruikte vier keer *-u, -ha* of *-hum* aan een werkwoord.", "Ik gebruikte drie keer *liya, lih, līna*.", "Ik maakte twee vergelijkingen.", "Ik gebruikte *had* of *dīk* met een lidwoord."],
        "Luister je opname terug en let op één ding: herhaalde je een woord dat ook *-u* of *-ha* had kunnen zijn?")]),
]
toets = [
    ko(V, "نصيحة | advies\nكاش | contant\nقطن | katoen\nطري | vers\nمزير | strak"),
    mk(HH, "Wat betekent «عاونوني»?", ["ze hielpen mij", "ik hielp hen", "we hielpen hem"], "*ʿāwnu* + *-ni*.", x="عاوني"),
    mk(AW, "Hoe zeg je \"Hij stuurde ons een foto\"?", ["صيفط لينا تصويرة", "صيفطنا تصويرة", "صيفط ليهم تصويرة"], "*līna*: aan ons. «صيفطنا» is *wij stuurden*.", x="لينا"),
    mk(SK, "Hoe zeg je \"die winkel\"?", ["داك الحانوت", "هاد الحانوت", "هداك حانوت"], "*dāk* + lidwoord.", x="داك"),
    mk(VG, "Wat betekent «بحال بحال»?", ["precies hetzelfde", "beter en beter", "helemaal anders"], "Letterlijk: *zoals zoals*.", x="بحال"),
    lu(HH, "ما كانعرفهاش", "Wat hoor je?", ["Ik ken haar niet.", "Ik ken hem niet.", "Zij kent me niet."], "*-hā-š*."),
    lu(AW, "سلم ليا على الواليدين", "Wat vraagt deze persoon?", ["de ouders de groeten te doen", "de ouders te bellen", "de ouders iets te geven"], "*səlləm ʿla*: de groeten doen."),
    iv(HH, "هاد القفطان زوين. فين ___؟", "Deze kaftan is mooi. Waar heb je hem gekocht?", ["شريتيه", "شريتيها", "شريتي ليه"], "*-ti* + *-h*: jij … hem.", x="شريتو"),
    iv(SK, "بغيت نص كيلو ___ الزيتون.", "Ik wil een pond olijven.", ["د", "ل", "هاد"], "Hoeveelheid + «د».", x="نص كيلو"),
    vv(AW, "Geef de vorm van \"aan\":", [("aan haar", "ليها", "līha"), ("aan jou", "ليك", "līk"), ("aan hen", "ليهم", "līhum")], "*l-* + uitgang."),
    vv(VG, "Maak de vergelijkende vorm (met «من»):", [("غالي", "غلى من", "ġla mən"), ("مزيان", "حسن من", "ḥsən mən"), ("طويل", "طول من", "ṭwəl mən")], "Kort, en gelijk voor iedereen."),
    od(AW, "De dokter legde het mij goed uit.", "الطبيب شرح ليا مزيان.", "*šrəḥ liya*.", ["شرح ليا الطبيب مزيان."]),
    an(HH, "خالتي؟ شفناها البارح وعطينا ليها الهدية.", "xālti? šəfnāha l-bārəḥ u ʿṭīna līha l-hdiyya.", ["mijn tante? {we/wij} {zagen haar gisteren en gaven haar het cadeau/hebben haar gisteren gezien en haar het cadeau gegeven/hebben haar gisteren gezien en het cadeau gegeven}"], "Eerst direct (*-ha*), dan met *l-*.", x="هدية"),
    na(HH, "Ik mis je.", "{/أنا }{توحشتك/كانتوحشك}", "*twəḥḥəštək*.", x="توحشتك"),
]
les(1, 4, "H10", "Herhaling blok 10", "Aangehechte voornaamwoorden, souk en vergelijken", ["*mij, jou, hem, haar* op de goede plek zetten.", "kopen, passen en afdingen.", "mensen en dingen vergelijken."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 37 tot en met 40 in je flashcards; hieronder komen ze door elkaar terug.")
