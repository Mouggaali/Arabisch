"""Darija, jaar 1 periode 2 blok 5: L17 t/m L20 en H05.  Gebruik: py tools/darija/p2_blok5.py (na werkwoorden_p2.py)"""
from dlib import *
tags(da_prijzen="Prijzen", da_heden="Tegenwoordige tijd", da_niet_heden="Tegenwoordige tijd ontkennen", da_dagelijks="Je dag vertellen")
V, D, T, KN, E = "da-woorden", "da-gesprek", "da-getallen", "da-kayn", "da-hebben"
PR, HD, NH, DG = "da-prijzen", "da-heden", "da-niet-heden", "da-dagelijks"

# ───────────────────────────── L17 ─────────────────────────────
wd = woorden(1, 2, "L17", """
حضاش | ḥḍāš | elf | telwoord | | حداش
طناش | ṭnāš | twaalf | telwoord | | تناش
تلطاش | təlṭāš | dertien | telwoord | | تلتاش;ثلطاش
ربعطاش | rbəʿṭāš | veertien | telwoord
خمسطاش | xəmsṭāš | vijftien | telwoord
سطاش | səṭṭāš | zestien | telwoord
سبعطاش | sbəʿṭāš | zeventien | telwoord
تمنطاش | tmənṭāš | achttien | telwoord | | ثمنطاش
تسعطاش | tsəʿṭāš | negentien | telwoord
عشرين | ʿəšrīn | twintig | telwoord
تلاتين | tlātīn | dertig | telwoord | | ثلاثين
ربعين | rəbʿīn | veertig | telwoord | | أربعين
خمسين | xəmsīn | vijftig | telwoord
ستين | səttīn | zestig | telwoord
سبعين | səbʿīn | zeventig | telwoord
تمانين | tmānīn | tachtig | telwoord | | ثمانين
تسعين | təsʿīn | negentig | telwoord
مية | myya | honderd | telwoord | | ميا;مئة
بشحال؟ | bəšḥāl? | hoeveel kost het?;voor hoeveel? | vraagwoord
ريال | ryāl | ryal (5 centiem) | zelfstandig naamwoord | 20 ryal is 1 dirham. Oudere mensen en de markt rekenen vaak nog in ryal.
تمن | taman | prijs | zelfstandig naamwoord | | ثمن
صرف | ṣərf | wisselgeld | zelfstandig naamwoord
""")
gr = [
    gram("Elf tot en met negentien: -ṭāš",
        vb("""حضاش، طناش، تلطاش | ḥḍāš, ṭnāš, təlṭāš | elf, twaalf, dertien
عندي خمسطاش كتاب. | ʿəndi xəmsṭāš ktāb. | Ik heb vijftien boeken."""),
        tekst("De getallen 11 tot en met 19 eindigen allemaal op **-āš**, meestal **-ṭāš**. Aan het begin hoor je het getal dat je al kent:"),
        tabel(["Getal", "Darija", "Getal", "Darija"], [
            ["11", "حضاش|ḥḍāš", "16", "سطاش|səṭṭāš"], ["12", "طناش|ṭnāš", "17", "سبعطاش|sbəʿṭāš"], ["13", "تلطاش|təlṭāš", "18", "تمنطاش|tmənṭāš"], ["14", "ربعطاش|rbəʿṭāš", "19", "تسعطاش|tsəʿṭāš"], ["15", "خمسطاش|xəmsṭāš", "", ""]], [1, 3]),
        waarom("*-ṭāš* is een samengeperst woord voor *tien*, net als ons *-tien* in *vijftien*. Het principe is dus hetzelfde: *vijf-tien*, *xəms-ṭāš*. Alleen 11 en 12 zijn onregelmatig, en ook dat ken je: *elf* en *twaalf*."),
        letop("Vanaf 11 staat het ding in het **enkelvoud**: «خمسطاش كتاب», letterlijk *vijftien boek*. Je hoort er in snelle spraak een *-l* of *-r* tussen: *xəmsṭāšəl dərhəm*. Die hoef je zelf niet te zeggen.")),
    gram("Tientallen en alles ertussen",
        vb("""خمسة وعشرين | xəmsa u ʿəšrīn | vijfentwintig
تنين وتلاتين | tnīn u tlātīn | tweeëndertig
تسعود وتسعين | təsʿūd u təsʿīn | negenennegentig"""),
        tekst("De tientallen eindigen op **-īn**. Daartussen zeg je eerst de eenheid, dan «و» (*en*), dan het tiental."),
        waarom("Goed nieuws voor Nederlanders: dit is exact onze volgorde. *Vijf-en-twintig* is *xəmsa u ʿəšrīn*. Een Engelsman of Fransman moet hier omdenken, jij niet."),
        letop("In samengestelde getallen is twee niet «جوج» maar «تنين» (*tnīn*): «تنين وعشرين» (22). Los blijft het «جوج».")),
    gram("Wat kost het?",
        vb("""بشحال هاد السباط؟ | bəšḥāl had ṣ-ṣəbbāṭ? | Hoeveel kosten deze schoenen?
بمية وخمسين درهم. | b-myya u xəmsīn dərhəm. | Honderdvijftig dirham.
غالي بزاف! | ġāli bəzzāf! | Heel duur!"""),
        tekst("«بشحال؟» bestaat uit «ب» (*met, voor*) en «شحال» (*hoeveel*): *voor hoeveel?* Het antwoord begint vaak met dezelfde «ب»: «بعشرين درهم» (*voor twintig dirham*)."),
        waarom("Zowel de vraag als het antwoord gebruikt *b-*. Het Nederlands kan dat ook: *voor hoeveel? Voor twintig euro.* Het lijmwoordje «د» uit les 9 vervalt na 10: *ʿəšra d d-drāhəm*, maar *ʿəšrīn dərhəm*."),
        letop("«هاد» (*had*) met een lidwoord is *deze*: «هاد السباط». Je ziet het hier voor het eerst; later in het jaar oefen je het uitgebreid.")),
    gram("Gesprek: op de markt",
        vb("""السلام عليكم. بشحال الليمون؟ | s-salāmu ʿlīkum. bəšḥāl l-līmūn? | Goedendag. Hoeveel kosten de sinaasappels?
بتمنية د الدراهم. | b-tmənya d d-drāhəm. | Acht dirham.
وهاد الجاكيطة؟ | u had j-jākīṭa? | En deze jas?
بميتين درهم. | b-myatayn dərhəm. | Tweehonderd dirham.
لا، غالية بزاف. عندي غير مية وتلاتين. | la, ġālya bəzzāf. ʿəndi ġīr myya u tlātīn. | Nee, veel te duur. Ik heb maar honderddertig.
واخا، مية وخمسين. | wāxxa, myya u xəmsīn. | Oké, honderdvijftig."""),
        letop("«ميتين» (*myatayn*) is *tweehonderd*. «واخا» (*wāxxa*) is *oké*. Afdingen hoort erbij; doe het met een glimlach.")),
]
oef = [
    ("Getallen herkennen", [
        ko(T, "حضاش | 11\nطناش | 12\nخمسطاش | 15\nتمنطاش | 18\nتسعطاش | 19"),
        ko(T, "عشرين | 20\nربعين | 40\nستين | 60\nتمانين | 80\nمية | 100"),
        lu(T, "سبعطاش", "Welk getal hoor je?", ["17", "70", "7"], "*-ṭāš*: zeventien."),
        lu(T, "سبعين", "Welk getal hoor je?", ["70", "17", "90"], "*-īn*: zeventig."),
        lu(T, "خمسة وتلاتين", "Welk getal hoor je?", ["35", "53", "30"], "Eerst de eenheid: vijf-en-dertig."),
    ]),
    ("Getallen maken", [
        vv(T, "Schrijf voluit:", [("13", "تلطاش", "təlṭāš"), ("16", "سطاش", "səṭṭāš"), ("30", "تلاتين", "tlātīn"), ("50", "خمسين", "xəmsīn")], "Tien-getallen op *-ṭāš*, tientallen op *-īn*."),
        iv(T, "خمسة ___ عشرين", "25", ["و", "د", "ب"], "Vijf **en** twintig.", x="عشرين"),
        mk(T, "Hoe zeg je 22?", ["تنين وعشرين", "جوج وعشرين", "عشرين وجوج"], "In samengestelde getallen is twee *tnīn*.", x="عشرين"),
        mk(T, "Hoe zeg je 64?", ["ربعة وستين", "ستة وربعين", "ستين وربعة"], "Eenheid eerst: vier-en-zestig.", x="ستين"),
        od(T, "Er zijn dertig studenten in de klas.", "كاينين تلاتين طالب ف القسم.", "Na 11 en hoger staat het ding in het enkelvoud."),
    ]),
    ("Prijzen", [
        mk(PR, "Je wilt weten wat iets kost. Wat vraag je?", ["بشحال؟", "فين؟", "ديالمن؟"], "*Voor hoeveel?*", x="بشحال؟"),
        lu(PR, "بخمسة وربعين درهم", "Welke prijs hoor je?", ["45 dirham", "54 dirham", "40 dirham"], "*xəmsa u rəbʿīn*."),
        iv(PR, "الخبز ___ جوج دراهم.", "Het brood kost twee dirham.", ["ب", "ف", "من"], "*Voor* twee dirham: «ب».", x="بشحال؟"),
        mk(PR, "Hoeveel dirham is 20 «ريال»?", ["1", "2", "20"], "Eén ryal is 5 centiem.", x="ريال"),
        od(PR, "Hoeveel kost de zwarte jas?", "بشحال الجاكيطة الكحلة؟", "Vraagwoord eerst, geen werkwoord."),
    ]),
    ("Vertalen", [
        an(PR, "التمن غالي بزاف.", "t-taman ġāli bəzzāf.", ["de prijs is {heel/erg/te/veel te} {hoog/duur}"], "Letterlijk: *de prijs is heel duur*.", x="تمن"),
        an(PR, "واش عندك الصرف؟", "wāš ʿəndək ṣ-ṣərf?", ["heb {je/jij} {wisselgeld/kleingeld}?"], "«صرف» is *wisselgeld*.", x="صرف"),
        na(PR, "Hoeveel kost het brood?", "{بشحال/شحال} الخبز", "*bəšḥāl l-xubz?*", x="بشحال؟"),
        na(T, "twintig dirham", "{/ب}عشرين درهم", "*ʿəšrīn dərhəm*: zonder «د» en in het enkelvoud.", x="عشرين"),
        na(T, "honderd", "{مية/ميا/مئة}", "*myya*.", x="مية"),
    ]),
    ("Zelf spreken", [spreek(PR, "Speel hardop een gesprek op de markt. Vraag drie prijzen, zeg dat iets te duur is en spreek een lagere prijs af. Speel beide rollen.",
        """بشحال هاد السباط؟ بميتين درهم. | bəšḥāl had ṣ-ṣəbbāṭ? b-myatayn dərhəm. | Hoeveel kosten deze schoenen? Tweehonderd dirham.
غالي! مية وعشرين؟ لا، مية وستين. واخا! | ġāli! myya u ʿəšrīn? la, myya u səttīn. wāxxa! | Duur! Honderdtwintig? Nee, honderdzestig. Oké!""",
        ["Ik vroeg drie prijzen met *bəšḥāl*.", "Ik noemde minstens vier getallen boven de tien.", "Ik zei de eenheid vóór het tiental.", "Ik zei dat iets duur was en sloot af met een prijs."],
        "Lees thuis de prijzen in een reclamefolder hardop voor. Dat is de beste getallentraining.")]),
]
toets = [
    ko(T, "ربعطاش | 14\nسطاش | 16\nتلاتين | 30\nسبعين | 70\nتسعين | 90"),
    mk(T, "Hoe zeg je 47?", ["سبعة وربعين", "ربعة وسبعين", "سبعطاش"], "Zeven-en-veertig.", x="ربعين"),
    mk(T, "Welk woord past: \"ʿəšrīn …\" (boek)?", ["كتاب", "كتوبة", "د الكتوبة"], "Na 10 staat het ding in het enkelvoud.", x="عشرين"),
    mk(V, "Wat betekent «صرف»?", ["wisselgeld", "prijs", "honderd"], "*ṣərf*.", x="صرف"),
    mk(T, "Wat is «جوج» in het getal 82?", ["تنين", "جوج", "طناش"], "*tnīn u tmānīn*.", x="تمانين"),
    lu(T, "تسعة وستين", "Welk getal hoor je?", ["69", "96", "19"], "*Negen-en-zestig*. Naast «تسعود» hoor je hier vaak de korte vorm *təsʿa*."),
    lu(PR, "بمية وعشرين درهم", "Welke prijs hoor je?", ["120 dirham", "100 dirham", "102 dirham"], "*myya u ʿəšrīn*."),
    iv(T, "تلاتة ___ خمسين", "53", ["و", "ب", "د"], "Drie **en** vijftig.", x="خمسين"),
    vv(T, "Schrijf voluit:", [("12", "طناش", "ṭnāš"), ("15", "خمسطاش", "xəmsṭāš"), ("80", "تمانين", "tmānīn")], "Kijk naar de tabellen van les 17."),
    od(PR, "Dit horloge kost negentig dirham.", "هاد المگانة بتسعين درهم.", "Ding + «ب» met de prijs."),
    an(PR, "بشحال التيليفون الجديد؟", "bəšḥāl t-tilifūn j-jdīd?", ["{hoeveel/wat} kost de nieuwe telefoon?", "hoe duur is de nieuwe telefoon?"], "*Voor hoeveel?*", x="بشحال؟"),
    na(T, "vijftien", "{خمسطاش/خمسطاشر}", "*xəmsṭāš*.", x="خمسطاش"),
    na(PR, "vijftig dirham", "{/ب}خمسين درهم", "*xəmsīn dərhəm*.", x="خمسين"),
]
les(1, 2, "L17", "Getallen 11–100 en prijzen", "Naar een prijs vragen en hem verstaan", ["tellen tot honderd.", "vragen wat iets kost en het antwoord verstaan.", "op een eenvoudige manier afdingen."], wd, gr, oef, toets)

