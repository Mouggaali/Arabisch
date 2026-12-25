"""Darija, jaar 2 periode 6 blok 18: L69 t/m L72, H18, PT6 en NE3.  Gebruik: py tools/darija/p6_blok18.py (na werkwoorden_p6.py)"""
from dlib import *
tags(da_toelaten="Toelaten en verbieden", da_advies="Advies over gezondheid en gewoontes", da_leenwoorden="Frans en Spaans in het Darija", da_discussie="Kleine woorden in een discussie")
V, D, LE, LU, VE, VR, VT, HH, KA, GB, BI, VO, VTT, NO = "da-woorden", "da-gesprek", "da-lezen", "da-luisteren", "da-vertellen", "da-vroeger", "da-verleden", "da-hem-haar", "da-kaal", "da-gebiedend", "da-bijzin", "da-volgorde", "da-verteltijden", "da-nog"
AL, ZO, MI, ME, DV, LO, GE, NW, SO = "da-als", "da-zou", "da-misschien", "da-mening", "da-doorvertellen", "da-loket", "da-geld", "da-naamwoord", "da-solliciteren"
VD, DB, LY, EL, KR, RP, WO, RC = "da-verdubbeld", "da-dubbel", "da-lijdend", "da-elkaar", "da-karakter", "da-reparatie", "da-wonen", "da-recept"
TO, AV, LW, DI = "da-toelaten", "da-advies", "da-leenwoorden", "da-discussie"

# ───────────────────────────── L69 ─────────────────────────────
wd = woorden(2, 6, "L69", """
تربية | tərbiya | opvoeding | zelfstandig naamwoord
كانربي | kanrəbbi | ik voed op | werkwoord
خلاني | xəllāni | hij liet me, ik mocht van hem | werkwoord
ما خلانيش | ma xəllānīš | ik mocht niet van hem | werkwoord
منعني | mnəʿni | hij verbood het me | werkwoord
مسموح | məsmūḥ | toegestaan | bijvoeglijk naamwoord
كانعاقب | kanʿāqəb | ik straf | werkwoord
عقوبة | ʿuqūba | straf | zelfstandig naamwoord | | لعقوبة
قواعد | qawāʿid | regels | zelfstandig naamwoord (meervoud)
واجبات | wājibāt | huiswerk;plichten | zelfstandig naamwoord (meervoud) | | دوڤوار
حفظ | ḥfəḍ | leer uit je hoofd | werkwoord | | حفض
سبورة | səbbūra | schoolbord | zelfstandig naamwoord
كرطابل | kərṭābl | schooltas | zelfstandig naamwoord | Uit het Frans (*cartable*). | شكارة
مقلمة | məqləma | etui | zelfstandig naamwoord
ابتدائي | ibtidāʾi | basisschool | zelfstandig naamwoord
إعدادي | iʿdādi | onderbouw | zelfstandig naamwoord
ثانوية | tānawiyya | middelbare school | zelfstandig naamwoord | | ليسي
الباك | l-bāk | het eindexamen, het diploma | zelfstandig naamwoord | Uit het Frans (*bac*).
نقطة | nuqṭa | cijfer, punt | zelfstandig naamwoord
السوايع | s-swāyəʿ | bijles | zelfstandig naamwoord | Letterlijk: *de uurtjes*.
مراهق | murāhiq | puber | zelfstandig naamwoord
مسؤولين على | məsʾūlīn ʿla | verantwoordelijk voor (meervoud) | uitdrukking
""")
gr = [
    gram("Laten en mogen: xəlla + kale vorm",
        vb("""با خلاني نسافر بوحدي. | bba xəllāni nsāfər b-wəḥdi. | Ik mocht van mijn vader alleen reizen.
مي ما كاتخلينيش نسهر. | mmi ma katxəllīnīš nəshər. | Ik mag van mijn moeder niet laat opblijven.
خليه يلعب شوية! | xəllīh yəlʿəb šwiyya! | Laat hem even spelen!"""),
        tekst("«خلى» + persoon + **kale vorm**: *hij liet mij ik-reis*. Allebei de werkwoorden krijgen dus een eigen persoon."),
        tabel(["Wie laat wie?", "Darija", "Nederlands"], [
            ["hij – mij", "خلاني نخرج|xəllāni nxrəj", "ik mocht weg van hem"], ["zij – hem", "خلاتو يخرج|xəllātu yxrəj", "hij mocht weg van haar"], ["zij – ons", "خلاونا نخرجو|xəllāwna nxərju", "we mochten weg van hen"], ["ik – haar", "خليتها تخرج|xəllītha txrəj", "zij mocht weg van mij"]], [1]),
        waarom("Het Nederlands heeft twee woorden: *laten* (wie de baas is) en *mogen* (wie het vraagt). Het Darija kijkt altijd vanaf de baas. *Ik mocht niet* wordt dus *hij liet me niet*. Bedenk eerst: van **wie** mocht het niet?")),
    gram("Verboden en toegestaan",
        vb("""منعني من التيليفون سيمانة. | mnəʿni mən t-tilifūn sīmāna. | Hij verbood me een week mijn telefoon.
واش مسموح نتصورو هنا؟ | wāš məsmūḥ ntṣəwwru hna? | Mogen we hier foto's maken?"""),
        tekst("«منع … من» + een ding of naamwoord. «مسموح» en «ممنوع» zeg je als er **geen baas** in beeld is, alleen een regel."),
        waarom("«مسموح» en «ممنوع» hebben allebei het patroon *mə-CC-ū-C* uit les 59: *toegestaan, verboden*. Ze horen bij «سمح» (toestaan, vergeven) en «منع» (tegenhouden). Je kende er al één van «سمح ليا».")),
    gram("Vroeger en nu opvoeden",
        tabel(["Vroeger", "Nu"], [
            ["ما كانوش كايخليونا نهضرو|ma kānūš kayxəlliwna nhəḍru", "كايخليوهم يقولو رأيهم|kayxəlliwhum yqūlu raʾyhum"], ["المعلم كان كايضرب|l-mʿəlləm kān kayḍrəb", "الضرب ممنوع|ḍ-ḍrəb məmnūʿ"]], [0, 1]),
        waarom("Over opvoeding praten is de snelste weg naar een echt gesprek met Marokkaanse ouders. Iedereen heeft er een mening over en iedereen heeft verhalen. Je gebruikt er alles bij: *kunt kan-…*, «ف نظري» en «خلى»."),
        letop("Kritiek op iemands kinderen is gevaarlijk terrein. Zeg liever iets over jezelf: «أنا كانخليهم…».")),
    gram("Gesprek: ouders op het schoolplein",
        vb("""ولدي جاب نقطة خايبة. ما كايديرش الواجبات. | wəldi jāb nuqṭa xāyba. ma kaydīrš l-wājibāt. | Mijn zoon haalde een slecht cijfer. Hij maakt zijn huiswerk niet.
وشنو درتي معاه؟ | u šnu dərti mʿāh? | En wat heb je gedaan?
منعتو من البلاي. ما غاديش نخليه يلعب حتى يكمل. | mnəʿtu mən l-plāy. ma ġādīš nxəllīh yəlʿəb ḥtta ykəmməl. | Ik heb hem de PlayStation verboden. Hij mag niet spelen tot hij klaar is.
مزيان، ولكن ما تكونش قاصح. راه غير مراهق. | məzyān, walākin ma tkūnš qāṣəḥ. rāh ġīr murāhiq. | Goed, maar wees niet te streng. Hij is maar een puber.
حنا، المعلم كان كايعاقبنا على والو! | ḥna, l-mʿəlləm kān kayʿāqəbna ʿla wālu! | Wij werden door de meester om niets gestraft!
الوقت تبدل. دابا خاصك تهضر معاهم. | l-wəqt tbəddəl. dāba xəṣṣək thḍər mʿāhum. | De tijden zijn veranderd. Nu moet je met ze praten."""),
        letop("«جاب نقطة» is letterlijk *hij bracht een cijfer mee*. Cijfers gaan in Marokko van 0 tot 10 op de basisschool en tot 20 daarna.")),
]
oef = [
    ("Woorden herkennen", [
        ko(TO, "تربية | opvoeding\nعقوبة | straf\nقواعد | regels\nواجبات | huiswerk\nمسموح | toegestaan"),
        ko(V, "سبورة | schoolbord\nكرطابل | schooltas\nثانوية | middelbare school\nالباك | het eindexamen\nنقطة | cijfer, punt"),
        lu(TO, "ما خلاونيش نخرج", "Wat hoor je?", ["Ik mocht niet van hen naar buiten.", "Ze gingen niet naar buiten.", "Ik liet hen niet naar buiten."], "*ma xəllāwnīš*: ze lieten me niet."),
        mk(V, "Een kind heeft extra hulp nodig met wiskunde. Wat krijgt het?", ["السوايع", "عقوبة", "سبورة"], "Bijles.", x="السوايع"),
    ]),
    ("Mogen en laten", [
        iv(TO, "مي ما خلاتنيش ___ للحفلة.", "Ik mocht van mijn moeder niet naar het feest.", ["نمشي", "مشيت", "كانمشي"], "Na «خلى»: kale vorm, *ik*.", x="ما خلانيش"),
        iv(TO, "واش كاتخلي ولادك ___ بالليل؟", "Mogen jouw kinderen 's avonds naar buiten?", ["يخرجو", "خرجو", "تخرج"], "*Zij-vorm*: de kinderen.", x="خليت"),
        iv(TO, "المدير ___ من الدخول حيت كنت معطل.", "Ik mocht van de directeur niet naar binnen omdat ik te laat was.", ["منعني", "خلاني", "ساعدني"], "«منع … من»: verbieden.", x="منعني"),
        mk(TO, "Hoe zeg je \"Hij mag van haar spelen\"?", ["كاتخليه يلعب", "كايخليها تلعب", "كاتخليها يلعب"], "Zij laat hem: *katxəllīh*, hij speelt: *yəlʿəb*.", x="خلاني"),
        mk(TO, "Er staat een bordje, er is geen baas. Wat vraag je?", ["واش مسموح؟", "واش خليتيني؟", "واش منعتيني؟"], "Een regel: «مسموح».", x="مسموح"),
        vt(TO, "Zet «خلى» (laten) in de verleden tijd:", "khella", "ana hiya huma", "*xəllīt, xəllāt, xəllāw*."),
    ]),
    ("Zinnen bouwen", [
        od(TO, "Laat de kinderen eten wat ze willen.", "خلي الدراري ياكلو اللي بغاو.", "«اللي بغاو»: wat ze willen."),
        od(TO, "Vroeger mochten we aan tafel niet praten.", "شحال هادي ما كانوش كايخليونا نهضرو على الطبلة.", "Gewoonte met «ما كانوش»."),
        lu(TO, "إلا جبتي الباك، غادي نخليك تسافر", "Wanneer mag deze persoon reizen?", ["na het eindexamen", "na het huiswerk", "volgend jaar"], "*īla jəbti l-bāk*: als je je diploma haalt."),
    ]),
    ("Vertalen", [
        an(TO, "ما نقدرش نخلي بنتي ترجع بوحدها.", "ma nəqdərš nxəlli bənti tərjəʿ b-wəḥdha.", ["ik kan mijn dochter niet {alleen/in haar eentje} {terug laten gaan/laten teruggaan/terug laten komen/laten terugkomen/naar huis laten gaan}"], "Drie werkwoorden achter elkaar, alle kaal.", x="خليت"),
        an(TO, "التربية مسؤولية ديال جوج.", "t-tərbiya masʾūliyya dyāl jūj.", ["opvoeding is een verantwoordelijkheid van {twee/beiden/beide ouders/twee mensen/twee personen}", "opvoeden is een verantwoordelijkheid van {twee/beiden/beide ouders/twee mensen/twee personen}", "de opvoeding is een verantwoordelijkheid van {twee/beiden/beide ouders/twee mensen}"], "«ديال جوج»: van twee.", x="تربية"),
        na(TO, "Laat hem slapen. (tegen een man)", "خليه ينعس", "*xəllīh ynʿəs*.", x="خليت"),
        na(TO, "Ik mocht niet van mijn vader.", "{با/الوالد} ما {خلانيش/خلاني}", "*bba ma xəllānīš*.", x="ما خلانيش"),
        na(TO, "Mogen we hier zitten?", "واش {مسموح/ممكن/يمكن لينا/نقدرو} {نگلسو/نجلسو} هنا", "*wāš məsmūḥ ngəlsu hna?*", x="مسموح"),
    ]),
    ("Zelf spreken", [spreek(TO, "Vertel hardop wat je als kind wel en niet mocht en van wie, welke straffen er waren, en wat jouw kinderen (later) wel en niet mogen. Geef ook je mening over streng opvoeden.",
        """مي ما كانتش كاتخليني ناكل الحلوة قبل العشا. | mmi ma kānətš katxəllīni nākul l-ḥəlwa qbəl l-ʿša. | Ik mocht van mijn moeder geen snoep eten voor het avondeten.
ف نظري، القواعد مهمة، ولكن خاصك تشرح ليهم علاش. | f naḍari, l-qawāʿid muhimma, walākin xəṣṣək təšrəḥ līhum ʿlāš. | Volgens mij zijn regels belangrijk, maar je moet uitleggen waarom.""",
        ["Ik gebruikte *xəlla* minstens zes keer.", "Beide werkwoorden hadden de goede persoon.", "Ik gebruikte *mnəʿ* of *məmnūʿ*.", "Ik gaf mijn mening met *f naḍari*."],
        "Vraag een oudere Marokkaan hoe streng de meester vroeger was. Zet je schrap.")]),
]
toets = [
    ko(TO, "مراهق | puber\nابتدائي | basisschool\nمقلمة | etui\nكانربي | ik voed op\nمنعني | hij verbood het me"),
    mk(TO, "Hoe denkt het Darija bij *mogen*?", ["vanaf degene die het toestaat", "vanaf degene die het vraagt", "zonder persoon"], "*Hij liet me.*", x="خلاني"),
    mk(TO, "Wat betekent «خلاتهم يسهرو»?", ["Ze mochten van haar laat opblijven.", "Ze liet hen vroeg slapen.", "Zij mocht van hen laat opblijven."], "Zij liet hen.", x="خلاني"),
    mk(TO, "Welke vorm is goed?", ["خليني نشوف", "خليني شفت", "خليني كانشوف"], "«خلى» + kale vorm.", x="خليت"),
    mk(V, "Wat haal je met «الباك»?", ["je middelbareschooldiploma", "je rijbewijs", "je paspoort"], "Van het Franse *bac*.", x="الباك"),
    lu(TO, "المعلمة عاقباتو حيت ما حفظش الدرس", "Waarom kreeg hij straf?", ["Hij had de les niet geleerd.", "Hij was te laat.", "Hij praatte te veel."], "*ma ḥfəḍš d-dərs*."),
    lu(TO, "ممنوع التيليفون ف القسم", "Wat mag niet?", ["een telefoon in de klas", "eten in de klas", "een telefoon op straat"], "*f l-qism*: in de klas."),
    iv(TO, "جداتي كانت ديما ___ ناكلو الحلوة.", "Van oma mochten we altijd snoepen.", ["كاتخلينا", "خلاتنا", "كاتخليهم"], "Gewoonte: *kat-*; ons: *-na*.", x="خليت"),
    iv(TO, "ما تخليش الدري ___ حدا الطريق!", "Laat het kind niet bij de weg spelen!", ["يلعب", "لعب", "تلعب"], "Hij: *yəlʿəb*.", x="دري"),
    od(TO, "Mijn ouders lieten me kiezen wat ik wilde studeren.", "الواليدين خلاوني نختار شنو نقرا.", "Twee kale vormen."),
    an(TO, "ولدي كايدير السوايع ف الماط.", "wəldi kaydīr s-swāyəʿ f l-maṭ.", ["mijn zoon {krijgt bijles/heeft bijles/volgt bijles/doet bijles} {in/voor} wiskunde"], "«الماط»: van het Franse *maths*.", x="السوايع"),
    na(TO, "Laat me praten! (tegen een man)", "خليني نهضر", "*xəllīni nəhḍər*.", x="خليت"),
    na(TO, "Ik laat mijn kinderen buiten spelen.", "{/أنا }كانخلي ولادي يلعبو برا", "*kanxəlli wlādi yləʿbu bərra*.", x="ولادي"),
]
les(2, 6, "L69", "School en opvoeding", "Wat mag en wat niet mag", ["zeggen wat van iemand mag en niet mag.", "vertellen over school vroeger en nu.", "over opvoeding praten en een mening geven."], wd, gr, oef, toets)