# ───────────────────────────── L18 ─────────────────────────────
wd = woorden(1, 2, "L18", """
كانفيق | kanfīq | ik word wakker | werkwoord
كاننوض | kannūḍ | ik sta op | werkwoord
كانغسل | kanġsəl | ik was;ik was me | werkwoord
كانفطر | kanfṭər | ik ontbijt | werkwoord
كانخرج | kanxrəj | ik ga de deur uit | werkwoord
كانمشي | kanmši | ik ga | werkwoord
كانخدم | kanxdəm | ik werk | werkwoord
كانقرا | kanqra | ik lees;ik studeer | werkwoord
كانكتب | kanktəb | ik schrijf | werkwoord
كاناكل | kanākul | ik eet | werkwoord
كانشرب | kanšrəb | ik drink | werkwoord
كانرجع | kanrjəʿ | ik kom terug | werkwoord
كانطيب | kanṭəyyəb | ik kook | werkwoord
كانتعشى | kantʿəšša | ik eet 's avonds, ik dineer | werkwoord
كاننعس | kannʿəs | ik slaap;ik ga slapen | werkwoord
كل نهار | kul nhār | elke dag | uitdrukking
الصباح | ṣ-ṣbāḥ | de ochtend;'s ochtends | zelfstandig naamwoord | «ف الصباح» (*f ṣ-ṣbāḥ*) is *'s ochtends*.
العشية | l-ʿšiyya | de late middag;aan het eind van de middag | zelfstandig naamwoord
الليل | l-līl | de nacht, de avond | zelfstandig naamwoord | «بالليل» (*b-l-līl*) is *'s avonds, 's nachts*.
بكري | bəkri | vroeg | bijwoord
معطل | mʿəṭṭəl | laat, te laat | bijvoeglijk naamwoord | Vrouw: «معطلة» (*mʿəṭṭla*).
من بعد | mən bəʿd | daarna | bijwoord | | منبعد;من بعد
""")
gr = [
    gram("ka- maakt het heden",
        vb("""كانكتب. | kanktəb. | Ik schrijf. / Ik ben aan het schrijven.
سلمى كاتخدم ف كازا. | Salma katxdəm f kāza. | Salma werkt in Casablanca.
شنو كادير؟ | šnu kaddīr? | Wat doe je?"""),
        tekst("Een werkwoord in de tegenwoordige tijd heeft in het Darija drie delen: **ka + persoonsletter + stam**. De persoonsletter zegt wie het doet:"),
        tabel(["Wie?", "ka + letter", "schrijven"], [
            ["ik", "كانـ|kan-", "كانكتب|kanktəb"], ["jij (man)", "كاتـ|kat-", "كاتكتب|katktəb"], ["jij (vrouw)", "كاتـ … ي|kat- … -i", "كاتكتبي|katkətbi"], ["hij", "كايـ|kay-", "كايكتب|kayktəb"], ["zij", "كاتـ|kat-", "كاتكتب|katktəb"]], [1, 2]),
        waarom("In het Nederlands zit de persoon achteraan (*hij schrijft*), in het Darija vooraan. Het voornaamwoord is daardoor niet nodig: *kan-* kan alleen *ik* zijn. *Ka-* zelf is het seintje **nu of regelmatig**. Later zul je zien dat het wegvalt na *ik wil* en *ik moet*."),
        letop("*Jij* (man) en *zij* zijn gelijk: «كاتكتب». Uit de zin blijkt wie het is. En *t + d* smelt samen: *kat-dīr* klinkt als *kaddīr*.")),
    gram("Tegen een vrouw: -i, en de ə springt",
        vb("""واش كاتشربي أتاي؟ | wāš katšərbi atāy? | Drink je thee? (tegen een vrouw)
فين كاتمشي كل نهار؟ | fīn katmši kul nhār? | Waar ga je elke dag heen?"""),
        tabel(["Tegen een man", "Tegen een vrouw", "Nederlands"], [
            ["كاتشرب|katšrəb", "كاتشربي|katšərbi", "drinken"], ["كاتخرج|katxrəj", "كاتخرجي|katxərji", "de deur uitgaan"], ["كاتنوض|katnūḍ", "كاتنوضي|katnūḍi", "opstaan"], ["كاتقرا|katqra", "كاتقراي|katqrāy", "lezen"]], [0, 1]),
        tekst("Praat je tegen een vrouw, dan komt er **-i** achter."),
        waarom("Dat is dezelfde *-i* als in «نتي». En let op de ə: *šrəb → šərbi*. Die sprong ken je van de kleuren (*ḥmər → ḥəmra*). Komt er een klinker achter, dan schuift de ə naar voren."),
        letop("Werkwoorden die al op *-i* eindigen, zoals «كاتمشي», blijven voor een vrouw gelijk.")),
    gram("Je dag op volgorde",
        vb("""كاننوض بكري، كانفطر ومن بعد كانخرج. | kannūḍ bəkri, kanfṭər u mən bəʿd kanxrəj. | Ik sta vroeg op, ontbijt en ga daarna de deur uit.
كريم كايمشي للخدمة ف الصباح. | Karīm kaymši l-l-xədma f ṣ-ṣbāḥ. | Karim gaat 's ochtends naar zijn werk."""),
        tekst("*Naar* is «ل» (*l*), vast aan het volgende woord. Met een lidwoord schrijf je «لل»: «للخدمة» (*naar het werk*), «للدار» (*naar huis*). De tijd mag vooraan of achteraan staan."),
        waarom("Zo'n reeks korte zinnen met *u* en *mən bəʿd* is precies hoe Marokkanen vertellen. Je hebt geen lange bijzinnen nodig om vloeiend te klinken.")),
    gram("Gesprek: wat doe je elke dag?",
        vb("""شنو كادير كل نهار؟ | šnu kaddīr kul nhār? | Wat doe je elke dag?
كانفيق بكري وكانمشي للخدمة. ونتي؟ | kanfīq bəkri u kanmši l-l-xədma. u nti? | Ik word vroeg wakker en ga naar mijn werk. En jij?
أنا كانقرا. كانخرج ف الصباح وكانرجع ف العشية. | āna kanqra. kanxrəj f ṣ-ṣbāḥ u kanrjəʿ f l-ʿšiyya. | Ik studeer. Ik ga 's ochtends weg en kom eind van de middag terug.
واش كاتطيبي ف الدار؟ | wāš kaṭṭəyybi f d-dār? | Kook je thuis?
إييه، ومن بعد كانتعشى وكاننعس. | iyyəh, u mən bəʿd kantʿəšša u kannʿəs. | Ja, en daarna eet ik en ga ik slapen.""")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "كاننوض | ik sta op\nكانفطر | ik ontbijt\nكانخرج | ik ga de deur uit\nكانرجع | ik kom terug\nكاننعس | ik slaap"),
        ko(V, "كاناكل | ik eet\nكانشرب | ik drink\nكانقرا | ik lees\nكانطيب | ik kook\nكانخدم | ik werk"),
        mk(V, "Wat is het tegenovergestelde van «بكري»?", ["معطل", "كل نهار", "من بعد"], "*bəkri* vroeg, *mʿəṭṭəl* laat.", x="معطل"),
        lu(V, "كل نهار", "Wat hoor je?", ["elke dag", "vandaag", "'s nachts"], "Je hoorde *kul nhār*."),
    ]),
    ("Wie doet het?", [
        vh(HD, "Vervoeg «كتب» (schrijven):", "kteb", "ana nta nti huwa hiya", "*kan-, kat-, kat…i, kay-, kat-*."),
        vh(HD, "Vervoeg «شرب» (drinken):", "shreb", "ana nti huwa", "Tegen een vrouw springt de ə: *katšərbi*."),
        iv(HD, "كريم ___ ف الرباط.", "Karim werkt in Rabat.", ["كايخدم", "كاتخدم", "كانخدم"], "Hij: *kay-*.", x="كانخدم"),
        iv(HD, "سلمى ___ أتاي ف الصباح.", "Salma drinkt 's ochtends thee.", ["كاتشرب", "كايشرب", "كاتشربي"], "Zij: *kat-*, zonder *-i*.", x="كانشرب"),
        mk(HD, "Je vraagt aan je zus of ze vroeg opstaat. Wat zeg je?", ["واش كاتنوضي بكري؟", "واش كاتنوض بكري؟", "واش كاينوض بكري؟"], "Tegen een vrouw: *-i* erachter.", x="كاننوض"),
        lu(HD, "كايقرا", "Wat hoor je?", ["hij leest", "zij leest", "ik lees"], "*kay-* is *hij*."),
    ]),
    ("Je dag vertellen", [
        od(DG, "Ik word vroeg wakker en daarna ontbijt ik.", "كانفيق بكري ومن بعد كانفطر.", "«من بعد» is *daarna*."),
        od(DG, "Mijn vader gaat elke dag naar zijn werk.", "با كايمشي للخدمة كل نهار.", "*Naar het werk*: «للخدمة».", ["كل نهار. با كايمشي للخدمة"]),
        iv(DG, "كانرجع ___ ف العشية.", "Ik kom eind van de middag thuis.", ["للدار", "الدار", "ديال الدار"], "*Naar* huis: «ل» + «الدار».", x="كانرجع"),
        lu(DG, "كانتعشى ومن بعد كاننعس", "Wat doet deze persoon als laatste?", ["slapen", "eten", "koken"], "*mən bəʿd kannʿəs*: daarna slaap ik."),
    ]),
    ("Vertalen", [
        an(HD, "ختي كاتخرج بكري كل نهار.", "xti katxrəj bəkri kul nhār.", ["mijn {zus/zusje} gaat {elke dag vroeg/vroeg elke dag} {weg/de deur uit/naar buiten}", "mijn {zus/zusje} vertrekt elke dag vroeg"], "Zij: *kat-*.", x="كانخرج"),
        an(HD, "شنو كاتاكل ف الصباح؟", "šnu katākul f ṣ-ṣbāḥ?", ["wat eet {je/jij/zij/ze} {'s ochtends/in de ochtend/'s morgens}?"], "*kat-* kan *jij* of *zij* zijn.", x="كاناكل"),
        na(HD, "Ik drink koffie.", "{/أنا }كانشرب {القهوة/قهوة}", "*kanšrəb l-qəhwa*.", x="كانشرب"),
        na(HD, "Hij werkt elke dag.", "{/هو }كايخدم كل نهار", "*kayxdəm kul nhār*.", x="كانخدم"),
        na(DG, "Ik ga naar school.", "{/أنا }كانمشي {للمدرسة/ل المدرسة}", "*kanmši l-l-mədrāsa*.", x="كانمشي"),
    ]),
    ("Zelf spreken", [spreek(DG, "Vertel hardop je dag van opstaan tot slapen, in minstens acht korte zinnen. Vertel daarna drie dingen over de dag van iemand anders.",
        """كانفيق بكري. كانفطر، كانغسل ومن بعد كانخرج. | kanfīq bəkri. kanfṭər, kanġsəl u mən bəʿd kanxrəj. | Ik word vroeg wakker. Ik ontbijt, was me en daarna ga ik de deur uit.
ف العشية كانرجع للدار وكانطيب. خويا كايرجع معطل. | f l-ʿšiyya kanrjəʿ l-d-dār u kanṭəyyəb. xūya kayrjəʿ mʿəṭṭəl. | Eind van de middag kom ik thuis en kook ik. Mijn broer komt laat terug.""",
        ["Ik gebruikte acht werkwoorden met *kan-*.", "Ik gebruikte *mən bəʿd* en een dagdeel.", "Ik vertelde iets over een ander met *kay-* of *kat-*.", "Ik gebruikte *l-* voor *naar*."],
        "Zeg morgen bij alles wat je doet het werkwoord hardop. Je traint dan de vorm mét de handeling.")]),
]
toets = [
    ko(V, "كانفيق | ik word wakker\nكانمشي | ik ga\nكانغسل | ik was\nكانكتب | ik schrijf"),
    mk(V, "Wat betekent «من بعد»?", ["daarna", "vroeg", "elke dag"], "*mən bəʿd*.", x="من بعد"),
    mk(HD, "Welke persoon hoort bij «كايطيب»?", ["hij", "ik", "zij"], "*kay-* is *hij*.", x="كانطيب"),
    mk(HD, "Welke vorm is \"zij slaapt\"?", ["كاتنعس", "كاينعس", "كاننعس"], "Zij: *kat-*.", x="كاننعس"),
    mk(DG, "Wat betekent «للدار»?", ["naar huis", "van huis", "in huis"], "«ل» is *naar*."),
    lu(HD, "كاتفطري؟", "Tegen wie praat deze persoon?", ["een vrouw", "een man", "een groep"], "*-i* aan het eind."),
    lu(DG, "كانخدم ف الليل", "Wat hoor je?", ["Ik werk 's nachts.", "Hij werkt 's nachts.", "Ik werk 's ochtends."], "*kan-* en *f l-līl*."),
    iv(HD, "أنا ___ العربية كل نهار.", "Ik lees elke dag Arabisch.", ["كانقرا", "كايقرا", "كاتقرا"], "Ik: *kan-*.", x="كانقرا"),
    vh(HD, "Vervoeg «خرج» (de deur uitgaan):", "khrej", "ana nta nti huwa", "*kan-, kat-, kat…i, kay-*."),
    od(DG, "Mijn moeder kookt en mijn vader eet.", "مي كاتطيب وبا كاياكل.", "Zij *kat-*, hij *kay-*.", ["وبا كاياكل. مي كاتطيب"]),
    an(HD, "واش كاتشربي القهوة؟", "wāš katšərbi l-qəhwa?", ["drink {je/jij} koffie?"], "Tegen een vrouw.", x="كانشرب"),
    na(HD, "Ik sta vroeg op.", "{/أنا }كاننوض بكري", "*kannūḍ bəkri*.", x="كاننوض"),
    na(HD, "Hij komt laat terug.", "{/هو }كايرجع معطل", "*kayrjəʿ mʿəṭṭəl*.", x="كانرجع"),
]
les(1, 2, "L18", "Dagelijks leven I", "Vertellen wat je elke dag doet", ["vertellen wat ik elke dag doe.", "de tegenwoordige tijd maken voor *ik*, *jij*, *hij* en *zij*.", "mijn dag in de goede volgorde vertellen."], wd, gr, oef, toets)

# ───────────────────────────── L19 ─────────────────────────────
wd = woorden(1, 2, "L19", """
كانلعبو | kanləʿbu | wij spelen | werkwoord
كانهضرو | kanhəḍru | wij praten | werkwoord
كانشوفو | kanšūfu | wij zien;wij kijken | werkwoord
كانسمعو | kansəmʿu | wij horen;wij luisteren | werkwoord
كانشريو | kanšriw | wij kopen | werkwoord
كانعاونو | kanʿāwnu | wij helpen | werkwoord
كانديرو | kandīru | wij doen;wij maken | werkwoord
مجموعين | məjmūʿīn | samen | bijvoeglijk naamwoord
ديما | dīma | altijd | bijwoord | | دايما;ديمة
مرة مرة | mərra mərra | af en toe | uitdrukking
بزاف د المرات | bəzzāf d l-mərrāt | vaak | uitdrukking
كورة | kūra | voetbal;bal | zelfstandig naamwoord
موسيقى | musīqa | muziek | zelfstandig naamwoord | | موسيقا;موزيك
فيلم | film | film | zelfstandig naamwoord | | فيلم
سبور | spūr | sport | zelfstandig naamwoord | | سپور;رياضة
ماكلة | mākla | eten, maaltijd | zelfstandig naamwoord | Familie van «كاناكل».
الفطور | l-fṭūr | het ontbijt | zelfstandig naamwoord
الغدا | l-ġda | het middageten | zelfstandig naamwoord | De belangrijkste maaltijd van de dag. | الغداء
العشا | l-ʿša | het avondeten | zelfstandig naamwoord | | العشاء
سيمانة | sīmāna | week | zelfstandig naamwoord | Uit het Frans of Spaans. | أسبوع
""")
gr = [
    gram("Meer personen: -u erachter",
        vb("""حنا كانلعبو الكورة. | ḥna kanləʿbu l-kūra. | Wij voetballen.
نتوما كاتخدمو بزاف. | ntuma katxədmu bəzzāf. | Jullie werken veel.
هوما كايقراو ف المدرسة. | huma kayqrāw f l-mədrāsa. | Zij leren op school."""),
        tekst("Voor een groep neem je de vorm van één persoon en zet je er **-u** («و») achter:"),
        tabel(["Eén", "Groep", "Nederlands"], [
            ["كانكتب|kanktəb", "كانكتبو|kankətbu", "ik / wij"], ["كاتكتب|katktəb", "كاتكتبو|katkətbu", "jij / jullie"], ["كايكتب|kayktəb", "كايكتبو|kaykətbu", "hij / zij"]], [0, 1]),
        waarom("Hier zie je iets bijzonders van Marokko: *ik* en *wij* beginnen allebei met **n-**. Het Darija heeft het systeem strak getrokken: de **letter vooraan** zegt welke persoon (n, t, y), de **-u achteraan** zegt dat het er meer zijn. Drie letters en één uitgang, en je hebt alles."),
        letop("Laat je bij *wij* de *-u* weg, dan zeg je *ik*. Dat is het verschil tussen «كاناكل» en «كاناكلو».")),
    gram("De ə springt, en -u na een klinker",
        vb("""كايهضرو ف التيليفون. | kayhəḍru f t-tilifūn. | Ze praten aan de telefoon.
كانمشيو للجردة. | kanmšiw l-j-jərda. | We gaan naar het park."""),
        tabel(["Soort", "Eén", "Groep"], [
            ["met ə", "كايلعب|kaylʿəb", "كايلعبو|kayləʿbu"], ["lange klinker", "كايشوف|kayšūf", "كايشوفو|kayšūfu"], ["eindigt op -i", "كايمشي|kaymši", "كايمشيو|kaymšiw"], ["eindigt op -a", "كايقرا|kayqra", "كايقراو|kayqrāw"]], [1, 2]),
        tekst("Bij de meeste werkwoorden springt de ə naar voren. Eindigt het werkwoord op een klinker, dan klinkt de *-u* als **-w**."),
        waarom("Het zijn twee regels die je al kent. De ə-sprong: *katktəb → katkətbi*. En twee klinkers die botsen: *xū + i → xūya*. Hier wordt *mši + u* gewoon *mšiw*.")),
    gram("Hoe vaak?",
        vb("""ديما كانتغداو مجموعين. | dīma kantġəddāw məjmūʿīn. | We eten altijd samen 's middags.
مرة مرة كانشوفو فيلم. | mərra mərra kanšūfu film. | Af en toe kijken we een film."""),
        tekst("*Altijd, vaak* en *af en toe* zet je meestal vooraan. De rest van de zin verandert niet."),
        waarom("In het Nederlands draait de volgorde om: *af en toe kijken we*. Dat doet het Darija niet; het werkwoord blijft gewoon staan.")),
    gram("Gesprek: het weekend van de familie",
        vb("""شنو كاديرو ف الويكاند؟ | šnu kaddīru f l-wikānd? | Wat doen jullie in het weekend?
كانمشيو عند جدي. ديما كاناكلو تما. | kanmšiw ʿənd jəddi. dīma kanāklu təmma. | We gaan naar mijn opa. We eten daar altijd.
والولاد؟ | u l-wlād? | En de kinderen?
كايلعبو الكورة ف الزنقة. | kayləʿbu l-kūra f z-zənqa. | Ze voetballen op straat.
واش كاتعاونو جداتك ف الكوزينة؟ | wāš katʿāwnu jəddātək f l-kuzīna? | Helpen jullie je oma in de keuken?
إييه، بزاف د المرات. | iyyəh, bəzzāf d l-mərrāt. | Ja, vaak."""),
        letop("«عند» ken je van «عندي». Bij een persoon betekent het *naar iemand toe* of *bij iemand thuis*: «عند جدي».")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "ديما | altijd\nمرة مرة | af en toe\nمجموعين | samen\nبزاف د المرات | vaak\nسيمانة | week"),
        ko(V, "الفطور | het ontbijt\nالغدا | het middageten\nالعشا | het avondeten\nكورة | voetbal\nموسيقى | muziek"),
        lu(V, "ماكلة", "Wat hoor je?", ["eten", "muziek", "sport"], "Je hoorde «ماكلة» (*mākla*)."),
        mk(V, "Welk woord is familie van «كانتعشى»?", ["العشا", "الغدا", "الفطور"], "*l-ʿša* is het avondeten.", x="العشا"),
    ]),
    ("De groep: -u", [
        vh(HD, "Vervoeg «لعب» (spelen):", "leb", "hna ntuma huma", "*kan…u, kat…u, kay…u*."),
        vh(HD, "Vervoeg «شاف» (zien):", "shaf", "ana hna huwa huma", "Zelfde begin, met *-u* voor de groep."),
        iv(HD, "حنا ___ مجموعين.", "Wij eten samen.", ["كاناكلو", "كاناكل", "كاياكلو"], "Wij: *kan-* + *-u*.", x="كاناكل"),
        iv(HD, "الجيران ___ بزاف.", "De buren praten veel.", ["كايهضرو", "كايهضر", "كاتهضرو"], "Zij: *kay-* + *-u*.", x="كانهضرو"),
        mk(HD, "Wat is het verschil tussen «كانخدم» en «كانخدمو»?", ["*ik werk* en *wij werken*", "*ik werk* en *zij werken*", "*hij werkt* en *wij werken*"], "Alleen de *-u* maakt het verschil.", x="كانخدم"),
        lu(HD, "كاتمشيو", "Wat hoor je?", ["jullie gaan", "wij gaan", "zij gaan"], "*kat- … -w* is *jullie*."),
    ]),
    ("Zinnen bouwen", [
        od(DG, "Af en toe kopen we brood.", "مرة مرة كانشريو الخبز.", "De tijd vooraan; het werkwoord blijft op zijn plek.", ["كانشريو الخبز. مرة مرة"]),
        od(DG, "Mijn kinderen luisteren altijd naar muziek.", "ولادي ديما كايسمعو الموسيقى.", "Naar iets luisteren: zonder voorzetsel.", ["ديما كايسمعو الموسيقى. ولادي", "ديما ولادي كايسمعو الموسيقى."]),
        mk(HD, "Je vraagt een groep vrienden wat ze doen. Wat zeg je?", ["شنو كاديرو؟", "شنو كايديرو؟", "شنو كانديرو؟"], "Jullie: *kat-* + *-u*; *kat-dīru* klinkt als *kaddīru*.", x="كانديرو"),
        iv(DG, "كانعاونو مي ف ___.", "We helpen mijn moeder in de keuken.", ["الكوزينة", "السيمانة", "الكورة"], "*f l-kuzīna*.", x="كانعاونو"),
    ]),
    ("Vertalen", [
        an(HD, "هوما كايلعبو الكورة كل نهار.", "huma kayləʿbu l-kūra kul nhār.", ["{zij/ze} {voetballen/spelen voetbal} elke dag", "{zij/ze} spelen elke dag {voetbal/met de bal}"], "*kay…u*: zij.", x="كورة"),
        an(DG, "ديما كانفطرو مجموعين.", "dīma kanfəṭru məjmūʿīn.", ["{we/wij} ontbijten altijd samen", "altijd ontbijten {we/wij} samen"], "«مجموعين» is *samen*.", x="مجموعين"),
        na(HD, "Wij kijken een film.", "{/حنا }كانشوفو {فيلم/شي فيلم/الفيلم}", "*kanšūfu film*.", x="فيلم"),
        na(HD, "Zij werken samen.", "{/هوما }كايخدمو مجموعين", "*kayxədmu məjmūʿīn*.", x="مجموعين"),
        na(HD, "Drinken jullie thee?", "{واش /}{/نتوما }كاتشربو أتاي", "*wāš katšərbu atāy?*", x="كانشرب"),
    ]),
    ("Zelf spreken", [spreek(DG, "Vertel hardop wat jij en je familie of vrienden samen doen in een gewone week. Zeg bij elke activiteit hoe vaak.",
        """ديما كانتعشاو مجموعين. مرة مرة كانشوفو فيلم. | dīma kantʿəššāw məjmūʿīn. mərra mərra kanšūfu film. | We eten 's avonds altijd samen. Af en toe kijken we een film.
خوتي كايلعبو الكورة. الواليدين كايمشيو للسوق كل سيمانة. | xūti kayləʿbu l-kūra. l-wālidīn kaymšiw l-s-sūq kul sīmāna. | Mijn broers voetballen. Mijn ouders gaan elke week naar de markt.""",
        ["Ik gebruikte vijf werkwoorden met *kan-…-u*.", "Ik vertelde over anderen met *kay-…-u*.", "Ik gebruikte *dīma*, *mərra mərra* of *bəzzāf d l-mərrāt*.", "Ik zei de *-u* duidelijk aan het eind."],
        "Zeg eerst de *ik*-vorm en plak er dan *-u* aan: *kanākul – kanāklu*.")]),
]
toets = [
    ko(V, "كانشريو | wij kopen\nكانعاونو | wij helpen\nكانهضرو | wij praten\nكانديرو | wij doen"),
    mk(V, "Wat betekent «الغدا»?", ["het middageten", "het avondeten", "morgen"], "*l-ġda* is het middageten.", x="الغدا"),
    mk(HD, "Welke vorm is \"jullie schrijven\"?", ["كاتكتبو", "كايكتبو", "كاتكتبي"], "*kat- … -u*.", x="كانكتب"),
    mk(HD, "Waaraan zie je dat «كانسمعو» over een groep gaat?", ["aan de *-u*", "aan de *n*", "aan *ka-*"], "De *n* deelt *wij* met *ik*.", x="كانسمعو"),
    mk(HD, "Wat is de groepsvorm van «كايمشي»?", ["كايمشيو", "كايمشو", "كاتمشي"], "Na een klinker: *-w*.", x="كانمشي"),
    lu(HD, "كايشوفو التلفازة", "Wat hoor je?", ["Zij kijken televisie.", "Hij kijkt televisie.", "Wij kijken televisie."], "*kay…u*."),
    lu(DG, "مرة مرة كانطيبو مجموعين", "Wat hoor je?", ["Af en toe koken we samen.", "We koken altijd samen.", "Af en toe eten we samen."], "*mərra mərra … kanṭəyybu*."),
    iv(HD, "كريم ويوسف ___ السبور.", "Karim en Youssef doen aan sport.", ["كايديرو", "كايدير", "كانديرو"], "Twee personen: *kay…u*.", x="سبور"),
    vh(HD, "Vervoeg «خدم» (werken):", "khdem", "ana hna ntuma huma", "*kan-, kan…u, kat…u, kay…u*."),
    od(DG, "Wij gaan elke week naar de markt.", "حنا كانمشيو للسوق كل سيمانة.", "*Naar de markt*: «للسوق».", ["كل سيمانة. حنا كانمشيو للسوق"]),
    an(HD, "واش كاتسمعو الموسيقى؟", "wāš katsəmʿu l-musīqa?", ["{luisteren/horen} jullie {naar /naar de /}muziek?"], "*kat…u* is *jullie*.", x="موسيقى"),
    na(HD, "Wij spreken Darija.", "{/حنا }كانهضرو {الدارجة/بالدارجة/دارجة}", "*kanhəḍru d-dārija*.", x="كانهضرو"),
    na(HD, "Zij (groep) eten altijd samen.", ["{/هوما }ديما كاياكلو مجموعين", "{/هوما }كاياكلو ديما مجموعين", "{/هوما }كاياكلو مجموعين ديما"], "*dīma kayāklu məjmūʿīn*.", x="ديما"),
]
les(1, 2, "L19", "Dagelijks leven II", "Over je gezin en vrienden vertellen", ["vertellen wat mijn familie en vrienden doen.", "de tegenwoordige tijd maken voor *wij*, *jullie* en *zij*.", "zeggen hoe vaak iets gebeurt."], wd, gr, oef, toets)