# ───────────────────────────── L70 ─────────────────────────────
wd = woorden(2, 6, "L70", """
من الأحسن | mən l-ʾaḥsən | het is beter om | uitdrukking | | من الاحسن
بلا ما | bla ma | zonder te;het hoeft niet | voegwoord
ما عليك غير | ma ʿlīk ġīr | je hoeft alleen maar | uitdrukking
صحي | ṣəḥḥi | gezond | bijvoeglijk naamwoord
ماكلة صحية | makla ṣəḥḥiyya | gezond eten | uitdrukking
ريجيم | rijīm | dieet | zelfstandig naamwoord | Uit het Frans (*régime*).
السكري | s-sukkəri | suikerziekte, diabetes | zelfstandig naamwoord | In de volksmond ook gewoon «السكر».
الطونسيو | ṭ-ṭunsyu | bloeddruk | zelfstandig naamwoord | Uit het Frans (*tension*).
تحليلات | təḥlīlāt | bloedonderzoek, tests | zelfstandig naamwoord (meervoud)
عملية | ʿamaliyya | operatie | zelfstandig naamwoord
جرح | jərḥ | wond | zelfstandig naamwoord
عطس | ʿṭəs | hij niesde | werkwoord
زاد ف الوزن | zād f l-wəzn | hij kwam aan (gewicht) | uitdrukking
نقص من | nqəṣ mən | minder met, eet of drink minder | uitdrukking
وزن | wəzn | gewicht | zelfstandig naamwoord
كانتمشى | kantməšša | ik wandel | werkwoord
كانقطع | kanqəṭṭəʿ | ik stop met, ik snijd | werkwoord | «كانقطع الگارو»: ik stop met roken.
رياضة | riyāḍa | sport, beweging | zelfstandig naamwoord
نعاس | nʿās | slaap | zelfstandig naamwoord
ستريس | stris | stress | zelfstandig naamwoord | | ضغط
أعشاب | ʾaʿšāb | kruiden | zelfstandig naamwoord (meervoud) | | عشوب
وقاية | wiqāya | voorkomen, preventie | zelfstandig naamwoord
""")
gr = [
    gram("Goede raad: het is beter om",
        vb("""من الأحسن تنقص من السكر. | mən l-ʾaḥsən tənqəṣ mən s-sukkər. | Je kunt beter minder suiker nemen.
من الأحسن ما تاكلش بالليل. | mən l-ʾaḥsən ma tākulš b l-līl. | Je kunt 's avonds beter niet eten."""),
        tabel(["Hoe sterk?", "Darija", "Nederlands"], [
            ["zacht", "كون كنت ف بلاصتك…|kūn kunt f blāṣtək…", "als ik jou was"], ["vriendelijk", "من الأحسن…|mən l-ʾaḥsən…", "je kunt beter"], ["dringend", "خاصك…|xəṣṣək…", "je moet"], ["streng", "ضروري…|ḍarūri…", "het is echt nodig dat"]], [1]),
        waarom("Een dokter zegt «خاصك», een vriend «من الأحسن». De vorm van het werkwoord is steeds dezelfde (kaal), dus je hoeft alleen het begin te kiezen. Zo pas je de toon aan de persoon aan.")),
    gram("Zonder te: bla ma",
        vb("""خرج بلا ما يفطر. | xrəj bla ma yəfṭər. | Hij ging weg zonder te ontbijten.
بلا ما تعيط، أنا جاي. | bla ma tʿəyyəṭ, āna jāy. | Je hoeft niet te bellen, ik kom al.
قهوة بلا سكر. | qəhwa bla sukkər. | koffie zonder suiker"""),
        tekst("«بلا» + een ding; **«بلا ما» + kale vorm** voor een handeling. Vooraan in de zin betekent «بلا ما» *laat maar, het hoeft niet*."),
        waarom("Het is dezelfde bouw als «قبل ما» en «بعد ما»: een voorzetsel krijgt een «ما» om een werkwoord aan te kunnen. En net als daar is dit «ما» **geen** ontkenning.")),
    gram("Alleen maar: ġīr",
        vb("""ما عليك غير تشرب الما. | ma ʿlīk ġīr təšrəb l-ma. | Je hoeft alleen maar water te drinken.
ما كاناكل غير الخضرة. | ma kanākul ġīr l-xəḍra. | Ik eet alleen maar groente."""),
        tekst("«ما … غير» klemt de zin in: *niet … behalve*. Er komt **geen** «ش»."),
        waarom("*Ik eet niets behalve groente* is hetzelfde als *ik eet alleen groente*. Maar de ontkenning maakt hem sterker, alsof je eerst de hele tafel leegruimt en dan één bord terugzet.")),
    gram("Gesprek: bij de dokter voor controle",
        vb("""التحليلات بانو. عندك السكر طالع شوية. | t-təḥlīlāt bānu. ʿəndək s-sukkər ṭāləʿ šwiyya. | De uitslagen zijn binnen. Uw suiker is een beetje hoog.
واش خاصني ناخد الدوا؟ | wāš xəṣṣni nāxud d-dwa? | Moet ik medicijnen nemen?
مازال. ما عليك غير تنقص من الحلوة وتمشى كل نهار. | māzāl. ma ʿlīk ġīr tənqəṣ mən l-ḥəlwa u ttməšša kul nhār. | Nog niet. U hoeft alleen minder zoet te eten en elke dag te wandelen.
وأتاي؟ ما نقدرش نعيش بلا أتاي! | u ʾatāy? ma nəqdərš nʿīš bla ʾatāy! | En thee? Ik kan niet zonder thee leven!
شرب، ولكن من الأحسن بلا سكر. | šrəb, walākin mən l-ʾaḥsən bla sukkər. | Drink maar, maar liever zonder suiker.
أتاي بلا سكر؟ هادا ماشي أتاي أ دكتور! | ʾatāy bla sukkər? hāda māši ʾatāy a duktūr! | Thee zonder suiker? Dat is geen thee, dokter!"""),
        letop("Tegen een arts zeg je «دكتور» (*duktūr*) of «دكتورة» (*duktūra*), over hem heb je het als «الطبيب».")),
]
oef = [
    ("Woorden herkennen", [
        ko(AV, "صحي | gezond\nرياضة | sport\nنعاس | slaap\nأعشاب | kruiden\nوزن | gewicht"),
        ko(AV, "السكري | suikerziekte\nالطونسيو | bloeddruk\nعملية | operatie\nجرح | wond\nريجيم | dieet"),
        lu(AV, "من الأحسن ترتاح", "Welk advies hoor je?", ["Je kunt beter uitrusten.", "Je kunt beter opstaan.", "Je mag niet uitrusten."], "*mən l-ʾaḥsən*: het is beter."),
        mk(AV, "Iemand wil geen sigaretten meer. Wat zegt hij?", ["غادي نقطع الگارو", "غادي نزيد الگارو", "غادي نشعل الگارو"], "«كانقطع»: stoppen met.", x="كانقطع"),
    ]),
    ("Advies en zonder te", [
        iv(AV, "من الأحسن ___ بكري.", "Je kunt beter vroeg gaan slapen.", ["تنعس", "نعستي", "كاتنعس"], "Na «من الأحسن»: kaal.", x="من الأحسن"),
        iv(AV, "داز حدايا بلا ما ___ عليا.", "Hij liep langs me zonder me te groeten.", ["يسلم", "سلم", "كايسلم"], "Na «بلا ما»: kaal.", x="بلا ما"),
        iv(AV, "ما عليك ___ تنقص من الملحة.", "Je hoeft alleen maar minder zout te nemen.", ["غير", "بلا", "باش"], "«ما عليك غير».", x="ما عليك غير"),
        mk(AV, "Wat betekent «بلا ما تجيب والو»?", ["Je hoeft niets mee te brengen.", "Breng alles mee.", "Hij bracht niets mee."], "Vooraan: *het hoeft niet*.", x="بلا ما"),
        mk(AV, "Welke zin betekent \"Ik drink alleen water\"?", ["ما كانشرب غير الما", "ما كانشربش الما", "كانشرب بلا ما"], "«ما … غير» zonder «ش».", x="كانشرب"),
        lu(AV, "الطبيب قال ليه ينقص من الوزن", "Wat zei de dokter?", ["Hij moet afvallen.", "Hij moet aankomen.", "Hij moet zout minderen."], "*ynqəṣ mən l-wəzn*."),
    ]),
    ("Zinnen bouwen", [
        od(AV, "Hij ging slapen zonder iets te zeggen.", "مشا ينعس بلا ما يقول والو.", "«بلا ما» + kaal."),
        od(AV, "Als je hoofdpijn hebt, kun je beter water drinken.", "إلا كان عندك حريق الراس، من الأحسن تشرب الما.", "Voorwaarde + advies.", ["من الأحسن تشرب الما. إلا كان عندك حريق الراس،"]),
        lu(AV, "كانتمشى نص ساعة كل نهار من بعد العشا", "Wanneer wandelt deze persoon?", ["elke dag na het avondeten", "elke dag voor het avondeten", "elk weekend"], "*mən bəʿd l-ʿša*."),
    ]),
    ("Vertalen", [
        an(AV, "النعاس مهم بحال الماكلة والرياضة.", "n-nʿās muhimm bḥāl l-makla u r-riyāḍa.", ["{slaap/slapen} is {even belangrijk als/net zo belangrijk als/zo belangrijk als} {eten/voeding} en {sport/beweging/sporten/bewegen}"], "«مهم بحال»: even belangrijk als.", x="نعاس"),
        an(AV, "بلا ما تقلق، غير جرح صغير.", "bla ma tqəlləq, ġīr jərḥ ṣġīr.", ["{maak je geen zorgen/je hoeft je geen zorgen te maken}{,/} het is {maar/slechts/alleen maar} een {kleine wond/klein wondje/wondje}"], "«غير»: maar, slechts.", x="جرح"),
        na(AV, "Je kunt beter wandelen. (tegen een man)", "من {الأحسن/الاحسن} {تتمشى/تمشى}", "*mən l-ʾaḥsən ttməšša*.", x="من الأحسن"),
        na(AV, "koffie zonder suiker", "{/ال}قهوة بلا سكر", "*qəhwa bla sukkər*.", x="سكر"),
        na(AV, "Ik ben gestopt met roken.", "{/أنا }{قطعت الگارو/حبست الگارو/ما بقيتش كانكمي/قطعت الكارو}", "*qəṭṭəʿt l-gāru*.", x="كانقطع"),
    ]),
    ("Zelf spreken", [spreek(AV, "Geef hardop advies aan drie mensen: iemand die slecht slaapt, iemand die te veel zoet eet en iemand met veel stress. Geef elk drie adviezen, van zacht naar dringend. Vertel daarna eerlijk over je eigen gewoontes.",
        """إلا ما كاتنعسش مزيان، من الأحسن تطفي التيليفون. | īla ma katnʿəsš məzyān, mən l-ʾaḥsən ṭṭfi t-tilifūn. | Als je niet goed slaapt, kun je beter je telefoon uitzetten.
كون كنت ف بلاصتك، ما نشربش القهوة العشية. | kūn kunt f blāṣtək, ma nəšrəbš l-qəhwa l-ʿšiyya. | Als ik jou was, zou ik 's avonds geen koffie drinken.""",
        ["Ik gebruikte *mən l-ʾaḥsən* minstens drie keer.", "Ik wisselde zacht en dringend advies af.", "Ik gebruikte *bla ma* en *ma … ġīr*.", "Ik vertelde over mijn eigen gewoontes."],
        "Marokkaanse oma's hebben voor alles een kruid. Vraag eens: «شنو مزيان للكحة؟».")]),
]
toets = [
    ko(AV, "تحليلات | bloedonderzoek\nوقاية | voorkomen\nماكلة صحية | gezond eten\nعطس | hij niesde\nستريس | stress"),
    mk(AV, "Welk advies klinkt het vriendelijkst?", ["من الأحسن تنعس بكري", "خاصك تنعس بكري", "نعس بكري!"], "*Je kunt beter…*", x="من الأحسن"),
    mk(AV, "Is het «ما» in «بلا ما» een ontkenning?", ["nee, het koppelt een werkwoord", "ja", "alleen in de verleden tijd"], "Net als in «قبل ما».", x="بلا ما"),
    mk(AV, "Wat betekent «ما كايعرف غير الدارجة»?", ["Hij spreekt alleen Darija.", "Hij spreekt geen Darija.", "Hij spreekt ook Darija."], "«ما … غير»: alleen maar.", x="ما عليك غير"),
    mk(AV, "Wat meet de dokter met «الطونسيو»?", ["de bloeddruk", "de temperatuur", "het gewicht"], "Van het Franse *tension*.", x="الطونسيو"),
    lu(AV, "دارت العملية البارح، ودابا مرتاحة", "Hoe gaat het met haar?", ["Ze is geopereerd en rust nu.", "Ze wordt morgen geopereerd.", "Ze is bang voor de operatie."], "*dārət l-ʿamaliyya*."),
    lu(AV, "شربي الأعشاب بلا ما تزيدي السكر", "Hoe moet zij de kruidenthee drinken?", ["zonder suiker", "met honing", "met suiker"], "*bla ma tzīdi s-sukkər*."),
    iv(AV, "خرجات بلا ما ___ الباب.", "Ze ging weg zonder de deur dicht te doen.", ["تسد", "سدات", "كاتسد"], "Kaal, zij.", x="بلا ما"),
    iv(AV, "من الأحسن ___ عند الطبيب. (نتي)", "Je kunt beter naar de dokter gaan. (tegen een vrouw)", ["تمشي", "مشيتي", "كاتمشي"], "Kaal, jij.", x="من الأحسن"),
    vh(AV, "Zet «نقص» (minderen) in de toekomst:", "nqes", "ana nti hna", "*ġādi nənqəṣ, tnəqṣi, nnəqṣu*.", tijd="toekomst"),
    od(AV, "Je hoeft alleen maar vroeg op te staan.", "ما عليك غير تفيق بكري.", "«ما عليك غير» + kaal."),
    an(AV, "زدت ف الوزن حيت ما كانديرش الرياضة.", "zədt f l-wəzn ḥīt ma kandīrš r-riyāḍa.", ["ik ben {aangekomen/dikker geworden/zwaarder geworden}{,/} {omdat ik niet sport/omdat ik niet aan sport doe/omdat ik geen sport doe/omdat ik niet beweeg/want ik sport niet/want ik doe niet aan sport}"], "«زاد ف الوزن»: aankomen.", x="زاد ف الوزن"),
    na(AV, "Hij ging weg zonder te betalen.", "{/هو }{خرج/مشا} بلا ما يخلص", "*xrəj bla ma yxəlləṣ*.", x="بلا ما"),
]
les(2, 6, "L70", "Gezondheid en gewoontes", "Goede raad geven", ["advies geven, van zacht tot dringend.", "*zonder te* en *alleen maar* gebruiken.", "over gezonde en ongezonde gewoontes praten."], wd, gr, oef, toets)