# ───────────────────────────── L20 ─────────────────────────────
wd = woorden(1, 2, "L20", """
لحم | lḥəm | vlees | zelfstandig naamwoord
حوت | ḥūt | vis | zelfstandig naamwoord
خضرة | xəḍra | groente | zelfstandig naamwoord | Hetzelfde woord als *groen* (vrouwelijk).
سكر | sukkər | suiker | zelfstandig naamwoord
حليب | ḥlīb | melk | zelfstandig naamwoord
شراب | šrāb | alcohol, wijn | zelfstandig naamwoord | Let op: niet *drinken* in het algemeen.
گارو | garru | sigaret, sigaretten | zelfstandig naamwoord | Uit het Spaans (*cigarro*). | كارو
كانكمي | kankmi | ik rook | werkwoord
كانعرف | kanʿrəf | ik weet;ik ken | werkwoord
كانفهم | kanfhəm | ik begrijp | werkwoord
كانبغي | kanbġi | ik houd van | werkwoord
كانضحك | kanḍḥək | ik lach | werkwoord
عمري ما | ʿəmmri ma | ik … nooit | uitdrukking | Letterlijk: *mijn leven niet*. Zonder «ش» aan het werkwoord. | عمرني ما
حتى واحد | ḥtta wāḥəd | niemand | voornaamwoord
حتى حاجة | ḥtta ḥāja | helemaal niets | voornaamwoord
گاع | gāʿ | helemaal (niet) | bijwoord | | كاع
نباتي | nabāti | vegetariër;vegetarisch | bijvoeglijk naamwoord | Vrouw: «نباتية» (*nabātiyya*).
بلا | bla | zonder | voorzetsel | Je kent het uit «بلا جميل».
مازال | māzāl | nog (niet) | bijwoord | | مازل
دغيا | dəġya | snel, vlug | bijwoord
""")
gr = [
    gram("Het werkwoord in de sandwich",
        vb("""ما كانشربش القهوة. | ma kanšrəbš l-qəhwa. | Ik drink geen koffie.
كريم ما كاياكلش اللحم. | Karīm ma kayākulš l-lḥəm. | Karim eet geen vlees.
ما كانفهمش. | ma kanfhəmš. | Ik begrijp het niet."""),
        tekst("Elk werkwoord ontken je zoals «عندي»: **«ما»** ervoor en **«ش»** er vast achter. Verder verandert er niets."),
        tabel(["Wel", "Niet", "Wie"], [
            ["كانعرف|kanʿrəf", "ما كانعرفش|ma kanʿrəfš", "ik"], ["كاتعرف|katʿrəf", "ما كاتعرفش|ma katʿrəfš", "jij (man), zij"], ["كاتعرفي|katʿərfi", "ما كاتعرفيش|ma katʿərfīš", "jij (vrouw)"], ["كايعرف|kayʿrəf", "ما كايعرفش|ma kayʿrəfš", "hij"],
            ["كانعرفو|kanʿərfu", "ما كانعرفوش|ma kanʿərfūš", "wij"], ["كايعرفو|kayʿərfu", "ما كايعرفوش|ma kayʿərfūš", "zij"]], [0, 1]),
        waarom("In les 12 las je al dat je alle werkwoorden zo gaat inpakken. Hier is het zover. Eén regel dekt nu *hebben*, *er zijn* en elk werkwoord dat je nog gaat leren."),
        letop("Alleen in zinnen **zonder** werkwoord gebruik je «ماشي»: «أنا ماشي نباتي». Vergelijk: «ما كاناكلش اللحم».")),
    gram("Niets, niemand, nooit: de š valt weg",
        vb("""ما كاندير والو. | ma kandīr wālu. | Ik doe niets.
ما كانعرف حتى واحد هنا. | ma kanʿrəf ḥtta wāḥəd hna. | Ik ken hier niemand.
عمري ما كانشرب الشراب. | ʿəmmri ma kanšrəb š-šrāb. | Ik drink nooit alcohol."""),
        tekst("Staat er al een sterk ontkennend woord in de zin, zoals «والو», «حتى واحد», «حتى حاجة» of «عمري ما», dan laat je de «ش» weg. De «ما» blijft altijd staan."),
        waarom("De «ش» kwam van *ši*, *iets*: *ik doe niet iets*. Zeg je al *niets* of *niemand*, dan is die plek bezet. Twee keer hetzelfde vakje vullen hoeft niet."),
        letop("In het Nederlands is *niets* genoeg. In het Darija heb je **twee** delen nodig: «ما» én «والو».")),
    gram("Helemaal niet, nog niet, zonder",
        vb("""ما كانكميش گاع. | ma kankmīš gāʿ. | Ik rook helemaal niet.
أتاي بلا سكر، عافاك. | atāy bla sukkər, ʿāfāk. | Thee zonder suiker, alsjeblieft.
مازال ما كانعرفش بزاف د الكلمات. | māzāl ma kanʿrəfš bəzzāf d l-kəlmāt. | Ik ken nog niet veel woorden."""),
        tekst("«گاع» maakt een ontkenning sterker en staat achteraan. «مازال» (*nog*) staat vooraan. Na «بلا» (*zonder*) komt het ding meteen, zonder lidwoord."),
        waarom("«بلا» ken je al sinds les 1: «بلا جميل» is letterlijk *zonder gunst*, dus *je bent me niets schuldig*.")),
    gram("Gesprek: wat eet je niet?",
        vb("""مرحبا! واش كاتاكل اللحم؟ | mərḥba! wāš katākul l-lḥəm? | Welkom! Eet je vlees?
سمحي ليا، أنا نباتي. ما كاناكلش اللحم. | səmḥi liya, āna nabāti. ma kanākulš l-lḥəm. | Sorry, ik ben vegetariër. Ik eet geen vlees.
والحوت؟ | u l-ḥūt? | En vis?
حتى الحوت ما كاناكلوش. كانبغي الخضرة. | ḥtta l-ḥūt ma kanāklūš. kanbġi l-xəḍra. | Vis eet ik ook niet. Ik houd van groente.
ماشي مشكل! واش كاتشرب أتاي بالسكر؟ | māši muškil! wāš katšrəb atāy b-s-sukkər? | Geen probleem! Drink je thee met suiker?
لا، بلا سكر، عافاك. | la, bla sukkər, ʿāfāk. | Nee, zonder suiker, alsjeblieft."""),
        letop("In «كاناكلوش» is *-ū-* *hem*: *ik eet hem niet*. Dat is de uitgang van «عندو». Je hoeft het nu alleen te herkennen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "لحم | vlees\nحوت | vis\nخضرة | groente\nحليب | melk\nسكر | suiker"),
        ko(V, "كانعرف | ik weet\nكانفهم | ik begrijp\nكانبغي | ik houd van\nكانضحك | ik lach\nكانكمي | ik rook"),
        mk(V, "Wat is het tegenovergestelde van «شي واحد» (iemand)?", ["حتى واحد", "حتى حاجة", "كلشي"], "*ḥtta wāḥəd* is *niemand*.", x="حتى واحد"),
        lu(V, "دغيا", "Wat hoor je?", ["snel", "zonder", "nog"], "Je hoorde «دغيا» (*dəġya*)."),
    ]),
    ("ma … š", [
        vh(NH, "Maak ontkennend: «عرف» (weten)", "aref", "ana nta huwa", "«ما» ervoor, «ش» erachter.", niet=True),
        vh(NH, "Maak ontkennend: «شرب» (drinken)", "shreb", "nti hna huma", "Na *-i* en *-u* klinkt de klinker lang: *-īš, -ūš*.", niet=True),
        iv(NH, "سلمى ___ الحليب.", "Salma drinkt geen melk.", ["ما كاتشربش", "ما كايشربش", "ماشي كاتشرب"], "Zij: *kat-*, in de sandwich.", x="حليب"),
        mk(NH, "Hoe zeg je \"Ik begrijp het niet\"?", ["ما كانفهمش", "ماشي كانفهم", "كانفهم والو"], "Een werkwoord: *ma … š*.", x="كانفهم"),
        lu(NH, "ما كايخدموش اليوم", "Wat hoor je?", ["Zij werken vandaag niet.", "Hij werkt vandaag niet.", "Wij werken vandaag niet."], "*kay…ū-š*: zij."),
    ]),
    ("Met of zonder š?", [
        mk(NH, "Welke zin is goed?", ["ما كاندير والو", "ما كانديرش والو", "كاندير والو"], "Bij «والو» valt de «ش» weg, maar «ما» blijft.", x="حتى حاجة"),
        iv(NH, "ما ___ حتى واحد.", "Ik ken niemand.", ["كانعرف", "كانعرفش", "ماشي"], "Bij «حتى واحد» geen «ش».", x="حتى واحد"),
        iv(NH, "أنا ___ نباتي.", "Ik ben geen vegetariër.", ["ماشي", "ما كاينش", "بلا"], "Geen werkwoord in de zin: «ماشي».", x="نباتي"),
        od(NH, "Ik rook nooit.", "عمري ما كانكمي.", "*ʿəmmri ma* + werkwoord zonder «ش»."),
        od(NH, "Mijn broer eet helemaal geen vis.", "خويا ما كاياكلش الحوت گاع.", "«گاع» versterkt, achteraan.", ["خويا گاع. ما كاياكلش الحوت", "خويا ما كاياكلش گاع. الحوت"]),
    ]),
    ("Vertalen", [
        an(NH, "ما كانعرفش فين ساكن كريم.", "ma kanʿrəfš fīn sākən Karīm.", ["ik weet niet waar karim woont"], "«فين» werkt ook midden in een zin.", x="كانعرف"),
        an(NH, "كانشرب القهوة بلا حليب.", "kanšrəb l-qəhwa bla ḥlīb.", ["ik drink {koffie/mijn koffie/de koffie} zonder melk"], "«بلا» is *zonder*.", x="بلا"),
        na(NH, "Ik eet geen vlees.", "{/أنا }{ما /ما}كاناكلش {اللحم/لحم}", "*ma kanākulš l-lḥəm*.", x="لحم"),
        na(NH, "Hij begrijpt het niet.", "{/هو }{ما /ما}كايفهمش", "*ma kayfhəmš*.", x="كانفهم"),
        na(NH, "Thee zonder suiker, alsjeblieft.", "أتاي بلا {سكر/السكر} عافاك", "*atāy bla sukkər, ʿāfāk*.", x="سكر"),
    ]),
    ("Zelf spreken", [spreek(NH, "Vertel hardop zes dingen die je niet doet, eet of drinkt. Gebruik minstens één keer *wālu*, *ḥtta wāḥəd* of *ʿəmmri ma*.",
        """ما كانكميش وما كانشربش القهوة ف الليل. | ma kankmīš u ma kanšrəbš l-qəhwa f l-līl. | Ik rook niet en ik drink 's avonds geen koffie.
ما كانعرف حتى واحد ف طنجة. عمري ما كاننوض معطل. | ma kanʿrəf ḥtta wāḥəd f ṭanja. ʿəmmri ma kannūḍ mʿəṭṭəl. | Ik ken niemand in Tanger. Ik sta nooit laat op.""",
        ["Ik gebruikte *ma … š* minstens vier keer.", "Ik liet de *š* weg bij *wālu*, *ḥtta wāḥəd* of *ʿəmmri ma*.", "Ik gebruikte ook iemand anders (*ma kay…š* of *ma kat…š*).", "Ik zei de *-š* duidelijk aan het eind."],
        "Ga eerst na: staat er een werkwoord in de zin? Dan *ma … š*, anders *māši*.")]),
]
toets = [
    ko(V, "گاع | helemaal (niet)\nمازال | nog (niet)\nبلا | zonder\nحتى حاجة | helemaal niets"),
    mk(V, "Wat betekent «شراب»?", ["alcohol", "drinken in het algemeen", "melk"], "*šrāb* is wijn of alcohol.", x="شراب"),
    mk(NH, "Wat is de ontkenning van «كانعرف»?", ["ما كانعرفش", "ماشي كانعرف", "كانعرفش ما"], "«ما» ervoor, «ش» erachter.", x="كانعرف"),
    mk(NH, "In welke zin hoort **geen** «ش»?", ["Ik zie niemand.", "Ik zie Karim niet.", "Ik zie de deur niet."], "Bij *niemand* (*ḥtta wāḥəd*) valt de «ش» weg.", x="حتى واحد"),
    mk(NH, "Wanneer gebruik je «ماشي»?", ["in een zin zonder werkwoord", "bij elk werkwoord", "alleen bij *hebben*"], "«أنا ماشي مريض», maar «ما كانخدمش»."),
    lu(NH, "ما كاتاكلش الحوت", "Wat hoor je?", ["Zij eet geen vis.", "Hij eet geen vis.", "Zij eet geen vlees."], "*kat-* en *l-ḥūt*."),
    lu(NH, "ما كاين والو", "Wat hoor je?", ["Er is niets.", "Er is iemand.", "Er is alles."], "*wālu* is *niets*; geen «ش»."),
    iv(NH, "حنا ___ التلفازة.", "Wij kijken geen televisie.", ["ما كانشوفوش", "ما كانشوفش", "ما كايشوفوش"], "Wij: *kan…u* + *š*.", x="كانشوفو"),
    vh(NH, "Maak ontkennend: «خدم» (werken)", "khdem", "ana hiya huma", "*ma … š*.", niet=True),
    od(NH, "Ik drink koffie, maar ik drink geen melk.", "كانشرب القهوة، ولكن ما كانشربش الحليب.", "Wel en niet, met «ولكن» ertussen."),
    an(NH, "عمري ما كاناكل اللحم.", "ʿəmmri ma kanākul l-lḥəm.", ["ik eet nooit vlees"], "*ʿəmmri ma* is *nooit*.", x="عمري ما"),
    na(NH, "Ik weet het niet.", "{/أنا }{ما /ما}كانعرفش", "*ma kanʿrəfš*.", x="كانعرف"),
    na(NH, "Hij rookt niet.", "{/هو }{ما /ما}كايكميش", "*ma kaykmīš*.", x="كانكمي"),
]
les(1, 2, "L20", "Wat ik niet doe", "Ontkennen in de tegenwoordige tijd", ["zeggen wat ik niet doe, eet of drink.", "een werkwoord ontkennen met *ma … š*.", "*niets*, *niemand* en *nooit* gebruiken."], wd, gr, oef, toets)

# ───────────────────────────── H05 ─────────────────────────────
gr = [
    gram("Overzicht: het hele heden",
        tabel(["Wie", "Wel", "Niet"], [(_NL_[0],) + tuple("|".join(heden("shreb", _NL_[1], n)) for n in (False, True)) for _NL_ in
            [("ik", "ana"), ("jij (man)", "nta"), ("jij (vrouw)", "nti"), ("hij", "huwa"), ("zij", "hiya"), ("wij", "hna"), ("jullie", "ntuma"), ("zij (groep)", "huma")]], [1, 2]),
        waarom("Lees de tabel als een bouwpakket: **ka** (nu of regelmatig) + **n / t / y** (wie) + **stam** + **-i** (vrouw) of **-u** (groep). Voor *niet* zet je er een sandwich omheen. Ken je de stam van een nieuw werkwoord, dan kun je meteen alle zestien vormen maken.")),
    gram("Overzicht: vier keer niet",
        tabel(["Wat ontken je?", "Darija", "Nederlands"], [
            ["wat iets is", "ماشي غالي|māši ġāli", "niet duur"], ["hebben", "ما عنديش|ma ʿəndīš", "ik heb geen"], ["er zijn", "ما كاينش|ma kāynš", "er is geen"], ["een werkwoord", "ما كانخدمش|ma kanxdəmš", "ik werk niet"]], [1])),
    gram("Een volledig gesprek",
        vb("""سلام نادية! شنو كاديري اليوم؟ | slām Nādya! šnu kaddīri l-yūm? | Hoi Nadia! Wat doe je vandaag?
كانخدم ف الصباح، ومن بعد ما كاندير والو. | kanxdəm f ṣ-ṣbāḥ, u mən bəʿd ma kandīr wālu. | Ik werk 's ochtends en daarna doe ik niets.
حنا كانمشيو للسوق ف العشية. واش كاتعرفي السوق الجديد؟ | ḥna kanmšiw l-s-sūq f l-ʿšiyya. wāš katʿərfi s-sūq j-jdīd? | Wij gaan eind van de middag naar de markt. Ken je de nieuwe markt?
لا، ما كانعرفوش. واش غالي؟ | la, ma kanʿərfūš. wāš ġāli? | Nee, die ken ik niet. Is hij duur?
لا، الخضرة تما رخيصة. الليمون غير بخمسة د الدراهم. | la, l-xəḍra təmma rxīṣa. l-līmūn ġīr b-xəmsa d d-drāhəm. | Nee, de groente is er goedkoop. De sinaasappels kosten maar vijf dirham.
مزيان! كانمشي معاكم. | məzyān! kanmši mʿākum. | Mooi! Ik ga met jullie mee."""),
        letop("«معاكم» is «مع» met *-kum*: *met jullie*. Zo ook «معايا» (*mʿāya*, met mij) en «معاك» (*mʿāk*, met jou).")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "كانفيق | ik word wakker\nكانشريو | wij kopen\nكل نهار | elke dag\nمرة مرة | af en toe\nالعشا | het avondeten"),
        ko(T, "طناش | 12\nسطاش | 16\nتلاتين | 30\nخمسين | 50\nمية | 100"),
        lu(PR, "بسبعة وخمسين درهم", "Welke prijs hoor je?", ["57 dirham", "75 dirham", "50 dirham"], "*Zeven-en-vijftig*."),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["ديما", "لحم", "حوت"], "«ديما» is *altijd*; de andere twee kun je eten.", x="ديما"),
    ]),
    ("De juiste vorm", [
        vh(HD, "Vervoeg «عرف» (weten):", "aref", "ana nti huwa hna huma", "*ka* + persoonsletter + stam + uitgang."),
        vh(NH, "Maak ontkennend: «مشا» (gaan)", "msha", "ana huwa huma", "«ما» … «ش».", niet=True),
        iv(HD, "الواليدين ___ بكري.", "Mijn ouders staan vroeg op.", ["كاينوضو", "كاينوض", "كاننوضو"], "Meer personen over wie je praat: *kay…u*.", x="كاننوض"),
        mk(HD, "Wie bedoel je met «كاتقراي»?", ["jij (een vrouw)", "zij", "jullie"], "*-y* aan het eind is de *-i* van *nti*.", x="كانقرا"),
    ]),
    ("Wel of niet", [
        mk(NH, "Hoe zeg je \"Ik doe niets\"?", ["ما كاندير والو", "ما كانديرش والو", "ماشي كاندير"], "Bij «والو» geen «ش».", x="حتى حاجة"),
        iv(NH, "القهوة ___ سخونة.", "De koffie is niet warm.", ["ماشي", "ما كاينش", "بلا"], "Geen werkwoord: «ماشي».", x="قهوة"),
        od(NH, "Mijn zus begrijpt geen Nederlands.", "ختي ما كاتفهمش الهولندية.", "Zij: *ma kat…š*."),
        od(DG, "'s Ochtends lees ik en daarna schrijf ik.", "ف الصباح كانقرا ومن بعد كانكتب.", "Dagdeel vooraan; het werkwoord schuift niet."),
    ]),
    ("Vertalen", [
        an(NH, "ما كانشريوش الخبز، كانطيبوه ف الدار.", "ma kanšriwš l-xubz, kanṭəyybūh f d-dār.", ["{wij/we} kopen geen brood{,/} {wij/we} {maken/bakken/koken} het thuis"], "«ـه» aan het eind is *het*.", x="كانشريو"),
        an(DG, "كايخدم ف الليل وكاينعس ف الصباح.", "kayxdəm f l-līl u kaynʿəs f ṣ-ṣbāḥ.", ["hij werkt {'s nachts/'s avonds} en {hij /}slaapt {'s ochtends/'s morgens/overdag}"], "*kay-*: hij.", x="الليل"),
        na(HD, "Wij eten samen.", "{/حنا }كاناكلو مجموعين", "*kanāklu məjmūʿīn*.", x="مجموعين"),
        na(PR, "Hoeveel kost de vis?", "{بشحال/شحال} الحوت", "*bəšḥāl l-ḥūt?*", x="حوت"),
        na(NH, "Ik drink geen melk.", "{/أنا }{ما /ما}كانشربش {الحليب/حليب}", "*ma kanšrəbš l-ḥlīb*.", x="حليب"),
    ]),
    ("Zelf spreken", [spreek(DG, "Vergelijk hardop jouw dag met die van iemand anders. Vertel minstens vijf dingen die jullie allebei doen en drie dingen die een van jullie niet doet.",
        """أنا وختي كانفيقو بكري. أنا كانشرب القهوة، وهي ما كاتشربهاش. | āna u xti kanfīqu bəkri. āna kanšrəb l-qəhwa, u hiya ma katšrəbhāš. | Mijn zus en ik worden vroeg wakker. Ik drink koffie en zij drinkt die niet.
كانخدمو كل نهار، ولكن هي ما كاتطيبش. | kanxədmu kul nhār, walākin hiya ma kaṭṭəyyəbš. | We werken elke dag, maar zij kookt niet.""",
        ["Ik gebruikte *kan…u* voor ons samen.", "Ik gebruikte *kay-* of *kat-* voor de ander.", "Ik ontkende drie keer met *ma … š*.", "Ik noemde een getal of tijdstip van de dag."],
        "Dit is het moment om de trainer te gebruiken: oefen tien minuten de tijd Heden en Ontkenning.")]),
]
toets = [
    ko(V, "كانرجع | ik kom terug\nكانبغي | ik houd van\nبكري | vroeg\nصرف | wisselgeld\nسيمانة | week"),
    mk(T, "Hoe zeg je 36?", ["ستة وتلاتين", "تلاتة وستين", "تلاتين وستة"], "Eenheid eerst.", x="تلاتين"),
    mk(HD, "Welke vorm is \"jij werkt\" tegen een vrouw?", ["كاتخدمي", "كاتخدم", "كاتخدمو"], "*kat- … -i*.", x="كانخدم"),
    mk(HD, "Welke twee personen beginnen allebei met *kan-*?", ["ik en wij", "ik en hij", "wij en jullie"], "Het verschil zit in de *-u*."),
    mk(NH, "Welke zin betekent \"Er is niemand\"?", ["ما كاين حتى واحد", "ما كاينش شي واحد", "ماشي واحد"], "Bij «حتى واحد» geen «ش».", x="حتى واحد"),
    lu(DG, "كانفطرو مجموعين كل نهار", "Wat hoor je?", ["Wij ontbijten elke dag samen.", "Zij ontbijten elke dag samen.", "Ik ontbijt elke dag."], "*kan…u*: wij."),
    lu(NH, "ما كايكميش", "Wat hoor je?", ["Hij rookt niet.", "Zij rookt niet.", "Ik rook niet."], "*kay-*: hij."),
    iv(DG, "كريم كايمشي ___ كل صباح.", "Karim gaat elke ochtend naar zijn werk.", ["للخدمة", "الخدمة", "من الخدمة"], "*Naar*: «ل».", x="كانمشي"),
    iv(PR, "هاد الزربية ___ تمانين درهم.", "Dit tapijt kost tachtig dirham.", ["ب", "ل", "د"], "Prijs: «ب».", x="تمانين"),
    vh(HD, "Vervoeg «كلا» (eten):", "kla", "ana huwa hna", "*kanākul, kayākul, kanāklu*."),
    vh(NH, "Maak ontkennend: «فهم» (begrijpen)", "fhem", "ana nti huma", "*ma … š*.", niet=True),
    od(DG, "Ik luister altijd 's avonds naar muziek.", "ديما كانسمع الموسيقى ف الليل.", "«ديما» vooraan, dagdeel achteraan.", ["ف الليل. ديما كانسمع الموسيقى"]),
    an(NH, "ما كانعرفوش هاد الكلمة.", "ma kanʿərfūš had l-kəlma.", ["{wij/we} kennen {dit/het/dat} woord niet"], "*kan…u*: wij.", x="كانعرف"),
    na(HD, "Zij (één vrouw) kookt elke dag.", "{/هي }كاتطيب كل نهار", "*kaṭṭəyyəb kul nhār*.", x="كانطيب"),
]
les(1, 2, "H05", "Herhaling blok 5", "Tegenwoordige tijd, ontkenning en prijzen", ["vertellen wat ik en anderen elke dag doen.", "vier soorten *niet* uit elkaar houden.", "getallen tot honderd en prijzen gebruiken."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 17 tot en met 20 in je flashcards; hieronder komen ze door elkaar terug.")