# ───────────────────────────── L71 ─────────────────────────────
wd = woorden(2, 6, "L71", """
كونيكطا | kunikṭa | hij ging online | werkwoord | Uit het Frans (*connecter*).
كانكونيكطي | kankunikṭi | ik ben online, ik log in | werkwoord
سطاسيونا | sṭasyuna | hij parkeerde | werkwoord | Uit het Frans (*stationner*).
كانسطاسيوني | kansṭasyuni | ik parkeer | werkwoord
طلع الفوطو | ṭəlləʿ l-fuṭu | upload de foto | uitdrukking
تيليشارجا | tiliššarja | hij downloadde | werkwoord | Uit het Frans (*télécharger*). | تيليشارجى
پارطاجا | parṭaja | hij deelde | werkwoord | Uit het Frans (*partager*). | بارطاجا
كانسكاني | kanskāni | ik scan | werkwoord
طوبيسات | ṭubisāt | bussen | zelfstandig naamwoord (meervoud)
بلايص | blāyəṣ | plaatsen | zelfstandig naamwoord (meervoud) | | بلاصات
طوموبيلتي | ṭumubilti | mijn auto | zelfstandig naamwoord
پورطابل | purṭābl | mobiele telefoon | zelfstandig naamwoord | Uit het Frans (*portable*). | بورطابل
كليماتيزور | klimatizūr | airco | zelfstandig naamwoord | Uit het Frans. | كليم
ميكرو | mikru | computer, magnetron | zelfstandig naamwoord | Uit het Frans.
طروطوار | ṭruṭwār | stoep | zelfstandig naamwoord | Uit het Frans (*trottoir*).
كوافور | kwafūr | kapper (vrouwen) | zelfstandig naamwoord | Uit het Frans.
سيمانات | sīmānāt | weken | zelfstandig naamwoord (meervoud) | Uit het Spaans (*semana*).
كوزينات | kuzīnāt | keukens | zelfstandig naamwoord (meervoud)
رويدة | rwīda | wiel, band | zelfstandig naamwoord | Uit het Spaans (*rueda*).
گانة | gāna | zin, trek | zelfstandig naamwoord | Uit het Spaans (*gana*). «عندي الگانة»: ik heb zin. | گانا
مانطة | manṭa | deken | zelfstandig naamwoord | Uit het Spaans (*manta*).
سبرديلة | sbərdīla | gymschoen, sneaker | zelfstandig naamwoord | Uit het Spaans (*espadrilla*). | سبادري
نورمال | nurmāl | normaal, gewoon | bijvoeglijk naamwoord | Uit het Frans.
ديجا | dija | al, reeds | bijwoord | Uit het Frans (*déjà*).
""")
gr = [
    gram("Een Frans werkwoord in een Marokkaans jasje",
        vb("""كونيكطيت ف الويفي. | kunikṭīt f l-wifi. | Ik heb verbinding gemaakt met de wifi.
فين غادي نسطاسيونيو؟ | fīn ġādi nsṭasyuniw? | Waar gaan we parkeren?"""),
        tekst("Een geleend werkwoord vervoeg je precies zoals «خلى» of «سالا»: het eindigt op een klinker."),
        tabel(["Wie", "Heden", "Verleden"], [
            ["ik", "كانكونيكطي|kankunikṭi", "كونيكطيت|kunikṭīt"], ["hij", "كايكونيكطي|kaykunikṭi", "كونيكطا|kunikṭa"], ["zij", "كاتكونيكطي|katkunikṭi", "كونيكطات|kunikṭāt"], ["wij", "كانكونيكطيو|kankunikṭiw", "كونيكطينا|kunikṭīna"]], [1, 2]),
        waarom("Een taal leent woorden, maar geen regels. Het Nederlands doet hetzelfde: *ik heb gedownload, hij appt*. Het Engelse woord krijgt Nederlandse uitgangen. Zo kan elk Frans werkwoord meteen meedoen in het Darija."),
        letop("Verzin er niet te veel zelf bij. Gebruik de geleende werkwoorden die je echt hoort.")),
    gram("Meervoud en van mij: ook Marokkaans",
        tabel(["Enkelvoud", "Meervoud", "Uit het"], [
            ["طوبيس|ṭūbīs", "طوبيسات|ṭubisāt", "Frans"], ["كوزينة|kuzīna", "كوزينات|kuzīnāt", "Spaans"], ["سيمانة|sīmāna", "سيمانات|sīmānāt", "Spaans"], ["بلاصة|blāṣa", "بلايص|blāyəṣ", "Spaans"], ["طابلة|ṭābla", "طبالي|ṭbāli", "Spaans/Latijn"]], [0, 1]),
        tekst("De meeste leenwoorden krijgen **-āt**. Woorden die al eeuwen in het Darija zitten, zoals «بلاصة», kregen een echt Marokkaans meervoud. Een woord op -a kan ook *-ti* krijgen: «طوموبيلتي» of «الطوموبيل ديالي»."),
        waarom("Aan het meervoud hoor je hoe **oud** een leenwoord is. Een nieuweling krijgt het pak van de plank (*-āt*). Een oude bekende heeft een maatpak.")),
    gram("Waar kwamen ze vandaan?",
        tabel(["Taal", "Waar vooral?", "Voorbeelden"], [
            ["Spaans", "noorden, huis en zee", "كوزينة، رويدة، مانطة|kuzīna, rwīda, manṭa"], ["Frans", "overal: techniek, werk, papieren", "تيليفون، طوموبيل، كاشي|tilifūn, ṭumubīl, kāši"], ["Tamazight", "heel het land", "تامازيرت، ساروت|tamazirt, sārūt"], ["Engels", "jongeren, internet", "ميساج، لايك|mīsāj, layk"]], [2]),
        waarom("Elk leenwoord vertelt geschiedenis. Spaanse woorden kwamen met handel en buren aan de overkant, Franse met de tijd van het protectoraat en de scholen, en het Tamazight was er al voordat er Arabisch werd gesproken."),
        letop("Hoe meer Frans, hoe *stadser* het klinkt. Bij oma op het platteland begrijpt men «الما بارد» beter dan een half Franse zin.")),
    gram("Gesprek: half Darija, half Frans",
        vb("""تعطلتي! فين كنتي؟ | tʿəṭṭəlti! fīn kunti? | Je bent laat! Waar was je?
ما لقيتش فين نسطاسيوني. سطاسيونيت حدا الطروطوار. | ma lqītš fīn nsṭasyuni. sṭasyunīt ḥda ṭ-ṭruṭwār. | Ik kon nergens parkeren. Ik heb bij de stoep geparkeerd.
ديجا طلبنا القهوة. واش عندك الگانة تاكلي؟ | dija ṭləbna l-qəhwa. wāš ʿəndək l-gāna tākli? | We hebben al koffie besteld. Heb je trek? (tegen een vrouw)
لا، غير نكونيكطي ف الويفي ونوريك الفوطو. | la, ġīr nkunikṭi f l-wifi u nwərrīk l-fuṭu. | Nee, laat me even verbinden met de wifi, dan laat ik je de foto zien.
پارطاجيها معانا ف الگروب! | parṭajīha mʿāna f l-grūp! | Deel hem met ons in de groep!
نورمال، دابا! | nurmāl, dāba! | Natuurlijk, meteen!"""),
        letop("Tel de geleende woorden: minstens tien. Toch is elke zin Marokkaans, want de bouw en de uitgangen zijn dat ook.")),
]
oef = [
    ("Woorden herkennen", [
        ko(LW, "پورطابل | mobiele telefoon\nكليماتيزور | airco\nطروطوار | stoep\nرويدة | wiel, band\nمانطة | deken"),
        ko(LW, "كونيكطا | hij ging online\nسطاسيونا | hij parkeerde\nپارطاجا | hij deelde\nتيليشارجا | hij downloadde\nديجا | al"),
        lu(LW, "ما عنديش الگانة", "Wat hoor je?", ["Ik heb geen zin.", "Ik heb geen geld.", "Ik heb geen tijd."], "*l-gāna*: zin, trek."),
        mk(LW, "Je auto heeft een lekke band. Welk woord heb je nodig?", ["رويدة", "مانطة", "سبرديلة"], "Uit het Spaanse *rueda*.", x="رويدة"),
    ]),
    ("Geleend en vervoegd", [
        vv(LW, "Vervoeg «كونيكطا» in het verleden:", [("ik", "كونيكطيت", "kunikṭīt"), ("zij (één vrouw)", "كونيكطات", "kunikṭāt"), ("wij", "كونيكطينا", "kunikṭīna")], "Zoals «خلى»."),
        iv(LW, "فين ___ الطوموبيل البارح؟", "Waar heb je gisteren de auto geparkeerd?", ["سطاسيونيتي", "سطاسيونا", "كاتسطاسيوني"], "Jij, verleden: *-īti*.", x="سطاسيونا"),
        iv(LW, "عافاك، ___ التصاور ف الگروب.", "Deel de foto's in de groep alsjeblieft. (tegen een man)", ["پارطاجي", "پارطاجا", "كاتپارطاجي"], "Opdracht: *-i*.", x="پارطاجا"),
        mk(LW, "Wat is het meervoud van «طوبيس»?", ["طوبيسات", "طوابس", "طوبيسين"], "Nieuw leenwoord: *-āt*.", x="طوبيسات"),
        mk(LW, "Waarom heeft «بلاصة» het meervoud «بلايص»?", ["het is een oud leenwoord", "het is een Frans woord", "het is vrouwelijk"], "Een maatpak na eeuwen gebruik.", x="بلايص"),
        lu(LW, "تيليشارجيت الفيلم ف الپورطابل", "Wat deed deze persoon?", ["een film op de telefoon downloaden", "een film op de computer kijken", "een foto op de telefoon maken"], "*tiliššarjīt*: ik downloadde."),
    ]),
    ("Zinnen bouwen", [
        od(LW, "We hebben al drie weken geen airco.", "هادي تلاتة د السيمانات ما عندناش الكليماتيزور.", "«هادي» + tijd vooraan.", ["ما عندناش الكليماتيزور هادي تلاتة د السيمانات."]),
        od(LW, "Ik kan geen verbinding maken met internet.", "ما نقدرش نكونيكطي ف الأنترنيت.", "«نقدر» + kaal."),
        lu(LW, "شريت سبرديلة جديدة باش نجري", "Wat kocht deze persoon?", ["hardloopschoenen", "een sportbroek", "een nieuwe fiets"], "*sbərdīla*: gymschoen."),
    ]),
    ("Vertalen", [
        an(LW, "ما تسطاسيونيش هنا، غادي يديو ليك الطوموبيل.", "ma tsṭasyunīš hna, ġādi yddiw līk ṭ-ṭumubīl.", ["parkeer {hier niet/niet hier}{,/} ze {gaan je auto meenemen/nemen je auto mee/zullen je auto meenemen/slepen je auto weg/gaan je auto wegslepen}"], "Verbod: *ma t…š*.", x="كانسطاسيوني"),
        an(LW, "ديجا كليت، ما عنديش الگانة.", "dija klīt, ma ʿəndīš l-gāna.", ["ik heb al gegeten{,/} ik heb geen {trek/zin/honger}"], "«ديجا»: al.", x="ديجا"),
        na(LW, "Ik heb zin in koffie.", "عندي {الگانة/گانة/الكانة} {ف /د /}{/ال}قهوة", "*ʿəndi l-gāna f l-qəhwa*.", x="گانة"),
        na(LW, "Waar kan ik parkeren?", "فين {نقدر /ممكن /يمكن ليا /}نسطاسيوني", "*fīn nəqdər nsṭasyuni?*", x="كانسطاسيوني"),
        na(LW, "Ik heb al betaald.", "{ديجا/أنا ديجا} خلصت", "*dija xəlləṣt*.", x="ديجا"),
    ]),
    ("Zelf spreken", [spreek(LW, "Kijk rond in je huis en noem hardop twintig dingen. Zeg bij elk of het woord Arabisch, Frans of Spaans klinkt. Vertel daarna over je telefoongebruik met geleende werkwoorden.",
        """المانطة والرويدة جاو من السبليونية، والكليماتيزور من الفرنسية. | l-manṭa u r-rwīda jāw mən s-sbəlyūniyya, u l-klimatizūr mən l-fransiyya. | Deken en wiel komen uit het Spaans en airco uit het Frans.
كانكونيكطي الصباح، كانپارطاجي شي تصاور، ومن بعد كانطفيه. | kankunikṭi ṣ-ṣbāḥ, kanparṭaji ši tṣāwər, u mən bəʿd kanṭfīh. | Ik ga 's ochtends online, deel wat foto's en zet hem daarna uit.""",
        ["Ik noemde minstens vijf leenwoorden uit het Frans.", "Ik noemde minstens drie leenwoorden uit het Spaans.", "Ik vervoegde drie geleende werkwoorden.", "Ik gebruikte een meervoud op *-āt*."],
        "Kom je er niet uit? Probeer het Franse woord met een Marokkaans accent. De kans is groot dat het bestaat.")]),
]
toets = [
    ko(LW, "ميكرو | computer, magnetron\nنورمال | normaal\nسبرديلة | gymschoen\nكوافور | kapper (vrouwen)\nطوبيسات | bussen"),
    mk(LW, "Als welk werkwoord vervoeg je «كونيكطا»?", ["خلى", "كتب", "شاف"], "Het eindigt op een klinker.", x="كونيكطا"),
    mk(LW, "Uit welke taal komen «كوزينة» en «سيمانة»?", ["Spaans", "Frans", "Engels"], "*Cocina* en *semana*.", x="كوزينة"),
    mk(LW, "Hoe zeg je \"zij parkeerde\"?", ["سطاسيونات", "سطاسيونا", "سطاسيونيت"], "Zij: *-āt*.", x="سطاسيونا"),
    mk(LW, "Wat betekent «الفوطو ديجا ف الگروب»?", ["De foto staat al in de groep.", "Deel de foto in de groep.", "De foto staat nog niet in de groep."], "«ديجا»: al.", x="ديجا"),
    lu(LW, "طفي الكليماتيزور، فيا البرد", "Wat vraagt deze persoon?", ["de airco uitzetten", "de deken geven", "het raam dichtdoen"], "*ṭfi l-klimatizūr*."),
    lu(LW, "الدراري كايمشيو على الطروطوار", "Waar lopen de kinderen?", ["op de stoep", "op de weg", "in de tuin"], "*ṭ-ṭruṭwār*."),
    iv(LW, "كل نهار ___ ف الأنترنيت باش نقرا الخبار.", "Elke dag ga ik online om het nieuws te lezen.", ["كانكونيكطي", "كونيكطيت", "نكونيكطي"], "Heden: *kan-*.", x="كانكونيكطي"),
    iv(LW, "واش ___ الطوموبيل حدا الدار؟", "Hebben jullie de auto bij het huis geparkeerd?", ["سطاسيونيتو", "سطاسيوناو", "سطاسيونينا"], "Jullie: *-ītu*.", x="سطاسيونا"),
    od(LW, "Er waren geen plaatsen, dus ik ging te voet.", "ما كانوش البلايص، داكشي علاش مشيت على رجليا.", "«بلايص» is meervoud."),
    an(LW, "الرويدة تفشات ف نص الطريق.", "r-rwīda tfəššat f nəṣṣ ṭ-ṭrīq.", ["{de/mijn} band {liep onderweg leeg/ging onderweg lek/is onderweg leeggelopen/liep halverwege leeg/liep midden op de weg leeg/is halverwege leeggelopen/is midden op de weg leeggelopen}"], "Vanzelf, met *t-*: leeglopen.", x="رويدة"),
    na(LW, "Deel de foto. (tegen een man)", "{پارطاجي/بارطاجي} {الفوطو/التصويرة}", "*parṭaji l-fuṭu*.", x="پارطاجا"),
    na(LW, "Ik heb geen zin.", "ما {عنديش/عندي} {الگانة/گانة/الكانة}", "*ma ʿəndīš l-gāna*.", x="گانة"),
]
les(2, 6, "L71", "Frans en Spaans in het Darija", "Leenwoorden herkennen en gebruiken", ["leenwoorden uit het Frans en Spaans herkennen.", "een geleend werkwoord vervoegen.", "het meervoud van leenwoorden maken."], wd, gr, oef, toets)

# ───────────────────────────── L72 ─────────────────────────────
wd = woorden(2, 6, "L72", """
راه | rāh | echt, hoor;want | tussenwoord | Geeft nadruk. Ook met een uitgang: «راني», «راك», «راها».
راني | rāni | ik ben echt, ik … hoor | tussenwoord
راك | rāk | je bent echt, je … hoor | tussenwoord
غير باش | ġīr bāš | alleen om | uitdrukking
إيوا | īwa | nou, en dan? | tussenwoord
وا | wa | hé!, kom op! | tussenwoord | Voor een naam: «وا كريم!».
سمعني | sməʿni | luister naar me | uitdrukking
خليني نكمل | xəllīni nkəmməl | laat me uitpraten | uitdrukking
ما تقاطعنيش | ma tqāṭəʿnīš | onderbreek me niet | uitdrukking
شنو قصدك؟ | šnu qəṣdək? | wat bedoel je? | uitdrukking
هاداك هو المشكل | hadāk huwa l-muškil | dat is juist het probleem | uitdrukking
نقاش | niqāš | discussie | zelfstandig naamwoord
موضوع | məwḍūʿ | onderwerp | zelfstandig naamwoord
حجة | ḥujja | argument | zelfstandig naamwoord
مثال | mitāl | voorbeeld | zelfstandig naamwoord
حتى إلا | ḥtta īla | ook al, zelfs als | voegwoord
واخا هاكداك | wāxxa hākdāk | toch, desondanks | uitdrukking
على الأقل | ʿla l-ʾaqəll | tenminste | bijwoord
بلا مبالغة | bla mubālaġa | zonder overdrijven | uitdrukking
هاكا ولا كتر | hāka wəlla ktər | zo ongeveer | uitdrukking
""")
gr = [
    gram("Rāh: het woordje dat overal in zit",
        vb("""راه الما سخون، بالاك! | rāh l-ma sxūn, bālāk! | Het water is heet hoor, pas op!
راني عيان. | rāni ʿəyyān. | Ik ben echt moe.
ما تنساش، راه غدا الامتحان. | ma tənsāš, rāh ġədda l-imtiḥān. | Vergeet niet: morgen is het examen, hè."""),
        tekst("**«راه»** betekent: *let op, dit moet je weten*. Je zet het voor een zin als de ander iets niet weet, vergeet of niet gelooft."),
        tabel(["Wie", "Vorm", "Voorbeeld"], [
            ["ik", "راني|rāni", "راني جاي|rāni jāy"], ["jij", "راك|rāk", "راك غالط|rāk ġāləṭ"], ["hij / het", "راه|rāh", "راه ف الدار|rāh f d-dār"], ["zij", "راها|rāha", "راها ناعسة|rāha nāʿsa"], ["wij", "رانا|rāna", "رانا هنا|rāna hna"], ["zij (groep)", "راهم|rāhum", "راهم جاو|rāhum jāw"]], [1, 2]),
        waarom("«راه» komt van *zie hem!* Je wijst als het ware met je vinger. Het Nederlands heeft er kleine woordjes voor: *hoor, hè, toch, echt*. Zonder zulke woordjes is een zin niet fout, maar kaal. Mét klink je als iemand die er woont.")),
    gram("Vier kleine woorden, vier gebaren",
        tabel(["Woord", "Gebaar", "Voorbeeld"], [
            ["زعما|zəʿma", "ik leg uit, of: zogenaamd", "زعما نتا اللي طيبتي؟|zəʿma nta lli ṭəyyəbti?"], ["ياك؟|yāk?", "zeg maar ja", "غادي تجي، ياك؟|ġādi tji, yāk?"], ["إيوا|īwa", "ga door / nou dan", "إيوا، ومن بعد؟|īwa, u mən bəʿd?"], ["بصح|b-ṣəḥḥ", "echt waar / maar", "بصح؟ ما عرفتش!|b-ṣəḥḥ? ma ʿrəftš!"]], [0, 2]),
        waarom("Deze woorden sturen het gesprek, niet de inhoud. «ياك؟» gooit de bal naar de ander, «إيوا» gooit hem terug. Een discussie zonder deze woorden is als tennissen tegen een muur."),
        letop("«زعما» kan een beetje spottend zijn: *zogenaamd heb jij gekookt?* De toon doet het werk.")),
    gram("Ook al, toch, tenminste",
        vb("""حتى إلا كان غالي، غادي نشريه. | ḥtta īla kān ġāli, ġādi nəšrīh. | Ook al is het duur, ik koop het.
الجو خايب، وواخا هاكداك خرجنا. | j-jəww xāyb, u wāxxa hākdāk xrəjna. | Het weer was slecht en toch gingen we naar buiten.
على الأقل عيط ليا! | ʿla l-ʾaqəll ʿəyyəṭ liya! | Bel me tenminste!"""),
        waarom("Met «حتى إلا» geef je de ander alvast zijn beste argument cadeau en zeg je dat het niets uitmaakt. Dat is sterker dan tegenspreken. Na «إلا» staat ook hier de verleden tijd.")),
    gram("Een discussie: moeten kinderen een telefoon?",
        vb("""راه الدراري اليوم ما كايخرجوش من الپورطابل! | rāh d-drāri l-yūm ma kayxərjūš mən l-purṭābl! | Kinderen komen tegenwoordig niet meer van hun mobiel af, hoor!
إيوا، شنو بغيتي؟ حتى حنا بحالهم. | īwa, šnu bġīti? ḥtta ḥna bḥālhum. | Ja, wat wil je? Wij zijn precies zo.
خليني نكمل! أنا كانهضر على ولاد عندهم ست سنين. | xəllīni nkəmməl! āna kanhḍər ʿla wlād ʿəndhum sətt snīn. | Laat me uitpraten! Ik heb het over kinderen van zes jaar.
زعما نمنعوه عليهم كامل؟ راه المدرسة كاتخدم بيه. | zəʿma nmənʿūh ʿlīhum kāməl? rāh l-mədrāsa katxdəm bīh. | Bedoel je dat we hem helemaal verbieden? De school werkt er ook mee, hè.
ما قلتش كامل. على الأقل ماشي ف الليل، ياك؟ | ma qəltš kāməl. ʿla l-ʾaqəll māši f l-līl, yāk? | Ik zei niet helemaal. Tenminste niet 's avonds, toch?
هنا عندك الحق. صافي، تافقنا! | hna ʿəndək l-ḥəqq. ṣāfi, tāfəqna! | Daar heb je gelijk in. Goed, afgesproken!"""),
        letop("Marokkanen praten graag door elkaar heen en hard. Dat is geen ruzie, maar betrokkenheid. «خليني نكمل» mag je rustig lachend zeggen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(DI, "نقاش | discussie\nموضوع | onderwerp\nحجة | argument\nمثال | voorbeeld\nعلى الأقل | tenminste"),
        ko(DI, "خليني نكمل | laat me uitpraten\nشنو قصدك؟ | wat bedoel je?\nسمعني | luister naar me\nحتى إلا | ook al\nواخا هاكداك | toch"),
        lu(DI, "راني جاي", "Wat hoor je?", ["Ik kom eraan hoor.", "Hij komt eraan.", "Kom hier."], "*rāni*: ik + nadruk."),
        mk(DI, "Iemand valt je steeds in de rede. Wat zeg je?", ["ما تقاطعنيش", "شنو قصدك؟", "على الأقل"], "*Onderbreek me niet.*", x="ما تقاطعنيش"),
    ]),
    ("Het goede woordje", [
        iv(DI, "___ الطريق مسدودة، دور من هنا.", "De weg is afgesloten hoor, ga hierlangs.", ["راه", "ياك", "على الأقل"], "Nieuwe informatie: «راه».", x="راه"),
        iv(DI, "غادي تعاونني، ___؟", "Je gaat me helpen, toch?", ["ياك", "راه", "زعما"], "Je verwacht *ja*.", x="ياك؟"),
        iv(DI, "ختي ___ ناعسة، بشوية!", "Mijn zus slaapt hoor, zachtjes!", ["راها", "راني", "راك"], "Zij: *rāha*.", x="راه"),
        mk(DI, "Je vriend zegt dat hij de afwas deed, maar de vaat staat er nog. Wat zeg je?", ["زعما غسلتي الطباسل؟", "ياك غسلت الطباسل؟", "راني غسلت الطباسل"], "Spottend: *zogenaamd*.", x="زعما"),
        mk(DI, "Wat betekent «حتى إلا بكيتي، ما غاديش نبدل رأيي»?", ["Ook al huil je, ik verander niet van mening.", "Als je huilt, verander ik van mening.", "Huil niet, ik verander van mening."], "«حتى إلا»: ook al.", x="حتى إلا"),
        lu(DI, "إيوا، وشنو قال ليك؟", "Wat doet deze persoon?", ["je aansporen om door te vertellen", "zeggen dat je moet stoppen", "het niet met je eens zijn"], "*īwa*: ga door."),
    ]),
    ("Zinnen bouwen", [
        od(DI, "Ook al regent het, we gaan toch.", "حتى إلا صبات الشتا، غادي نمشيو.", "«حتى إلا» + verleden.", ["غادي نمشيو حتى إلا صبات الشتا،"]),
        od(DI, "Geef me tenminste één voorbeeld.", "على الأقل عطيني شي مثال.", "«على الأقل» vooraan.", ["عطيني على الأقل شي مثال.", "عطيني شي مثال على الأقل."]),
        lu(DI, "راك غالط، الموضوع ماشي هو هداك", "Wat zegt deze persoon?", ["Je vergist je, daar gaat het niet over.", "Je hebt gelijk, daar gaat het over.", "Ik vergis me."], "*rāk ġāləṭ*."),
    ]),
    ("Vertalen", [
        an(DI, "راه ما كاينش الوقت، خاصنا نقررو دابا.", "rāh ma kāynš l-wəqt, xəṣṣna nqərrru dāba.", ["er is {/echt }geen tijd{/ hoor/ meer}{,/} {we/wij} moeten nu {beslissen/besluiten/een beslissing nemen}"], "«راه» geeft nadruk.", x="راه"),
        an(DI, "شنو قصدك؟ عطيني مثال.", "šnu qəṣdək? ʿṭīni mitāl.", ["wat bedoel je? geef me een voorbeeld", "wat bedoel je? geef een voorbeeld"], "Handig in elke discussie.", x="مثال"),
        na(DI, "Laat me uitpraten! (tegen een man)", "خليني {نكمل/نسالي/نهضر}", "*xəllīni nkəmməl*.", x="خليني نكمل"),
        na(DI, "Ik ben echt moe. (een man)", "راني عيان", "*rāni ʿəyyān*.", x="راني"),
        na(DI, "Je komt morgen, toch? (tegen een man)", "{غادي تجي/جاي} غدا{،/} ياك", "*ġādi tji ġədda, yāk?*", x="ياك؟"),
    ]),
    ("Zelf spreken", [spreek(DI, "Voer hardop een felle maar vriendelijke discussie met twee stemmen, over een onderwerp dat je bezighoudt. Elk krijgt drie beurten. Gebruik *rāh, zəʿma, yāk, īwa* en laat ze aan het eind tot een afspraak komen.",
        """راه الطوموبيلات كايوسخو الهوا! — إيوا، وكيفاش غادي نمشي للخدمة؟ | rāh ṭ-ṭumubilāt kaywəssxu l-hwa! — īwa, u kīfāš ġādi nəmši l-l-xədma? | Auto's vervuilen de lucht hoor! — Nou, en hoe moet ik dan naar mijn werk?
على الأقل نهار واحد ف السيمانة بالبيسكليت، ياك؟ | ʿla l-ʾaqəll nhār wāḥəd f s-sīmāna b l-bisklīt, yāk? | Tenminste één dag in de week met de fiets, toch?""",
        ["Ik gebruikte *rāh* met minstens drie personen.", "Ik gebruikte *yāk*, *īwa* en *zəʿma*.", "Ik gaf een argument en een voorbeeld.", "De discussie eindigde met *tāfəqna*."],
        "Luister naar een Marokkaanse talkshow en turf hoe vaak je «راه» hoort. Je bent zo bij de vijftig.")]),
]
toets = [
    ko(DI, "غير باش | alleen om\nإيوا | nou, en dan?\nبلا مبالغة | zonder overdrijven\nهاداك هو المشكل | dat is juist het probleem\nموضوع | onderwerp"),
    mk(DI, "Wat doet «راه» in een zin?", ["het geeft nadruk", "het maakt een vraag", "het maakt de zin verleden tijd"], "*Hoor, echt, let op.*", x="راه"),
    mk(DI, "Welke vorm hoort bij «حنا»?", ["رانا", "راني", "راهم"], "Wij: *rāna*.", x="راه"),
    mk(DI, "Wat verwacht je na «ياك؟»?", ["een ja", "een nee", "een getal"], "*Toch?*", x="ياك؟"),
    mk(DI, "Wat betekent «كان مريض، وواخا هاكداك جا»?", ["Hij was ziek en kwam toch.", "Hij was ziek en kwam niet.", "Hij kwam omdat hij ziek was."], "«واخا هاكداك»: toch.", x="واخا هاكداك"),
    lu(DI, "راهم وصلو، حل الباب!", "Waarom moet de deur open?", ["Ze zijn er.", "Ze gaan weg.", "Hij is er."], "*rāhum wəṣlu*."),
    lu(DI, "بلا مبالغة، تسنيتك ساعتين", "Wat zegt deze persoon?", ["Zonder overdrijven, ik wachtte twee uur op je.", "Overdrijf niet, ik wachtte een uur.", "Je hebt twee uur op me gewacht."], "*tsənnītək sāʿtayn*."),
    iv(DI, "نتا ___ مازال صغير، ما تعرفش.", "Jij bent nog jong hoor, je weet het niet.", ["راك", "راني", "راها"], "Jij: *rāk*.", x="راك"),
    iv(DI, "___ إلا ما عندكش الفلوس، أجي معانا.", "Ook al heb je geen geld, kom met ons mee.", ["حتى", "غير", "بلا"], "«حتى إلا»: ook al.", x="حتى إلا"),
    od(DI, "Dat is juist het probleem: niemand luistert.", "هاداك هو المشكل، حتى واحد ما كايسمع.", "«حتى واحد ما».", ["حتى واحد ما كايسمع. هاداك هو المشكل،"]),
    an(DI, "جيت غير باش نسلم عليكم.", "jīt ġīr bāš nsəlləm ʿlīkum.", ["ik {kwam/kom/ben} {alleen/alleen maar/enkel} {/even }om jullie te {groeten/begroeten}", "ik ben {alleen/alleen maar/enkel} gekomen om jullie te {groeten/begroeten}"], "«غير باش»: alleen om.", x="غير باش"),
    na(DI, "Wat bedoel je? (tegen een man)", "{شنو/آش/شنو هو} {قصدك/كاتقصد/بغيتي تقول}", "*šnu qəṣdək?*", x="شنو قصدك؟"),
    na(DI, "Zij is echt boos.", "راها {كاعية/معصبة/مقلقة/مگلوبة}", "*rāha kāʿya*.", x="راه"),
]
les(2, 6, "L72", "Een discussie", "Meepraten met kleine woordjes", ["meedoen aan een discussie.", "*rāh, zəʿma, yāk* en *īwa* goed gebruiken.", "tegenwerpen met *ook al*, *toch* en *tenminste*."], wd, gr, oef, toets)

# ───────────────────────────── H18 ─────────────────────────────
gr = [
    gram("Overzicht: periode 5 en 6 in één tabel",
        tabel(["Je wilt…", "Darija", "Les"], [
            ["iemand aanwijzen", "الراجل اللي…|r-rājəl lli…", "49"], ["over vroeger vertellen", "كنت كان…|kunt kan…", "50"], ["zeggen dat iets stuk ging", "تهرس|thərrəs", "56"], ["een plan maken", "إلا جيتي…|īla jīti…", "61"], ["dromen", "كون كنت…|kūn kunt…", "62"], ["je mening geven", "كانضن بلي…|kanḍənn bəlli…", "64"], ["doorvertellen", "قال بلي…|qāl bəlli…", "65"], ["toestaan", "خلاني…|xəllāni…", "69"]], [1]),
        waarom("Acht zinsbegins. Wie die acht vlot kan afmaken, zit op A2 en bijna op B1. De rest is woordenschat, en die groeit vanzelf als je blijft praten.")),
    gram("Overzicht: na welk woord komt welke vorm?",
        tabel(["Kale vorm", "Verleden tijd"], [
            ["باش، قبل ما، بلا ما|bāš, qbəl ma, bla ma", "إلا، كون|īla, kūn"], ["خاصك، ممكن، يمكن|xəṣṣək, mumkin, yəmkən", "بعد ما، ملي|bəʿd ma, məlli"], ["من الأحسن، خليه|mən l-ʾaḥsən, xəllīh", "حتى إلا|ḥtta īla"]], [0, 1]),
        waarom("Links staat steeds iets wat nog **niet gebeurd** is: een doel, een plicht, een mogelijkheid. Rechts iets wat al klaar is of wat je je als klaar voorstelt. Eén idee, twee kolommen.")),
    gram("Een volledig gesprek",
        vb("""ولدي بغا يحبس القراية ويخدم! | wəldi bġa yḥbəs l-qrāya u yxdəm! | Mijn zoon wil stoppen met school en gaan werken!
وشنو قلتي ليه؟ | u šnu qəlti līh? | En wat heb je hem gezegd?
قلت ليه: إلا جبتي الباك، نخليك دير اللي بغيتي. | qəlt līh: īla jəbti l-bāk, nxəllīk ddīr lli bġīti. | Ik zei: als je je diploma haalt, mag je doen wat je wilt.
عندك الحق. راه بلا ديپلوم صعيبة. | ʿəndək l-ḥəqq. rāh bla diplūm ṣʿība. | Je hebt gelijk. Zonder diploma is het echt moeilijk.
قال ليا بلي صاحبو خدام وكايربح مزيان. | qāl liya bəlli ṣāḥbu xəddām u kayrbəḥ məzyān. | Hij zei dat zijn vriend werkt en goed verdient.
كون كنت ف بلاصتك، نخليه يجرب الصيف. من بعد غادي يفهم! | kūn kunt f blāṣtək, nxəllīh yjərrəb ṣ-ṣīf. mən bəʿd ġādi yfhəm! | Als ik jou was, zou ik hem een zomer laten proberen. Daarna begrijpt hij het wel!"""),
        letop("In zes zinnen: een voorwaarde, een verbod dat geen verbod is, een mening, een doorvertelling en een advies.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "تربية | opvoeding\nنقاش | discussie\nرياضة | sport\nپورطابل | mobiele telefoon\nقواعد | regels"),
        ko(V, "على الأقل | tenminste\nبلا ما | zonder te\nديجا | al\nمسموح | toegestaan\nحتى إلا | ook al"),
        lu(TO, "ما خلاهاش تسوق الطوموبيل", "Wat mocht niet van hem?", ["Zij mocht de auto niet rijden.", "Hij mocht de auto niet rijden.", "Zij mocht de auto niet kopen."], "*ma xəllāhāš*: hij liet haar niet."),
        mk(AV, "Welk woord past bij de dokter?", ["التحليلات", "السبورة", "الطروطوار"], "Bloedonderzoek.", x="تحليلات"),
    ]),
    ("Kaal of verleden?", [
        iv(KA, "خرج قبل ما ___ الضيوف.", "Hij vertrok voordat de gasten aankwamen.", ["يوصلو", "وصلو", "كايوصلو"], "«قبل ما» + kaal.", x="قبل ما"),
        iv(AL, "إلا ___ الدار نقية، غادي نفرح.", "Als ik het huis schoon aantref, ben ik blij.", ["لقيت", "نلقى", "كانلقى"], "«إلا» + verleden.", x="إلا"),
        iv(AV, "ما تخرجش بلا ما ___ ليا.", "Ga niet weg zonder het me te zeggen.", ["تقول", "قلتي", "كاتقول"], "«بلا ما» + kaal.", x="بلا ما"),
        mk(ZO, "Welke zin is een droom?", ["كون كان عندي الوقت، كون تعلمت الطبخ", "إلا كان عندي الوقت، نتعلم الطبخ", "ملي يكون عندي الوقت، نتعلم الطبخ"], "«كون»: het is niet zo.", x="كون"),
        vt(TO, "Zet «خلى» in de verleden tijd:", "khella", "ana huwa hna", "*xəllīt, xəlla, xəllīna*."),
    ]),
    ("Zinnen bouwen", [
        od(TO, "De dokter laat me geen zout eten.", "الطبيب ما كايخلينيش ناكل الملحة.", "«خلى» in het heden + kaal."),
        od(DI, "Ik zei het je toch, de auto is kapot!", "راني قلت ليك، الطوموبيل خاسرة!", "«راني» geeft nadruk.", ["الطوموبيل خاسرة! راني قلت ليك،"]),
        lu(LW, "ديجا سطاسيونات، غادي تطلع دابا", "Wat hoor je?", ["Ze heeft al geparkeerd, ze komt nu naar boven.", "Ze zoekt nog een parkeerplek.", "Ze is al vertrokken."], "*dija sṭasyunāt*."),
    ]),
    ("Vertalen", [
        an(DV, "مي ديما كاتقول ليا بلي خاصني نرتاح.", "mmi dīma katqūl liya bəlli xəṣṣni nərtāḥ.", ["mijn moeder zegt {me /}altijd dat ik {moet uitrusten/moet rusten/uit moet rusten/rust moet nemen}", "mijn moeder zegt altijd {tegen me /tegen mij /}dat ik {moet uitrusten/moet rusten/uit moet rusten/rust moet nemen}"], "«بلي» + «خاصني».", x="مي"),
        an(DI, "حتى إلا ما ربحناش، لعبنا مزيان.", "ḥtta īla ma rbəḥnāš, ləʿbna məzyān.", ["ook al {hebben we niet gewonnen/wonnen we niet}{,/} {we hebben goed gespeeld/we speelden goed/hebben we goed gespeeld}"], "«حتى إلا»: ook al.", x="حتى إلا"),
        na(AV, "Je kunt beter wachten. (tegen een man)", "من {الأحسن/الاحسن} تتسنى", "*mən l-ʾaḥsən ttsənna*.", x="من الأحسن"),
        na(TO, "Laat ze spelen. (tegen een man)", "خليهم يلعبو", "*xəllīhum yləʿbu*.", x="خليت"),
        na(ME, "Ik denk dat hij gelijk heeft.", "{/أنا }{كانضن/كانظن} {بلي/باللي} {/هو }{عندو/معاه} الحق", "*kanḍənn bəlli ʿəndu l-ḥəqq*.", x="كانضن بلي"),
    ]),
    ("Zelf spreken", [spreek(DI, "Praat hardop drie minuten over een onderwerp naar keuze (school, gezondheid of telefoons): je mening, wat anderen zeggen, een voorwaarde, een droom, een advies en een conclusie.",
        """ف نظري، الدراري خاصهم الرياضة كتر من الپورطابل. | f naḍari, d-drāri xəṣṣhum r-riyāḍa ktər mən l-purṭābl. | Volgens mij hebben kinderen meer behoefte aan sport dan aan een mobiel.
كون كنت مدير د المدرسة، كون درت الرياضة كل نهار. | kūn kunt mudīr d l-mədrāsa, kūn dərt r-riyāḍa kul nhār. | Als ik schooldirecteur was, zou ik elke dag sport geven.""",
        ["Ik gebruikte minstens zes van de acht zinsbegins.", "De vormen na *īla, bāš* en *bla ma* klopten.", "Ik gebruikte *rāh* en *yāk*.", "Ik sprak drie minuten zonder te stoppen."],
        "Loop je vast? Zeg «كيفاش غادي نقول…» (*hoe zal ik het zeggen*) en ga door. Stilte is erger dan een fout.")]),
]
toets = [
    ko(V, "ثانوية | middelbare school\nأعشاب | kruiden\nمانطة | deken\nحجة | argument\nعقوبة | straf"),
    mk(KA, "Welk rijtje krijgt de **kale vorm**?", ["باش، بلا ما، خاصك", "إلا، كون، بعد ما", "ملي، حتى إلا، كون"], "Nog niet gebeurd.", x="باش"),
    mk(TO, "Hoe zeg je \"Ik mag van mijn baas thuis werken\"?", ["المدير كايخليني نخدم ف الدار", "المدير كانخليه يخدم ف الدار", "كانخلي المدير نخدم ف الدار"], "Hij laat mij: *kayxəllīni*.", x="خلاني"),
    mk(LW, "Wat is het verleden van «كانكونيكطي»?", ["كونيكطيت", "كونيكطات", "غادي نكونيكطي"], "Ik: *-īt*.", x="كونيكطا"),
    mk(DI, "Welk woord maakt \"Het is koud, hoor!\"?", ["راه البرد", "ياك البرد", "إيوا البرد"], "«راه»: hoor.", x="راه"),
    lu(AV, "بلا ما تتسناني، غادي نتعطل", "Wat zegt deze persoon?", ["Je hoeft niet op me te wachten.", "Wacht op me.", "Je bent te laat."], "Vooraan: het hoeft niet."),
    lu(TO, "الواليدين خلاوني نختار", "Wat hoor je?", ["Ik mocht zelf kiezen van mijn ouders.", "Mijn ouders kozen voor mij.", "Ik liet mijn ouders kiezen."], "*xəllāwni nəxtār*."),
    iv(AV, "ما كايشرب ___ الما.", "Hij drinkt alleen maar water.", ["غير", "بلا", "حتى"], "«ما … غير».", x="ما عليك غير"),
    iv(DI, "___ إلا كنت عيان، غادي نجي.", "Ook al ben ik moe, ik kom.", ["حتى", "غير", "وا"], "«حتى إلا».", x="حتى إلا"),
    vh(ME, "Vervoeg in het heden: «ختار» (kiezen)", "khtar", "ana nti hna", "*kanxtār, katxtāri, kanxtāru*."),
    vv(DI, "Zeg *rāh* met de goede persoon:", [("ik", "راني", "rāni"), ("zij (één vrouw)", "راها", "rāha"), ("zij (groep)", "راهم", "rāhum")], "Dezelfde uitgangen als altijd."),
    od(AV, "Je hoeft alleen maar elke dag een half uur te wandelen.", "ما عليك غير تتمشى نص ساعة كل نهار.", "«ما عليك غير» + kaal.", ["ما عليك غير تتمشى كل نهار نص ساعة."]),
    an(LW, "سطاسيونيت بعيد وجيت على رجليا.", "sṭasyunīt bʿīd u jīt ʿla rəjliya.", ["ik {parkeerde ver weg/heb ver weg geparkeerd/parkeerde ver} en {/ik }{kwam/ben} {te voet/lopend}{/ gekomen}"], "«على رجليا»: te voet.", x="سطاسيونا"),
    na(TO, "Mogen we hier parkeren?", "واش {مسموح/ممكن/يمكن لينا/نقدرو} نسطاسيونيو هنا", "*wāš məsmūḥ nsṭasyuniw hna?*", x="مسموح"),
]
les(2, 6, "H18", "Herhaling periode 5 en 6", "Van verhaal tot discussie", ["de belangrijkste zinsbegins van dit halfjaar vlot gebruiken.", "de goede werkwoordsvorm kiezen na elk voegwoord.", "drie minuten over een onderwerp praten."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 69 tot en met 72 in je flashcards. Daarna ben je klaar voor periodetoets 6 en de niveau-evaluatie.")

# ───────────────────────────── PT6 ─────────────────────────────
toets = [
    ko(V, "شرط | voorwaarde\nدليل | bewijs\nفرق | verschil\nكلام | woorden\nمطبوع | formulier"),
    ko(V, "حوالة | overschrijving\nخبرة | werkervaring\nعقوبة | straf\nوزن | gewicht\nرويدة | wiel, band"),
    ko(MI, "أكيد | zeker\nواقيلا | waarschijnlijk\nمستحيل | onmogelijk\nباينة | dat is duidelijk\nالله أعلم | geen idee"),
    ko(NW, "خروج | het weggaan\nدخول | het binnengaan\nبيع | verkoop\nشرا | aankoop\nسياقة | het autorijden"),
    # Als en zou
    iv(AL, "إلا ___ الشتا، ما نخرجوش.", "Als het regent, gaan we niet naar buiten.", ["صبات", "تصب", "كاتصب"], "«إلا» + verleden.", x="إلا"),
    iv(AL, "إلا ___ عندك الوقت، عيط ليا.", "Als je tijd hebt, bel me.", ["كان", "كاين", "يكون"], "Geen werkwoord: *kān*.", x="إلا كان"),
    mk(AL, "Wat betekent «سير وإلا غادي تتعطل»?", ["Ga, anders kom je te laat.", "Ga als je te laat bent.", "Ga niet, je bent te laat."], "«وإلا»: anders.", x="وإلا"),
    na(AL, "Als je wilt, kom ik. (tegen een man)", "إلا بغيتي{،/} {/أنا }{نجي/غادي نجي}", "*īla bġīti, nji*.", x="إلا بغيتي"),
    iv(ZO, "كون كنت غني، ___ سافرت.", "Als ik rijk was, zou ik reizen.", ["كون", "إلا", "باش"], "Twee keer «كون».", x="كون"),
    mk(ZO, "Welke zin zegt dat je spijt hebt?", ["كون غير سمعت ليك", "إلا سمعت ليك", "ملي سمعت ليك"], "*Had ik maar…*", x="كون غير"),
    od(ZO, "Als ik jou was, zou ik met hem praten.", "كون كنت ف بلاصتك، كون هضرت معاه.", "Vriendelijk advies.", ["كون هضرت معاه. كون كنت ف بلاصتك،"]),
    # Zeker en mening
    iv(MI, "يمكن ___ غدا.", "Misschien komt ze morgen.", ["تجي", "جات", "كاتجي"], "«يمكن» + kaal.", x="يمكن"),
    mk(MI, "Wanneer zeg je «يحساب ليا»?", ["als je je vergiste", "als je iets zeker weet", "als je iets wilt"], "*Ik dacht (ten onrechte).*", x="يحساب ليا"),
    na(MI, "Hij is waarschijnlijk ziek.", "واقيلا {/هو }مريض", "*wāqīla mrīḍ*.", x="واقيلا"),
    iv(ME, "كانضن ___ عندها الحق.", "Ik denk dat ze gelijk heeft.", ["بلي", "إلا", "باش"], "«بلي»: dat.", x="بلي"),
    na(ME, "Je hebt gelijk. (tegen een man)", "{عندك/معاك} الحق", "*ʿəndək l-ḥəqq*.", x="عندك الحق"),
    mk(ME, "Hoe vraag je naar iemands mening?", ["شنو بان ليك؟", "شنو بغيتي؟", "شنو عندك؟"], "*Hoe kwam het op je over?*", x="شنو بان ليك؟"),
    lu(ME, "بالعكس، كايبان ليا مفيد", "Wat vindt deze persoon ervan?", ["nuttig", "saai", "gevaarlijk"], "*mufīd*."),
    # Doorvertellen
    mk(DV, "Hassan zegt: «أنا غادي نتعطل». Wat vertel jij?", ["حسن قال بلي غادي يتعطل", "حسن قال بلي غادي نتعطل", "حسن قال بلي تعطل"], "Persoon om, tijd blijft.", x="قال بلي"),
    iv(DV, "سولاتني ___ مزوج.", "Ze vroeg me of ik getrouwd was.", ["واش", "بلي", "باش"], "*Of*: «واش».", x="سولني واش"),
    iv(DV, "قال ليا ___ غدا.", "Hij zei dat ik morgen terug moest komen.", ["نرجع", "رجعت", "يرجع"], "Opdracht: kaal, ik.", x="قال ليا باش"),
    na(DV, "Ze zei dat ze moe was.", "{/هي }قالت {بلي/باللي} {/هي }عيانة", "*qālət bəlli ʿəyyāna*.", x="قال بلي"),
    # Loket, geld, werk
    iv(LO, "إلا سمحتي، واش ممكن ___ ليا هادي؟", "Pardon, zou u dit voor me kunnen ondertekenen?", ["توقع", "وقعتي", "كاتوقع"], "«ممكن» + kaal.", x="كانوقع"),
    lu(LO, "الملف ناقص، خاصك شهادة السكنى", "Wat ontbreekt er?", ["een bewijs van woonplaats", "een geboorteakte", "een foto"], "*šahādat s-sukna*."),
    mk(GE, "Hoe zeg je 7.000?", ["سبع آلاف", "سبعة ألف", "سبعين ألف"], "3 tot en met 10: *ālāf*.", x="آلاف"),
    mk(GE, "«بميات ريال». Hoeveel dirham is dat?", ["5", "10", "20"], "100 gedeeld door 20.", x="ريال"),
    lu(GE, "سحبت ألفين وتلاتمية درهم", "Hoeveel nam deze persoon op?", ["2300", "3200", "2030"], "*ʾalfayn u tlātmyya*."),
    lu(SO, "عندي ست سنين د الخبرة ف الطياب", "Waarin heeft deze persoon ervaring?", ["koken", "autorijden", "verkopen"], "*f ṭ-ṭyāb*."),
    na(SO, "Ze hebben me aangenomen.", "قبلوني{/ ف الخدمة}", "*qəbluni*.", x="قبلوني"),
    # Toelaten, advies
    iv(TO, "با ما كايخلينيش ___ بوحدي.", "Ik mag van mijn vader niet alleen reizen.", ["نسافر", "سافرت", "يسافر"], "«خلى» + kaal, ik.", x="ما خلانيش"),
    vt(TO, "Zet «خلى» in de verleden tijd:", "khella", "ana hiya huma", "*xəllīt, xəllāt, xəllāw*."),
    na(TO, "Laat hem slapen. (tegen een man)", "خليه ينعس", "*xəllīh ynʿəs*.", x="خليت"),
    mk(AV, "Wat betekent «من الأحسن ما تمشيش»?", ["Je kunt beter niet gaan.", "Je mag niet gaan.", "Je kunt beter gaan."], "Advies met «ما … ش».", x="من الأحسن"),
    iv(AV, "نعس بلا ما ___ حوايجو.", "Hij viel in slaap zonder zijn kleren uit te doen.", ["يحيد", "حيد", "كايحيد"], "«بلا ما» + kaal. «حيد» (*ḥəyyəd*): uitdoen, weghalen.", x="بلا ما"),
    # Leenwoorden en discussie
    vv(LW, "Vervoeg «سطاسيونا» (parkeren) in het verleden:", [("ik", "سطاسيونيت", "sṭasyunīt"), ("zij (één vrouw)", "سطاسيونات", "sṭasyunāt"), ("wij", "سطاسيونينا", "sṭasyunīna")], "Zoals «خلى»."),
    mk(LW, "Wat betekent «عندي الگانة ف شي حاجة حلوة»?", ["Ik heb trek in iets zoets.", "Ik heb iets zoets gekocht.", "Ik hou niet van zoet."], "«گانة»: zin, trek.", x="گانة"),
    iv(DI, "___ عيان، خليني نرتاح.", "Ik ben echt moe, laat me uitrusten. (een man)", ["راني", "راه", "راك"], "Ik: *rāni*.", x="راني"),
    od(DI, "Ook al is het ver, ik kom.", "حتى إلا كانت بعيدة، غادي نجي.", "«حتى إلا» + verleden.", ["غادي نجي حتى إلا كانت بعيدة،"]),
    an(DI, "خليني نكمل، عافاك.", "xəllīni nkəmməl, ʿāfāk.", ["laat me {uitpraten/uitspreken/afmaken}{,/} {alsjeblieft/alstublieft}", "laat me {alsjeblieft/alstublieft} {uitpraten/uitspreken}"], "«خليني» + kaal.", x="خليني نكمل"),
    lu(DI, "غادي تعاونني، ياك؟", "Wat verwacht deze persoon?", ["dat je ja zegt", "dat je nee zegt", "dat je om geld vraagt"], "*yāk?*: toch?"),
]
assert len(toets) == 40, len(toets)
les(2, 6, "PT6", "Periodetoets 6", "Alle leerdoelen van periode 6 (les 61 tot en met 72)", ["**Getoetst:** voorwaarden, dromen en spijt (L61, L62).", "**Getoetst:** zekerheid en je mening (L63, L64).", "**Getoetst:** doorvertellen, loket, geld en solliciteren (L65–L68).", "**Getoetst:** toelaten, advies, leenwoorden en discussiëren (L69–L72).", "Geslaagd vanaf 70%. Maak eerst de herhalingslessen H16, H17 en H18."], [], [], [], toets, typ="periodetoets")

# ───────────────────────────── NE3 ─────────────────────────────
T1 = "ملي كنت صغيرة، كنا ساكنين ف درب قديم ف سلا. كان واحد الشيباني كايبيع الحلوة قدام المدرسة. كل نهار كان كايعطي حلوة فابور للي جاب نقطة مزيانة. أنا كنت معگازة، وعمرو ما عطاني! واحد النهار قريت بزاف وجبت تسعود. جريت عندو، ولكن ما كانش. قالو ليا بلي مرض. مشيت لدارو ووريتو النقطة. بكا بالفرحة وعطاني الصندوق كامل."
T2 = "برطمة للكرا ف حومة هانية، الطابق التالت، مع الصونصور. جوج بيوت، صالون كبير وكوزينة مجهزة. خمس دقايق من الترام. الكرا ربع آلاف وخمسمية درهم، الما داخل ولكن الضو لا. خاص شهر د الأڤونص. ممنوع الحيوانات. للي بغا يشوفها، يعيط من بعد الستة."
T3 = "أ خويا، راني محتار. قبلوني ف خدمة ف ألمانيا. الصالير مزيان، ولكن خطيبتي ما بغاتش تخلي مها بوحدها. قالت ليا إلا مشيت، غادي تتسناني عام، ومن بعد نرجع. با كايقول بلي هادي فرصة ما كاتعاودش. نتا شنو بان ليك؟ جاوبني قبل الجمعة، حيت خاصني نوقع."
toets = [
    # Lezen
    mk(LE, "Wie kreeg er gratis snoep?", ["wie een goed cijfer haalde", "wie op tijd was", "alle kinderen"], "*lli jāb nuqṭa məzyāna*.", ar=T1),
    mk(LE, "Waarom was de oude man er niet?", ["Hij was ziek.", "Hij was verhuisd.", "Hij had vrij."], "*qālu liya bəlli mrəḍ*.", ar=T1),
    mk(LE, "Hoe reageerde hij op het cijfer?", ["Hij huilde van blijdschap.", "Hij geloofde het niet.", "Hij werd boos."], "*bka b l-fərḥa*.", ar=T1),
    mk(LE, "Wat zit er **niet** bij de huur in?", ["stroom", "water", "de lift"], "*l-ma dāxəl walākin ḍ-ḍu la*.", ar=T2),
    mk(LE, "Hoeveel is de huur?", ["4500 dirham", "5400 dirham", "4000 dirham"], "*rəbʿ ālāf u xəmsmyya*.", ar=T2),
    mk(LE, "Wanneer mag je bellen?", ["na zes uur", "voor zes uur", "na vijf uur"], "*mən bəʿd s-sətta*.", ar=T2),
    mk(LE, "Wat is de twijfel van de schrijver?", ["wel of niet in Duitsland gaan werken", "wel of niet trouwen", "wel of niet zijn baan opzeggen"], "*qəbluni f xədma f ʾalmānya*.", ar=T3),
    mk(LE, "Wat vindt zijn vader?", ["dat het een unieke kans is", "dat hij moet blijven", "dat hij eerst moet trouwen"], "*furṣa ma katʿāwədš*: een kans die niet terugkomt.", ar=T3),
    mk(LE, "Waarom heeft hij haast?", ["Hij moet tekenen.", "Zijn vlucht gaat vrijdag.", "Zijn verloofde vertrekt."], "*xəṣṣni nwəqqəʿ*.", ar=T3),
    # Luisteren
    lu(LU, "كون عرفت بلي الحانوت مسدود، كون ما خرجتش", "Wat is er gebeurd?", ["Deze persoon ging voor niets naar de winkel.", "Deze persoon bleef thuis.", "De winkel was open."], "*kūn ʿrəft*: ik wist het niet."),
    lu(LU, "المديرة قالت ليا باش نجيب الملف غدا قبل العشرة", "Wat moet er gebeuren?", ["het dossier morgen voor tien uur brengen", "het dossier vandaag halen", "de directrice morgen bellen"], "*njīb l-miləff ġədda*."),
    lu(LU, "ملي وصلنا، كانو الضياف كلاو كلشي", "Hoe was de situatie?", ["De gasten hadden alles al opgegeten.", "De gasten waren er nog niet.", "De gasten gingen net eten."], "*kānu klāw*: ze hadden gegeten."),
    lu(LU, "من الأحسن تاخد التران، راه الطريق فيها الزحام", "Welk advies hoor je?", ["de trein nemen", "de auto nemen", "later vertrekken"], "*mən l-ʾaḥsən tāxud t-trān*."),
    lu(LU, "الماكينة تخسرات، والپياس ما كايناش حتى للشهر الجاي", "Wat is het probleem?", ["Het onderdeel is er pas volgende maand.", "De machine is te duur.", "De monteur komt volgende maand."], "*l-pyās ma kāynāš*."),
    lu(LU, "كانو كايتخاصمو كل نهار، ودابا ما كايتفارقوش", "Hoe is het nu tussen hen?", ["Ze zijn onafscheidelijk.", "Ze maken elke dag ruzie.", "Ze praten niet meer."], "*ma kaytfārqūš*."),
    lu(LU, "ما خلاونيش ندخل حيت نسيت لاكارط", "Waarom kwam deze persoon niet binnen?", ["identiteitskaart vergeten", "te laat gekomen", "geen kaartje gekocht"], "*nsīt la-kāṛṭ*."),
    lu(LU, "عمرني ما كليت كسكسو بنين بحال هادا", "Wat vindt deze persoon?", ["de lekkerste couscous ooit", "de couscous is niet lekker", "nooit eerder couscous gegeten"], "*ʿəmmərni ma klīt … bḥāl hāda*."),
    # Grammatica
    iv(BI, "هادي هي المرا اللي ___ معاها ف التران.", "Dit is de vrouw met wie ik in de trein sprak.", ["هضرت", "هضرها", "كانهضرو"], "«اللي … معاها».", x="اللي"),
    iv(VR, "شحال هادي كنا ___ الما من البير.", "Vroeger haalden we water uit de put.", ["كانجيبو", "جبنا", "نجيبو"], "Gewoonte: *kunna kan-*.", x="كنا"),
    iv(VO, "بقا كايهضر حتى ___.", "Hij bleef praten tot we in slaap vielen.", ["نعسنا", "ننعسو", "كانعسو"], "Al gebeurd: verleden.", x="حتى"),
    mk(VD, "Wat betekent «فرحاتني»?", ["Zij maakte me blij.", "Zij was blij.", "Ik was blij."], "Dubbele letter: laten.", x="فرحني"),
    mk(LY, "Welke zin noemt geen dader?", ["الرسالة تكتبات البارح", "كتبت الرسالة البارح", "ختي كتبات الرسالة"], "*T-*: het werd geschreven.", x="تكتب"),
    vt(DB, "Zet «حط» (neerleggen) in de verleden tijd:", "hett", "ana hiya hna", "*ḥəṭṭīt, ḥəṭṭat, ḥəṭṭīna*."),
    iv(EL, "واش باقي كاتعيطو ل___؟", "Bellen jullie elkaar nog?", ["بعضياتكم", "بعضياتنا", "راسكم"], "Jullie: *-kum*.", x="بعضياتكم"),
    iv(AL, "إلا ___ شي مشكل، عيطو ليا.", "Als er een probleem is, bel me.", ["كان", "كاين", "غادي يكون"], "«إلا» + *kān*.", x="إلا كان"),
    iv(ZO, "كون ما ___ الضباب، كون شفنا الجبل.", "Als het niet mistig was, hadden we de berg gezien.", ["كانش", "كاينش", "يكونش"], "«كون» + verleden.", x="كون"),
    vh(TO, "Vervoeg in het heden: «خلى» (laten)", "khella", "ana hiya huma", "*kanxəlli, katxəlli, kayxəlliw*."),
    iv(DV, "الطبيب سولني فوقاش ___ عندي السخانة.", "De dokter vroeg me wanneer ik koorts kreeg.", ["بدات", "تبدا", "كاتبدا"], "Het vraagwoord en de tijd blijven.", x="سولني واش"),
    # Woordenschat
    ko(V, "عمارة | flatgebouw\nدقيق | meel\nمتحف | museum\nجزيرة | eiland\nإعلان | advertentie"),
    ko(KR, "بخيل | gierig\nصبور | geduldig\nحشومي | verlegen\nعنيد | koppig\nمتفائل | optimistisch"),
    ko(V, "كانوفر | ik spaar\nندمت | ik kreeg spijt\nتخلعت | ik schrok\nكانوقع | ik onderteken\nنقيت | ik maakte schoon"),
    mk(V, "Je kraan lekt. Wie bel je?", ["الپلومبي", "السمسار", "العساس"], "De loodgieter.", x="پلومبي"),
    # Vertalen
    an(VTT, "كنت غادي نعيط ليك، ولكن طفا ليا التيليفون.", "kunt ġādi nʿəyyəṭ līk, walākin ṭfa liya t-tilifūn.", ["ik {wilde/zou/ging} je {bellen/gaan bellen}{,/} maar mijn telefoon {viel uit/ging uit/was leeg/is uitgevallen}", "ik stond op het punt je te bellen{,/} maar mijn telefoon {viel uit/ging uit}"], "*Kunt ġādi*: ik zou.", x="طافي"),
    an(DI, "حتى إلا كان عندك الحق، خاصك تسمع.", "ḥtta īla kān ʿəndək l-ḥəqq, xəṣṣək tsməʿ.", ["ook al heb je gelijk{,/} je moet luisteren", "ook al heb je gelijk{,/} moet je luisteren", "zelfs als je gelijk hebt{,/} moet je luisteren"], "«حتى إلا»: ook al.", x="حتى إلا"),
    od(NO, "Ik heb de foto's die je stuurde nog niet gezien.", "مازال ما شفت التصاور اللي صيفطتي.", "*Nog niet* en een bijzin."),
    na(BI, "de man die ik gisteren zag", "الراجل اللي {شفتو/شفت} البارح", "*r-rājəl lli šəftu l-bārəḥ*.", x="شفتو"),
    na(NO, "Ik ben nog nooit in Fes geweest.", "{عمرني/عمري} ما {مشيت ل/كنت ف}{ فاس/فاس}", "*ʿəmmərni ma mšīt l-Fās*.", x="عمرني ما"),
    na(ME, "Ik denk dat het te duur is.", "{/أنا }{كانضن/كانظن} {بلي/باللي} {/هو }{غالي/غالية}{/ بزاف}", "*kanḍənn bəlli ġāli bəzzāf*.", x="كانضن بلي"),
    na(LO, "Welke papieren heb ik nodig?", "{شنو/شمن} {هما /هوما /}{الوراق/وراق} {اللي /}خاصني", "*šnu l-wrāq lli xəṣṣni?*", x="وراقك"),
    na(ZO, "Als ik tijd had, zou ik komen.", "كون كان عندي الوقت{،/} كون جيت", "*kūn kān ʿəndi l-wəqt, kūn jīt*.", x="كون"),
]
assert len(toets) == 40, len(toets)
les(2, 6, "NE3", "Niveau-evaluatie A2+", "Halverwege jaar 2: lezen, luisteren, grammatica en woordenschat", ["**Lezen:** een jeugdherinnering, een woningadvertentie en een bericht met een dilemma.", "**Luisteren:** langere zinnen met voorwaarden, adviezen en doorvertelde woorden.", "**Grammatica:** bijzinnen, verteltijden, afgeleide werkwoorden, *īla* en *kūn*.", "**Woordenschat en vertalen:** de thema's van periode 5 en 6.", "Geslaagd vanaf 70%. Haal je dat, dan zit je op A2+ en ben je klaar voor de weg naar B1."], [], [], [], toets, typ="evaluatie")
