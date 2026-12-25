"""Darija, jaar 2 periode 6 blok 17: L65 t/m L68 en H17.  Gebruik: py tools/darija/p6_blok17.py (na werkwoorden_p6.py)"""
from dlib import *
tags(da_doorvertellen="Doorvertellen wat iemand zei", da_loket="Aan het loket: beleefd vragen", da_geld="Bank, post en grote bedragen", da_naamwoord="Naamwoorden van werkwoorden", da_solliciteren="Solliciteren")
V, D, LE, VE, KA, GB, WK = "da-woorden", "da-gesprek", "da-lezen", "da-vertellen", "da-kaal", "da-gebiedend", "da-werk"
DV, LO, GE, NW, SO, AL, ME = "da-doorvertellen", "da-loket", "da-geld", "da-naamwoord", "da-solliciteren", "da-als", "da-mening"

# ───────────────────────────── L65 ─────────────────────────────
wd = woorden(2, 6, "L65", """
قال بلي | qāl bəlli | hij zei dat | uitdrukking
قال ليا باش | qāl liya bāš | hij zei me dat ik moest | uitdrukking
سولني واش | səwwəlni wāš | hij vroeg me of | uitdrukking
خبرني | xəbbərni | hij liet me weten | werkwoord | | علمني
عاود ليا | ʿāwəd liya | hij vertelde me;vertel me | werkwoord
نكر | nkər | hij ontkende | werkwoord
عتارف | ʿtārəf | hij bekende | werkwoord | | اعترف
حلف | ḥləf | hij zwoer | werkwoord
شكا | ška | hij klaagde | werkwoord | Met «من»: klagen over. | شكى
طلب | ṭləb | hij vroeg om, hij verzocht | werkwoord
نصحني | nṣəḥni | hij raadde me aan | werkwoord
وصى | wəṣṣa | hij drukte op het hart, hij gaf opdracht | werkwoord
هدد | həddəd | hij dreigde | werkwoord
كذبة | kədba | leugen | zelfstandig naamwoord | | كدبة
سوء تفاهم | sūʾ tafāhum | misverstand | uitdrukking
على حساب ما قال | ʿla ḥsāb ma qāl | volgens wat hij zei | uitdrukking
كلام | klām | woorden, wat iemand zegt | zelfstandig naamwoord
سمعت بلي | sməʿt bəlli | ik hoorde dat | uitdrukking
بصراحة | b-ṣaraḥa | eerlijk gezegd | bijwoord
نميمة | nmīma | geroddel | zelfstandig naamwoord
""")
gr = [
    gram("Hij zei dat: qāl bəlli",
        vb("""قال بلي عيان. | qāl bəlli ʿəyyān. | Hij zei dat hij moe was.
مي قالت بلي العشا واجد. | mmi qālət bəlli l-ʿša wājəd. | Mijn moeder zei dat het avondeten klaar was."""),
        tekst("Achter «بلي» komt precies wat er gezegd werd, **in de tijd waarin het gezegd werd**. Alleen de persoon past zich aan."),
        tabel(["Wat hij zei", "Wat jij doorvertelt"], [
            ["أنا عيان|āna ʿəyyān", "قال بلي هو عيان|qāl bəlli huwa ʿəyyān"], ["كانخدم بزاف|kanxdəm bəzzāf", "قال بلي كايخدم بزاف|qāl bəlli kayxdəm bəzzāf"], ["غادي نجي|ġādi nji", "قال بلي غادي يجي|qāl bəlli ġādi yji"], ["نسيت|nsīt", "قال بلي نسا|qāl bəlli nsa"]], [0, 1]),
        waarom("Het Nederlands schuift de tijd mee naar achteren: *ik ben moe* wordt *hij zei dat hij moe was*. Het Darija doet dat niet. Je speelt zijn woorden als het ware af, met alleen een andere *ik*.")),
    gram("Hij zei dat ik moest: qāl liya bāš",
        vb("""قال ليا باش نتسناه. | qāl liya bāš ntsənnāh. | Hij zei dat ik op hem moest wachten.
الطبيب نصحني نرتاح. | ṭ-ṭbīb nṣəḥni nərtāḥ. | De dokter raadde me aan om rust te nemen.
قالت ليهم ما يخرجوش. | qālət līhum ma yxərjūš. | Ze zei dat ze niet naar buiten mochten."""),
        tekst("Was het een **opdracht**, dan komt «باش» of niets, en daarna de **kale vorm**."),
        waarom("Een opdracht is nog niet uitgevoerd, dus een kaal werkwoord. En *jij* wordt *ik*: hij zei «تسناني!» (*wacht op mij*), jij vertelt «قال ليا نتسناه» (*dat ik op hem wacht*). Twee personen draaien tegelijk om.")),
    gram("Hij vroeg of, hij vroeg waar",
        vb("""سولني واش عندي الوقت. | səwwəlni wāš ʿəndi l-wəqt. | Hij vroeg me of ik tijd had.
سولاتني فين ساكن. | səwwlātni fīn sākən. | Ze vroeg me waar ik woonde."""),
        waarom("Een vraag met een vraagwoord houdt zijn vraagwoord. Een ja-neevraag begint al met «واش», en datzelfde «واش» wordt nu *of*. Je hoeft dus niets nieuws te leren, alleen de persoon aan te passen."),
        letop("Let op het verschil: «سولني» is *hij vroeg me iets*, «طلب مني» is *hij vroeg mij om iets*: «طلب مني الفلوس».")),
    gram("Gesprek: een misverstand",
        vb("""خوك قال ليا بلي ما بغيتيش تجي للعرس! | xūk qāl liya bəlli ma bġītīš tji l-l-ʿərs! | Je broer zei me dat je niet naar de bruiloft wilde komen!
أنا؟ ما قلتش هاكدا! | āna? ma qəltš hākda! | Ik? Dat heb ik niet gezegd!
وشنو قلتي ليه؟ | u šnu qəlti līh? | Wat heb je dan tegen hem gezegd?
سولني واش مسالي السبت، وقلت ليه بلي عندي الخدمة. | səwwəlni wāš msāli s-səbt, u qəlt līh bəlli ʿəndi l-xədma. | Hij vroeg me of ik zaterdag vrij was, en ik zei dat ik moest werken.
ولكن العرس نهار الحد! | walākin l-ʿərs nhār l-ḥədd! | Maar de bruiloft is op zondag!
إوا هادا غير سوء تفاهم. قول ليها غادي نجي! | īwa hāda ġīr sūʾ tafāhum. qūl līha ġādi nji! | Dan is het maar een misverstand. Zeg haar dat ik kom!"""),
        letop("Let op hoe elke keer de persoon verspringt: «مسالي» vroeg de broer aan *jou*, nu vertel je het over *jezelf*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(DV, "نكر | hij ontkende\nعتارف | hij bekende\nحلف | hij zwoer\nشكا | hij klaagde\nهدد | hij dreigde"),
        ko(V, "كذبة | leugen\nنميمة | geroddel\nكلام | woorden\nسوء تفاهم | misverstand\nبصراحة | eerlijk gezegd"),
        lu(DV, "قالت ليا نتسناها", "Wat zei ze?", ["dat ik op haar moest wachten", "dat ze op mij wachtte", "dat ik niet moest wachten"], "*qālət liya ntsənnāha*."),
        mk(DV, "Iemand geeft toe dat hij het deed. Wat deed hij?", ["عتارف", "نكر", "شكا"], "Bekennen.", x="عتارف"),
    ]),
    ("Doorvertellen", [
        mk(DV, "Karim zegt: «أنا مريض». Wat vertel jij?", ["كريم قال بلي هو مريض", "كريم قال بلي أنا مريض", "كريم قال بلي كنت مريض"], "*Ik* wordt *hij*, de tijd blijft.", x="قال بلي"),
        mk(DV, "Je moeder zegt: «شري الخبز!». Wat vertel jij?", ["قالت ليا نشري الخبز", "قالت ليا شري الخبز ليها", "قالت بلي شريت الخبز"], "Opdracht: kale vorm.", x="قال ليا باش"),
        iv(DV, "سولني ___ عندي الطوموبيل.", "Hij vroeg me of ik een auto had.", ["واش", "بلي", "إلا"], "*Of*: «واش».", x="سولني واش"),
        iv(DV, "سارة قالت بلي غادي ___ غدا.", "Sara zei dat ze morgen zou komen.", ["تجي", "نجي", "جات"], "Zij zei «غادي نجي»; *ik* wordt *zij*.", x="قال بلي"),
        iv(DV, "قال ليا باش ___ الباب.", "Hij zei dat ik de deur dicht moest doen.", ["نسد", "سديت", "كانسد"], "«باش» + kaal, ik.", x="قال ليا باش"),
        vv(DV, "Vertel door wat hij zei: \"hij zei dat hij …\"", [("كانعرف", "كايعرف", "kayʿrəf"), ("ما شفتش", "ما شافش", "ma šāfš"), ("غادي نمشي", "غادي يمشي", "ġādi yəmši")], "Alleen de persoon verandert."),
    ]),
    ("Zinnen bouwen", [
        od(DV, "Ze vroegen me waarom ik Darija leer.", "سولوني علاش كانتعلم الدارجة.", "Het vraagwoord blijft."),
        od(DV, "De chauffeur zwoer dat hij niets had gezien.", "الشيفور حلف بلي ما شاف والو.", "«حلف بلي»."),
        lu(DV, "سمعت بلي الجيران غادي يرحلو", "Wat heeft deze persoon gehoord?", ["dat de buren gaan verhuizen", "dat er nieuwe buren komen", "dat de buren ruzie hebben"], "*ġādi yrəḥlu*."),
    ]),
    ("Vertalen", [
        an(DV, "نصحني باش ما نوقعش الكونطرا.", "nṣəḥni bāš ma nwəqqəʿš l-kunṭra.", ["hij {raadde me aan/adviseerde me} het contract niet te {tekenen/ondertekenen}", "hij {raadde me aan/adviseerde me} om het contract niet te {tekenen/ondertekenen}", "hij raadde me af {om /}het contract te {tekenen/ondertekenen}"], "«نوقع»: ik teken.", x="نصحني"),
        an(DV, "ديما كاتشكي من الجو.", "dīma katški mən j-jəww.", ["{ze/zij} klaagt altijd over het weer"], "«شكا من»: klagen over.", x="شكا"),
        na(DV, "Hij zei dat hij ziek was.", "{/هو }قال {بلي/باللي} {/هو }مريض", "*qāl bəlli mrīḍ*.", x="قال بلي"),
        na(DV, "Ze vroeg me waar ik woonde. (een man)", "سولاتني فين {/أنا }{ساكن/كانسكن}", "*səwwlātni fīn sākən*.", x="سولني واش"),
        na(DV, "Hij zei dat ik moest wachten.", "{/هو }قال ليا {/باش }نتسنى", "*qāl liya ntsənna*.", x="قال ليا باش"),
    ]),
    ("Zelf spreken", [spreek(DV, "Vertel hardop een gesprek van gisteren door: wie zei wat, wie vroeg wat en welke opdrachten werden er gegeven. Minstens tien zinnen, zonder iemand letterlijk na te doen.",
        """المديرة قالت ليا باش نكمل الخدمة قبل الجمعة. | l-mudīra qālət liya bāš nkəmməl l-xədma qbəl j-jəmʿa. | De directrice zei dat ik het werk voor vrijdag af moest maken.
سولتها واش نقدر نخدم من الدار، وقالت بلي ما كاين مشكل. | səwwəltha wāš nəqdər nəxdəm mən d-dār, u qālət bəlli ma kāyn muškil. | Ik vroeg haar of ik thuis kon werken, en ze zei dat dat geen probleem was.""",
        ["Ik gebruikte *qāl bəlli* minstens vier keer.", "Ik gebruikte *qāl liya* + kale vorm voor opdrachten.", "Ik gebruikte *səwwəlni wāš* en een ander vraagwoord.", "De personen klopten steeds."],
        "Luister een spraakbericht af en vertel meteen aan iemand anders wat erin stond. Dat is precies deze les.")]),
]
toets = [
    ko(DV, "خبرني | hij liet me weten\nوصى | hij drukte op het hart\nطلب | hij vroeg om\nنصحني | hij raadde me aan\nسمعت بلي | ik hoorde dat"),
    mk(DV, "Wat verandert er als je iemands woorden doorvertelt?", ["de persoon", "de tijd", "allebei"], "De tijd blijft staan.", x="قال بلي"),
    mk(DV, "Fatima zegt: «غادي نسافر». Wat vertel jij?", ["فاطمة قالت بلي غادي تسافر", "فاطمة قالت بلي غادي نسافر", "فاطمة قالت بلي سافرات"], "*Ik* wordt *zij*.", x="قال بلي"),
    mk(DV, "Hij zegt: «عاونّي!». Wat vertel jij?", ["قال ليا نعاونو", "قال ليا نعاوني", "قال ليا يعاونو"], "*Help mij* wordt *dat ik hem help*.", x="قال ليا باش"),
    mk(DV, "Wat betekent «نكر بلي خدا الفلوس»?", ["Hij ontkende dat hij het geld had gepakt.", "Hij bekende dat hij het geld had gepakt.", "Hij vroeg wie het geld had gepakt."], "«نكر»: ontkennen.", x="نكر"),
    lu(DV, "سولتو فوقاش كايسالي", "Wat vroeg ik hem?", ["wanneer hij klaar is", "waar hij werkt", "of hij klaar is"], "*fuqāš kaysāli*."),
    lu(DV, "بصراحة، قالت ليا بلي ما عجبهاش الفيلم", "Wat vond ze van de film?", ["niet leuk", "leuk", "te lang"], "*ma ʿjəbhāš*."),
    iv(DV, "خويا قال ليا ___ الطوموبيل خاسرة.", "Mijn broer zei me dat de auto kapot was.", ["بلي", "واش", "باش"], "Een mededeling: «بلي».", x="قال بلي"),
    iv(DV, "المعلمة قالت ليهم ___ الكتاب.", "De juf zei dat ze het boek open moesten doen.", ["يحلو", "حلو", "كايحلو"], "Opdracht: kaal, zij (groep).", x="قال ليا باش"),
    od(DV, "Hij vroeg me of ik zijn moeder kende.", "سولني واش كانعرف ماماه.", "«واش»: of."),
    an(DV, "ما تيقيش، هادشي غير نميمة.", "ma tīqīš, hādši ġīr nmīma.", ["{geloof het niet/geloof dat niet/niet geloven}{,/} {dat/het} is {maar/gewoon/alleen maar/slechts} {geroddel/roddel}"], "Tegen een vrouw.", x="نميمة"),
    na(DV, "Ze zei dat het duur was.", "{/هي }قالت {بلي/باللي} {/هو /هي /هادشي }{غالي/غالية}", "*qālət bəlli ġāli*.", x="قال بلي"),
    na(DV, "Hij vroeg me of ik tijd had.", "{/هو }سولني واش عندي الوقت", "*səwwəlni wāš ʿəndi l-wəqt*.", x="سولني واش"),
]
les(2, 6, "L65", "Hij zei dat…", "Doorvertellen wat iemand zei", ["doorvertellen wat iemand zei, vroeg of opdroeg.", "de personen goed laten verspringen.", "een misverstand ophelderen."], wd, gr, oef, toets)

# ───────────────────────────── L66 ─────────────────────────────
wd = woorden(2, 6, "L66", """
بغيت نسولك | bġīt nsəwwlək | ik wilde u iets vragen | uitdrukking
واش ممكن…؟ | wāš mumkin…? | zou het kunnen…? | uitdrukking
إلا سمحتي | īla sməḥti | pardon, als u me toestaat | uitdrukking
مقاطعة | muqāṭaʿa | gemeentekantoor, wijkkantoor | zelfstandig naamwoord
قنصلية | qunṣuliyya | consulaat | zelfstandig naamwoord
موظف | muwəḍḍəf | ambtenaar, medewerker | zelfstandig naamwoord
شباك | šəbbāk | loket | zelfstandig naamwoord | | گيشي
صف | ṣəff | rij | zelfstandig naamwoord | | لاشين
نوبة | nūba | beurt | zelfstandig naamwoord
لاكارط | la-kāṛṭ | identiteitskaart | zelfstandig naamwoord | Uit het Frans: *carte nationale*. | لاكارت;البطاقة الوطنية
عقد الازدياد | ʿəqd l-izdiyād | geboorteakte | uitdrukking
شهادة السكنى | šahādat s-sukna | bewijs van woonplaats | uitdrukking
نسخة | nusxa | kopie | zelfstandig naamwoord | | فوطوكوپي
كاشي | kāši | stempel | zelfstandig naamwoord | Uit het Frans (*cachet*). | طابع
سينياتير | sinyatīr | handtekening | zelfstandig naamwoord | Uit het Frans (*signature*). | توقيع
كانوقع | kanwəqqəʿ | ik onderteken | werkwoord
عمرت | ʿəmmərt | ik vulde in | werkwoord
مطبوع | məṭbūʿ | formulier | zelfstandig naamwoord | | فورميلير
ملف | miləff | dossier | zelfstandig naamwoord | | دوسي
ناقص | nāqəṣ | ontbrekend, onvolledig | bijvoeglijk naamwoord
طلب خطي | ṭalab xəṭṭi | schriftelijke aanvraag | uitdrukking
تجديد | təjdīd | verlenging, vernieuwing | zelfstandig naamwoord
رجع غدا | rjəʿ ġədda | kom morgen terug | uitdrukking
وراقك | wrāqək | uw papieren | zelfstandig naamwoord (meervoud)
تنبر | tənbər | zegel, postzegel | zelfstandig naamwoord | Uit het Frans (*timbre*).
""")
gr = [
    gram("Beleefd binnenkomen",
        tabel(["Hoe direct?", "Darija", "Nederlands"], [
            ["direct", "بغيت لاكارط|bġīt la-kāṛṭ", "ik wil een identiteitskaart"], ["beleefd", "عافاك، بغيت نسولك|ʿāfāk, bġīt nsəwwlək", "ik wilde u iets vragen"], ["heel beleefd", "إلا سمحتي، واش ممكن…|īla sməḥti, wāš mumkin…", "pardon, zou het kunnen…"]], [1]),
        tekst("Na «واش ممكن» komt de **kale vorm**: «واش ممكن توقع ليا هادي؟» (*zou u dit voor me kunnen tekenen?*)."),
        waarom("«بغيت» is eigenlijk verleden tijd: *ik wilde*. Net als in het Nederlands klinkt *ik wilde iets vragen* zachter dan *ik wil iets vragen*. Je doet alsof de wens al bijna voorbij is, dan mag de ander makkelijker nee zeggen."),
        letop("Begin **altijd** met «السلام عليكم». Zonder groet is elke vraag, hoe beleefd ook, onbeleefd.")),
    gram("Wat heb ik nodig?",
        vb("""شنو الوراق اللي خاصني باش نجدد الپاسپور؟ | šnu l-wrāq lli xəṣṣni bāš njəddəd l-paspūr? | Welke papieren heb ik nodig om mijn paspoort te verlengen?
خاصك تعمر هاد المطبوع وتجيب جوج تصاور. | xəṣṣək tʿəmmər had l-məṭbūʿ u tjīb jūj tṣāwər. | U moet dit formulier invullen en twee foto's meebrengen.
ناقصاك نسخة من لاكارط. | nāqṣāk nusxa mən la-kāṛṭ. | U mist nog een kopie van uw identiteitskaart."""),
        waarom("In «شنو الوراق اللي خاصني باش…» zitten drie dingen die je al kent: een vraagwoord, een bijzin en een doel. Leer hem als één brok; hij werkt bij elk loket."),
        letop("«خاصك تعمر وتجيب»: na «خاصك» blijven alle werkwoorden kaal, hoeveel het er ook zijn.")),
    gram("Als het niet lukt",
        vb("""واش ما كاين شي حل؟ | wāš ma kāyn ši ḥəll? | Is er echt geen oplossing?
شكون نقدر نهضر معاه؟ | škun nəqdər nəhḍər mʿāh? | Met wie kan ik spreken?
عافاك كتب ليا شنو ناقص. | ʿāfāk ktəb liya šnu nāqəṣ. | Schrijf alstublieft op wat er ontbreekt."""),
        waarom("Een vraag met «ما كاين شي» geeft de ander de kans om je te redden. Je zegt niet *u moet dit oplossen*, maar *is er misschien iets?* Een ambtenaar die helpt, voelt zich groot in plaats van gedwongen.")),
    gram("Gesprek: een geboorteakte aanvragen",
        vb("""السلام عليكم. إلا سمحتي، فين نقدر ناخد عقد الازدياد؟ | s-salāmu ʿlīkum. īla sməḥti, fīn nəqdər nāxud ʿəqd l-izdiyād? | Goedendag. Pardon, waar kan ik een geboorteakte krijgen?
الشباك رقم تلاتة. شد الصف، عافاك. | š-šəbbāk rəqm tlāta. šədd ṣ-ṣəff, ʿāfāk. | Loket nummer drie. Sluit aan in de rij, alstublieft.
بغيت عقد الازدياد ديال ولدي. | bġīt ʿəqd l-izdiyād dyāl wəldi. | Ik wil graag de geboorteakte van mijn zoon.
عمرتي المطبوع؟ وعندك لاكارط؟ | ʿəmmərti l-məṭbūʿ? u ʿəndək la-kāṛṭ? | Hebt u het formulier ingevuld? En hebt u uw identiteitskaart?
هاهو المطبوع. واش ممكن ناخدو اليوم؟ حيت غادي نسافر غدا. | hāhuwa l-məṭbūʿ. wāš mumkin nāxdu l-yūm? ḥīt ġādi nsāfər ġədda. | Hier is het formulier. Zou ik hem vandaag kunnen krijgen? Want ik vertrek morgen.
تسنى نشوف… واخا، رجع مع التلاتة. غير خاصك تنبر. | tsənna nšūf… wāxxa, rjəʿ mʿa t-tlāta. ġīr xəṣṣək tənbər. | Wacht, ik kijk even… Goed, kom om drie uur terug. U hebt alleen nog een zegel nodig.
الله يجازيك بخير. | ḷḷāh yjāzīk bi-xīr. | Moge God u belonen."""),
        letop("«الله يجازيك بخير» is een warm *dank u wel* voor iemand die moeite voor je doet. Aan het loket opent het de volgende keer deuren.")),
]
oef = [
    ("Woorden herkennen", [
        ko(LO, "مطبوع | formulier\nنسخة | kopie\nكاشي | stempel\nملف | dossier\nشباك | loket"),
        ko(LO, "مقاطعة | gemeentekantoor\nقنصلية | consulaat\nموظف | ambtenaar\nصف | rij\nنوبة | beurt"),
        lu(LO, "رجع غدا", "Wat zegt de ambtenaar?", ["Kom morgen terug.", "Kom binnen.", "Wacht hier."], "Je hoort het vaker dan je lief is."),
        mk(LO, "Je wilt weten of jij aan de beurt bent. Wat zeg je?", ["واش هادي نوبتي؟", "واش هادا ملفي؟", "واش هادي نسخة؟"], "«نوبة»: beurt.", x="نوبة"),
    ]),
    ("Beleefd vragen", [
        mk(LO, "Wat klinkt het **beleefdst**?", ["إلا سمحتي، واش ممكن تعاوني؟", "عاوني!", "بغيتك تعاوني"], "Pardon + zou het kunnen.", x="إلا سمحتي"),
        iv(LO, "واش ممكن ___ ليا هاد الورقة؟", "Zou u dit papier voor me kunnen ondertekenen?", ["توقع", "وقعتي", "كاتوقع"], "Na «ممكن»: kale vorm.", x="كانوقع"),
        iv(LO, "بغيت ___ على تجديد الپاسپور.", "Ik wilde u iets vragen over het verlengen van mijn paspoort.", ["نسولك", "سولتك", "كانسولك"], "Na «بغيت»: kale vorm.", x="بغيت نسولك"),
        iv(LO, "خاصني ___ هاد المطبوع وناخد التصاور.", "Ik moet dit formulier invullen en foto's laten maken.", ["نعمر", "عمرت", "كانعمر"], "Na «خاصني»: kaal.", x="عمرت"),
        mk(LO, "De ambtenaar zegt «الملف ناقص». Wat bedoelt hij?", ["Er ontbreken papieren.", "Het dossier is klaar.", "Het dossier is kwijt."], "«ناقص»: onvolledig.", x="ناقص"),
        lu(LO, "خاصك نسخة من لاكارط وجوج تصاور", "Wat is er nodig?", ["een kopie van de identiteitskaart en twee foto's", "twee kopieën van de identiteitskaart en een foto", "een geboorteakte en twee foto's"], "*nusxa mən la-kāṛṭ u jūj tṣāwər*."),
    ]),
    ("Aan het loket", [
        od(LO, "Welke papieren heb ik nodig om te trouwen?", "شنو الوراق اللي خاصني باش نتزوج؟", "De brok uit de les."),
        od(LO, "Pardon, waar is het loket voor de handtekening?", "إلا سمحتي، فين الشباك ديال السينياتير؟", "Beleefd openen.", ["فين الشباك ديال السينياتير؟ إلا سمحتي،"]),
        lu(LO, "الموظف قال ليا باش نرجع نهار الاتنين", "Wanneer moet deze persoon terugkomen?", ["maandag", "dinsdag", "morgen"], "*nhār l-tnīn*."),
    ]),
    ("Vertalen", [
        an(LO, "شديت الصف ساعتين وف اللخر سدو الشباك.", "šəddīt ṣ-ṣəff sāʿtayn u f l-ləxxər səddu š-šəbbāk.", ["ik stond twee uur in de rij en {uiteindelijk/op het eind/aan het eind} {sloten ze het loket/deden ze het loket dicht/sloot het loket/ging het loket dicht}", "ik heb twee uur in de rij gestaan en {uiteindelijk/op het eind/aan het eind} {sloten ze het loket/deden ze het loket dicht/sloot het loket/ging het loket dicht}"], "«شد الصف»: in de rij staan.", x="صف"),
        an(LO, "عافاك كتب ليا شنو خاصني نجيب.", "ʿāfāk ktəb liya šnu xəṣṣni njīb.", ["{schrijf alstublieft/schrijf alsjeblieft/alstublieft schrijf/alsjeblieft schrijf} {voor me /}op wat ik {moet meebrengen/mee moet brengen/moet meenemen/mee moet nemen}"], "Slim: vraag het op papier.", x="ناقص"),
        na(LO, "Ik wilde u iets vragen.", "بغيت نسولك{/ على شي حاجة/ شي سؤال/ واحد السؤال}", "*bġīt nsəwwlək*.", x="بغيت نسولك"),
        na(LO, "Waar moet ik tekenen?", "فين {خاصني /}نوقع", "*fīn xəṣṣni nwəqqəʿ?*", x="كانوقع"),
        na(LO, "Ik heb het formulier ingevuld.", "{/أنا }عمرت {المطبوع/الفورميلير}", "*ʿəmmərt l-məṭbūʿ*.", x="عمرت"),
    ]),
    ("Zelf spreken", [spreek(LO, "Speel hardop een bezoek aan het consulaat: groet, leg uit wat je komt doen, vraag welke papieren je nodig hebt, hoor dat er iets ontbreekt en zoek beleefd een oplossing.",
        """السلام عليكم. بغيت نجدد الپاسپور ديالي. شنو الوراق اللي خاصني؟ | s-salāmu ʿlīkum. bġīt njəddəd l-paspūr dyāli. šnu l-wrāq lli xəṣṣni? | Goedendag. Ik wil mijn paspoort verlengen. Welke papieren heb ik nodig?
واش ممكن نصيفط النسخة ف الإيميل؟ حيت ساكن بعيد. | wāš mumkin nṣīfəṭ n-nusxa f l-imayl? ḥīt sākən bʿīd. | Zou ik de kopie per e-mail kunnen sturen? Want ik woon ver weg.""",
        ["Ik begon met een groet.", "Ik gebruikte *bġīt nsəwwlək* en *wāš mumkin*.", "Ik vroeg welke papieren ik nodig had.", "Ik zocht beleefd een oplossing en bedankte."],
        "Bel een keer echt een instantie in Marokko, al is het maar om de openingstijden te vragen. Schrijf je eerste twee zinnen op.")]),
]
toets = [
    ko(LO, "عقد الازدياد | geboorteakte\nشهادة السكنى | bewijs van woonplaats\nسينياتير | handtekening\nتجديد | verlenging\nتنبر | zegel"),
    mk(LO, "Hoe begin je altijd aan een loket?", ["met «السلام عليكم»", "met «بغيت»", "met «شحال»"], "Eerst groeten."),
    mk(LO, "Waarom klinkt «بغيت نسولك» beleefd?", ["het is letterlijk *ik wilde*", "het is een opdracht", "het is een vraag"], "De verleden tijd verzacht.", x="بغيت نسولك"),
    mk(LO, "Welke zin is goed?", ["واش ممكن نهضر مع المدير؟", "واش ممكن هضرت مع المدير؟", "واش ممكن كانهضر مع المدير؟"], "«ممكن» + kale vorm.", x="واش ممكن…؟"),
    mk(LO, "Wat zegt «ناقصاك ورقة»?", ["U mist nog een papier.", "U hebt een papier te veel.", "Dit papier is verlopen."], "«ناقص»: ontbrekend.", x="ناقص"),
    lu(LO, "عطيني وراقك، عافاك", "Wat vraagt de ambtenaar?", ["uw papieren", "uw naam", "uw adres"], "*wrāqək*."),
    lu(LO, "ما فيهش الكاشي، ما يمكنش نقبلو", "Waarom wordt het papier geweigerd?", ["Er staat geen stempel op.", "Er staat geen handtekening op.", "Het is een kopie."], "*l-kāši*: de stempel."),
    iv(LO, "عافاك، ___ هاد المطبوع وجيبو ليا.", "Vul dit formulier in en breng het me, alstublieft. (tegen een man)", ["عمر", "عمرت", "تعمر"], "Opdracht.", x="عمرت"),
    vh(LO, "Geef de kale vorm na «خاص…» van «عمر» (invullen):", "eemmer", "ana nti hna", "*nʿəmmər, tʿəmmri, nʿəmmru*.", tijd="kaal"),
    od(LO, "Ik wilde u vragen of het dossier klaar is.", "بغيت نسولك واش الملف واجد.", "*Of*: «واش»."),
    an(LO, "الشباك كايحل مع التسعود وكايسد مع التلاتة.", "š-šəbbāk kayḥəll mʿa t-tsʿūd u kaysədd mʿa t-tlāta.", ["het loket {gaat om negen uur open/opent om negen uur/is om negen uur open} en {sluit om drie uur/gaat om drie uur dicht}"], "«كايحل, كايسد»: opent en sluit.", x="شباك"),
    na(LO, "Zou u me kunnen helpen? (tegen een man)", "{/عافاك /إلا سمحتي }واش {ممكن/يمكن ليك} {تعاوني/تعاونني}", "*wāš mumkin tʿāwənni?*", x="واش ممكن…؟"),
    na(LO, "Welke papieren heb ik nodig?", "{شنو/شمن} {هما /هوما /}{الوراق/وراق} {اللي /}خاصني", "*šnu l-wrāq lli xəṣṣni?*", x="وراقك"),
]
les(2, 6, "L66", "Aan het loket", "Papieren regelen en beleefd blijven", ["beleefd iets vragen aan een loket.", "vragen welke papieren ik nodig heb.", "rustig een oplossing zoeken als het niet lukt."], wd, gr, oef, toets)

# ───────────────────────────── L67 ─────────────────────────────
wd = woorden(2, 6, "L67", """
حساب بنكي | ḥsāb bənki | bankrekening | uitdrukking | | كونط
گيشي أوطوماتيك | giši uṭumaṭīk | geldautomaat | uitdrukking | Uit het Frans.
كود سري | kūd sirri | pincode | uitdrukking
حوالة | ḥawāla | overschrijving, geldzending | zelfstandig naamwoord | | ڤيرمون
سحبت | sḥəbt | ik nam op (geld) | werkwoord
حطيت الفلوس | ḥəṭṭīt l-flūs | ik stortte geld | uitdrukking
كريدي | krīdi | lening, krediet | zelfstandig naamwoord | Uit het Frans.
دين | dīn | schuld | zelfstandig naamwoord
كانوفر | kanwəffər | ik spaar | werkwoord
مصروف | məṣrūf | uitgaven, zakgeld | zelfstandig naamwoord
فلوس العائلة | flūs l-ʿāʾila | geld voor de familie | uitdrukking
كومسيون | kumisyūn | commissie, kosten | zelfstandig naamwoord | Uit het Frans.
ورو | uru | euro | zelfstandig naamwoord | | أورو;اورو
سنتيم | santīm | centime | zelfstandig naamwoord
كولية | kulya | pakketje | zelfstandig naamwoord | Uit het Frans (*colis*). | كولي;كولية
جوا | jwa | envelop | zelfstandig naamwoord
ميات | myāt | honderden | telwoord
وصل | wəṣl | bon, ontvangstbewijs | zelfstandig naamwoord | | روسي
آلاف | ālāf | duizenden | telwoord
مليار | məlyār | miljard | telwoord
غالط | ġāləṭ | fout, vergist | bijvoeglijk naamwoord
مزور | mzəwwər | vals, nagemaakt | bijvoeglijk naamwoord
""")
gr = [
    gram("Grote getallen lezen",
        tabel(["Getal", "Darija", "Uitspraak"], [
            ["200", "ميتين", "mītayn"], ["1.500", "ألف وخمسمية", "ʾalf u xəmsmyya"], ["3.000", "تلت آلاف", "tlət ālāf"], ["12.000", "طناش ألف", "ṭnāš ʾalf"], ["25.000", "خمسة وعشرين ألف", "xəmsa u ʿəšrīn ʾalf"], ["100.000", "ميات ألف", "myāt ʾalf"], ["1.000.000", "مليون", "məlyūn"]], [1]),
        tekst("Van 3 tot en met 10 zeg je **ālāf**, daarboven weer **ʾalf**. Tussen de delen komt steeds «و»: *ʾalf u xəmsmyya u ʿəšrīn* (1.520)."),
        waarom("Dezelfde regel als bij *tlata d l-ktūba*: 3 tot en met 10 vragen meervoud, daarna enkelvoud. Eén regel die je al kende, alleen met meer nullen.")),
    gram("Rial, dirham, frank: goed rekenen",
        tabel(["Bedrag", "In rial", "In frank (centime)"], [
            ["1 dirham", "20", "100"], ["50 dirham", "1.000", "5.000"], ["100 dirham", "2.000", "10.000"], ["1.000 dirham", "20.000", "100.000"], ["10.000 dirham", "200.000", "1 miljoen"]], []),
        vb("""شراها بمليون. | šrāha b-məlyūn. | Hij kocht hem voor een miljoen (centimes), dus 10.000 dirham.
هادي بألفين ريال. | hādi b-ʾalfayn ryāl. | Dit kost tweeduizend rial, dus honderd dirham."""),
        waarom("Vroeger rekenden mensen in rial en frank. Hun hoofd doet dat nog steeds, ook al staat er *dirham* op het briefje. Op de markt hoor je rial, bij auto's en huizen frank. Hoor je een schrikbarend bedrag, deel dan eerst door 20 of door 100."),
        letop("Twijfel je? Vraag: «بالدرهم ولا بالريال؟» (*in dirham of in rial?*). Dat vraagt iedereen, ook Marokkanen.")),
    gram("Geld sturen, opnemen en lenen",
        vb("""بغيت نصيفط ميتين أورو لمي. | bġīt nṣīfəṭ mītayn uru l-mmi. | Ik wil tweehonderd euro naar mijn moeder sturen.
شحال الكومسيون؟ | šḥāl l-kumisyūn? | Hoeveel zijn de kosten?
كانتسال ليه ألف درهم. | kantsāl līh ʾalf dərhəm. | Hij is me duizend dirham schuldig."""),
        waarom("Schuld gaat in het Darija over wie **recht** heeft: «كانتسال ليه» is *ik heb van hem tegoed*. Andersom zeg je «كايتسال ليا» (*hij heeft van mij tegoed, ik ben hem schuldig*). Kijk dus altijd wie de persoon van het werkwoord is.")),
    gram("Gesprek: de geldautomaat werkt niet",
        vb("""السلام. الگيشي أوطوماتيك كلا ليا الكارط! | s-salām. l-giši uṭumaṭīk kla liya l-kāṛṭ! | Hallo. De geldautomaat heeft mijn pas ingeslikt!
واش دخلتي الكود السري غالط؟ | wāš dəxxəlti l-kūd s-sirri ġāləṭ? | Hebt u een verkeerde pincode ingevoerd?
يمكن. كنت بغيت نسحب تلت آلاف درهم. | yəmkən. kunt bġīt nəsḥəb tlət ālāf dərhəm. | Misschien. Ik wilde drieduizend dirham opnemen.
ما تخافش. عطيني لاكارط، ونعطيك الفلوس من الشباك. | ma txāfš. ʿṭīni la-kāṛṭ, u nəʿṭīk l-flūs mən š-šəbbāk. | Maakt u zich geen zorgen. Geef me uw identiteitskaart, dan geef ik u het geld aan het loket.
الله يخليك. وواش نقدر نصيفط حوالة لهولندا؟ | ḷḷāh yxəllīk. u wāš nəqdər nṣīfəṭ ḥawāla l-hulanda? | Dank u. En kan ik geld overmaken naar Nederland?
إييه، عمر هاد المطبوع. الكومسيون ستين درهم. | iyyəh, ʿəmmər had l-məṭbūʿ. l-kumisyūn səttīn dərhəm. | Ja, vul dit formulier in. De kosten zijn zestig dirham."""),
        letop("«كلا ليا الكارط»: *hij at me de kaart op*. Met «ليا» laat je horen dat het **jou** overkwam.")),
]
oef = [
    ("Woorden herkennen", [
        ko(GE, "حوالة | overschrijving\nكريدي | lening\nدين | schuld\nمصروف | uitgaven\nكومسيون | commissie, kosten"),
        ko(GE, "كود سري | pincode\nوصل | bon\nجوا | envelop\nمزور | vals\nغالط | fout"),
        lu(GE, "سحبت ألف وخمسمية درهم", "Hoeveel nam deze persoon op?", ["1500 dirham", "1050 dirham", "500 dirham"], "*ʾalf u xəmsmyya*."),
        mk(GE, "Je legt elke maand geld opzij. Wat zeg je?", ["كانوفر", "كانسحب", "كانخسر"], "Sparen.", x="كانوفر"),
    ]),
    ("Rekenen met grote getallen", [
        mk(GE, "Hoe zeg je 5.000?", ["خمس آلاف", "خمسة ألف", "خمسين ألف"], "3 tot en met 10: *ālāf*.", x="آلاف"),
        mk(GE, "Hoe zeg je 15.000?", ["خمسطاش ألف", "خمسطاش آلاف", "خمسة وعشرة ألف"], "Boven 10: *ʾalf*.", x="ألف"),
        mk(GE, "«بألف ريال» — hoeveel dirham is dat?", ["50", "100", "20"], "Delen door 20.", x="ريال"),
        mk(GE, "Iemand kocht een auto voor «تلاتة د المليون» (in centimes). Hoeveel dirham is dat?", ["30.000", "3.000", "300.000"], "Eén miljoen centimes is 10.000 dirham.", x="مليون"),
        iv(GE, "بالدرهم ولا ___؟", "In dirham of in rial?", ["بالريال", "بالكيلو", "بالحساب"], "De redding op de markt.", x="ريال"),
        lu(GE, "الدار بميات ألف أورو", "Wat kost het huis?", ["100.000 euro", "1.000 euro", "1.000.000 euro"], "*myāt ʾalf*."),
    ]),
    ("Bij de bank en de post", [
        od(GE, "Ik wil een pakketje naar Nederland sturen.", "بغيت نصيفط كولية لهولندا.", "«بغيت» + kale vorm."),
        iv(GE, "عافاك عطيني ___ باش نرجع إلا كان شي مشكل.", "Geef me de bon alstublieft, zodat ik terug kan komen als er een probleem is.", ["الوصل", "الجوا", "الدين"], "Het ontvangstbewijs.", x="وصل"),
        lu(GE, "الحوالة غادي توصل من دابا تلت أيام", "Wanneer komt het geld aan?", ["over drie dagen", "over drie uur", "vandaag"], "*tlət iyyām*: drie dagen."),
    ]),
    ("Vertalen", [
        an(GE, "كل شهر كانوفر شوية باش نشري الطوموبيل.", "kul šhər kanwəffər šwiyya bāš nəšri ṭ-ṭumubīl.", ["{elke/iedere} maand spaar ik {een beetje/wat} {/geld }om {een/de} auto te kopen", "ik spaar {elke/iedere} maand {een beetje/wat} {/geld }om {een/de} auto te kopen"], "«باش»: doel.", x="كانوفر"),
        an(GE, "نسيت الكود السري ديالي.", "nsīt l-kūd s-sirri dyāli.", ["ik ben mijn {pincode/code} vergeten", "ik vergat mijn {pincode/code}"], "«سري»: geheim.", x="كود سري"),
        na(GE, "Ik wil geld opnemen.", "{/أنا }بغيت {نسحب/نجبد/ناخد} {الفلوس/شي فلوس/فلوس}", "*bġīt nəsḥəb l-flūs*.", x="سحبت"),
        na(GE, "Hoeveel zijn de kosten?", "{شحال/بشحال} {/هو /هي }{الكومسيون/المصاريف}", "*šḥāl l-kumisyūn?*", x="كومسيون"),
        na(GE, "drieduizend dirham", "{تلت آلاف/تلتالاف/3000/تلات آلاف} {درهم/د الدراهم}", "*tlət ālāf dərhəm*.", x="آلاف"),
    ]),
    ("Zelf spreken", [spreek(GE, "Speel hardop een bezoek aan de bank: je wilt geld opnemen, geld sturen naar familie en vragen over een lening. Noem alle bedragen hardop in dirham en in rial.",
        """بغيت نصيفط ألفين وخمسمية درهم لجداتي. هادي خمسين ألف ريال! | bġīt nṣīfəṭ ʾalfayn u xəmsmyya dərhəm l-jəddāti. hādi xəmsīn ʾalf ryāl! | Ik wil 2.500 dirham naar mijn oma sturen. Dat is vijftigduizend rial!
واش ممكن تشرح ليا الكريدي؟ شحال غادي نخلص ف الشهر؟ | wāš mumkin təšrəḥ liya l-krīdi? šḥāl ġādi nxəlləṣ f š-šhər? | Zou u me de lening kunnen uitleggen? Hoeveel ga ik per maand betalen?""",
        ["Ik noemde minstens zes bedragen boven de duizend.", "Ik rekende minstens twee bedragen om naar rial.", "Ik vroeg naar de kosten.", "Ik gebruikte *wāš mumkin*."],
        "Oefen met kassabonnen: lees elk bedrag voor en reken het om naar rial. Na twintig bonnen gaat het vanzelf.")]),
]
toets = [
    ko(GE, "حساب بنكي | bankrekening\nگيشي أوطوماتيك | geldautomaat\nكولية | pakketje\nورو | euro\nمليار | miljard"),
    mk(GE, "Hoe zeg je 8.000?", ["تمن آلاف", "تمنية ألف", "تمانين ألف"], "3 tot en met 10: *ālāf*.", x="آلاف"),
    mk(GE, "«هادي بميتين ريال». Hoeveel dirham?", ["10", "20", "200"], "200 gedeeld door 20.", x="ريال"),
    mk(GE, "Wie krijgt nog geld als je zegt «كانتسال ليه ميات درهم»?", ["ik", "hij", "niemand"], "Ik heb van hem tegoed.", x="دين"),
    mk(GE, "Iemand zegt dat een appartement «ستين مليون» kost (in centimes). Hoeveel dirham is dat?", ["600.000", "60.000", "6.000.000"], "60 keer 10.000.", x="مليون"),
    lu(GE, "هاد الورقة مزورة!", "Wat is er met het biljet?", ["Het is vals.", "Het is oud.", "Het is gescheurd."], "*mzəwwra*."),
    lu(GE, "خلصت سبعطاش ألف درهم ف الرحلة", "Wat kostte de reis?", ["17.000 dirham", "7.000 dirham", "70.000 dirham"], "*sbəʿṭāš ʾalf*."),
    iv(GE, "الگيشي كلا ___ الكارط.", "De automaat heeft mijn pas ingeslikt.", ["ليا", "معايا", "عليا"], "Het overkwam mij.", x="گيشي أوطوماتيك"),
    iv(GE, "دخلت الكود ___ وحبسات الكارط.", "Ik voerde de code verkeerd in en de pas werd geblokkeerd.", ["غالط", "مزور", "ناقص"], "Fout.", x="غالط"),
    od(GE, "Hoeveel gaat het kosten om tweehonderd euro te sturen?", "شحال غادي نخلص باش نصيفط ميتين أورو؟", "Doel met «باش»."),
    an(GE, "خويا سلف ليا الفلوس، والشهر الجاي غادي نردهم ليه.", "xūya sləf liya l-flūs, u š-šhər j-jāy ġādi nrəddhum līh.", ["mijn broer {leende me geld/heeft me geld geleend}{,/} en volgende maand {geef ik het hem terug/geef ik het aan hem terug/ga ik het hem teruggeven}"], "«الفلوس» is meervoud: *-hum*.", x="سلفت"),
    na(GE, "Ik spaar elke maand.", "{/أنا }كانوفر كل شهر", "*kanwəffər kul šhər*.", x="كانوفر"),
    na(GE, "Geef me de bon. (tegen een man)", "عطيني {الوصل/الروسي}", "*ʿṭīni l-wəṣl*.", x="وصل"),
]
les(2, 6, "L67", "Bank, post en geld", "Geld regelen en grote bedragen begrijpen", ["bedragen tot een miljoen zeggen en verstaan.", "omrekenen tussen dirham, rial en centime.", "geld opnemen, sturen en over schulden praten."], wd, gr, oef, toets)

# ───────────────────────────── L68 ─────────────────────────────
wd = woorden(2, 6, "L68", """
طلب الخدمة | ṭalab l-xədma | sollicitatie | uitdrukking
مقابلة | muqābala | gesprek, interview | zelfstandig naamwoord | | انتروتيان
سيڤي | sivi | cv | zelfstandig naamwoord | Uit het Frans.
إعلان | ʾiʿlān | advertentie, aankondiging | zelfstandig naamwoord | | انونص
خبرة | xibra | werkervaring | zelfstandig naamwoord
تكوين | təkwīn | opleiding, training | zelfstandig naamwoord | | فورماسيون
مهارة | mahāra | vaardigheid | zelfstandig naamwoord
مسؤولية | masʾūliyya | verantwoordelijkheid | zelfstandig naamwoord
مسؤول | məsʾūl | verantwoordelijk;verantwoordelijke | bijvoeglijk naamwoord
كتبة | ktība | het schrijven | zelfstandig naamwoord | Van «كتب». | كتيبة;الكتابة
خروج | xrūj | het weggaan | zelfstandig naamwoord | Van «خرج».
دخول | dxūl | het binnengaan, toegang | zelfstandig naamwoord | Van «دخل».
بيع | bīʿ | verkoop | zelfstandig naamwoord | Van «باع».
شرا | šra | aankoop | zelfstandig naamwoord | Van «شرا».
سياقة | siyāqa | het autorijden | zelfstandig naamwoord | Van «ساق».
طياب | ṭyāb | het koken | zelfstandig naamwoord | Van «طيب».
تنظيم | tənḍīm | organisatie, ordening | zelfstandig naamwoord
توقيت | təwqīt | werktijden, rooster | zelfstandig naamwoord
كوميرسيال | kumirsyāl | verkoper, vertegenwoordiger | zelfstandig naamwoord | Uit het Frans.
سكريتيرة | skritīra | secretaresse | zelfstandig naamwoord
قبلوني | qəbluni | ze namen me aan | werkwoord
ما قبلونيش | ma qəblūnīš | ze namen me niet aan | werkwoord
""")
gr = [
    gram("Van werkwoord naar ding: het koken, het rijden",
        vb("""كايعجبني الطياب. | kayʿjəbni ṭ-ṭyāb. | Ik hou van koken.
السياقة ف كازا صعيبة. | s-siyāqa f Kāẓa ṣʿība. | Autorijden in Casablanca is moeilijk.
ممنوع الدخول. | məmnūʿ d-dxūl. | Verboden toegang."""),
        tekst("Van bijna elk werkwoord kun je een **zelfstandig naamwoord** maken: *koken* → *het koken*. Het krijgt meestal een lidwoord."),
        tabel(["Vorm", "Werkwoord", "Naamwoord"], [
            ["-ū-", "خرج|xrəj", "خروج|xrūj"], ["-ū-", "دخل|dxəl", "دخول|dxūl"], ["-ī-", "باع|bāʿ", "بيع|bīʿ"], ["-ā-", "طيب|ṭəyyəb", "طياب|ṭyāb"], ["-a", "خدم|xdəm", "خدمة|xədma"], ["tə-CC-ī-C", "نظم|nəḍḍəm", "تنظيم|tənḍīm"]], [1, 2]),
        waarom("Het Nederlands plakt er *het* voor (*het koken*) of maakt er iets nieuws van (*verkoop, toegang*). In het Darija bestaat er geen vaste regel voor alle werkwoorden, maar wel een handvol vormen die steeds terugkomen. Een *ū* of *ī* in het midden is een goed vermoeden.")),
    gram("Wat je kunt en waar je goed in bent",
        vb("""عندي خمس سنين د الخبرة ف البيع. | ʿəndi xəms snīn d l-xibra f l-bīʿ. | Ik heb vijf jaar ervaring in de verkoop.
كانعرف نسوق ونتعامل مع الناس. | kanʿrəf nsūq u ntʿāməl mʿa n-nās. | Ik kan autorijden en met mensen omgaan.
أنا مزيان ف التنظيم. | āna məzyān f t-tənḍīm. | Ik ben goed in organiseren."""),
        waarom("*Kunnen* heeft twee gezichten: «كانقدر» is *ik ben in staat, het lukt nu*, «كانعرف» is *ik heb het geleerd*. In een sollicitatie gaat het over wat je geleerd hebt, dus «كانعرف».")),
    gram("Een sollicitatiegesprek voorbereiden",
        tabel(["Vraag", "Zo begin je je antwoord"], [
            ["هضر ليا على راسك|hḍər liya ʿla rāsək", "سميتي… وعندي…|smiyti… u ʿəndi…"], ["علاش بغيتي هاد الخدمة؟|ʿlāš bġīti had l-xədma?", "حيت كانقلب على…|ḥīt kanqəlləb ʿla…"], ["شنو الخبرة ديالك؟|šnu l-xibra dyālək?", "خدمت تلت سنين ف…|xdəmt tlət snīn f…"], ["فوقاش تقدر تبدا؟|fuqāš təqdər təbda?", "من الشهر الجاي|mən š-šhər j-jāy"]], [0, 1]),
        waarom("Je hoeft niet elk mogelijk antwoord te kennen, alleen het **begin**. Heb je de eerste drie woorden, dan komt de rest. Leer daarom openingszinnen uit je hoofd en geen hele verhalen."),
        letop("In grote bedrijven wordt het gesprek vaak half in het Frans gevoerd. Zeg rustig: «واش ممكن نهضرو بالدارجة؟».")),
    gram("Gesprek: de sollicitatie",
        vb("""مرحبا. قريت السيڤي ديالك. هضري ليا شوية على راسك. | mərḥba. qrīt s-sivi dyālək. həḍri liya šwiyya ʿla rāsək. | Welkom. Ik heb uw cv gelezen. Vertelt u eens iets over uzelf.
سميتي سلمى. خدمت ربع سنين سكريتيرة ف شركة د النقل. | smiyti Səlma. xdəmt rəbʿ snīn skritīra f šarika d n-naql. | Ik heet Salma. Ik heb vier jaar als secretaresse gewerkt bij een transportbedrijf.
وعلاش خرجتي منها؟ | u ʿlāš xrəjti mənha? | En waarom bent u daar weggegaan?
حيت بغيت مسؤولية كبر. كايعجبني التنظيم. | ḥīt bġīt masʾūliyya kbər. kayʿjəbni t-tənḍīm. | Omdat ik meer verantwoordelijkheid wilde. Ik hou van organiseren.
مزيان. شنو التوقيت اللي مناسب ليك؟ | məzyān. šnu t-təwqīt lli munāsib līk? | Goed. Welke werktijden komen u uit?
من التمنية حتى الربعة، حيت عندي ولد ف المدرسة. | mən t-tmənya ḥtta r-rəbʿa, ḥīt ʿəndi wəld f l-mədrāsa. | Van acht tot vier, want ik heb een zoon op school.
واخا. غادي نعيطو ليك هاد السيمانة. | wāxxa. ġādi nʿəyyṭu līk had s-sīmāna. | Goed. We bellen u deze week."""),
        letop("«خرجتي منها» is netjes *weggegaan*. Zeg je «جراو عليا» (*jrāw ʿliya*), dan ben je ontslagen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(SO, "خبرة | werkervaring\nتكوين | opleiding\nمهارة | vaardigheid\nمقابلة | gesprek, interview\nإعلان | advertentie"),
        ko(NW, "خروج | het weggaan\nدخول | het binnengaan\nبيع | verkoop\nسياقة | het autorijden\nطياب | het koken"),
        lu(SO, "قبلوني!", "Wat is het nieuws?", ["Ik ben aangenomen.", "Ik ben afgewezen.", "Ik ga op gesprek."], "*Ze accepteerden me.*"),
        mk(NW, "Op een deur staat «ممنوع الدخول». Wat betekent het?", ["Verboden toegang.", "Ingang.", "Verboden te roken."], "Van «دخل»: binnengaan.", x="دخول"),
    ]),
    ("Van werkwoord naar naamwoord", [
        mk(NW, "Welk naamwoord hoort bij «ساق» (rijden)?", ["سياقة", "سوق", "سواقة د الخضرة"], "*siyāqa*.", x="سياقة"),
        iv(NW, "كايعجبني ___ بزاف، خصوصا الحلوة.", "Ik hou erg van koken, vooral van zoetigheid maken.", ["الطياب", "طيبت", "كانطيب"], "Na «كايعجبني» hier een naamwoord.", x="طياب"),
        iv(NW, "خدام ف ___ والشرا د الطوموبيلات.", "Hij werkt in de koop en verkoop van auto's.", ["البيع", "باع", "كايبيع"], "*l-bīʿ u š-šra*.", x="بيع"),
        vv(NW, "Maak het naamwoord:", [("خرج", "خروج", "xrūj"), ("دخل", "دخول", "dxūl"), ("باع", "بيع", "bīʿ")], "*-ū-* of *-ī-* in het midden."),
        mk(SO, "Je hebt leren autorijden. Hoe zeg je \"ik kan rijden\"?", ["كانعرف نسوق", "كانقدر سقت", "كانبغي نسوق"], "Geleerd: «كانعرف».", x="سياقة"),
        lu(SO, "عندي عشر سنين د الخبرة ف التنظيم", "Waarin heeft deze persoon ervaring?", ["organiseren", "verkopen", "autorijden"], "*f t-tənḍīm*."),
    ]),
    ("Solliciteren", [
        od(SO, "Ik las de advertentie op internet.", "قريت الإعلان ف الأنترنيت.", "Een goede openingszin."),
        od(SO, "Ik zoek werk met meer verantwoordelijkheid.", "كانقلب على خدمة فيها مسؤولية كبر.", "«فيها»: waarin."),
        lu(SO, "التوقيت من التسعود حتى الخمسة، والسبت عطلة", "Wat hoor je over de werktijden?", ["van negen tot vijf, zaterdag vrij", "van zeven tot vijf, zaterdag vrij", "van negen tot vijf, ook zaterdag"], "*mən t-tsʿūd ḥtta l-xəmsa*."),
    ]),
    ("Vertalen", [
        an(SO, "ما قبلونيش حيت ما عنديش الخبرة.", "ma qəblūnīš ḥīt ma ʿəndīš l-xibra.", ["ze {namen me niet aan/hebben me niet aangenomen/hebben me afgewezen/wezen me af} {omdat ik geen ervaring heb/omdat ik geen ervaring had/omdat ik geen werkervaring heb}", "ik {ben/werd} {niet aangenomen/afgewezen} omdat ik geen {ervaring/werkervaring} {heb/had}"], "*Ma … nī-š*.", x="ما قبلونيش"),
        an(NW, "الخروج من الخدمة ف الربعة.", "l-xrūj mən l-xədma f r-rəbʿa.", ["{het werk is om vier uur afgelopen/het werk stopt om vier uur/het werk eindigt om vier uur/de werkdag eindigt om vier uur/je gaat om vier uur van je werk/om vier uur ga je van je werk/het werk is om vier uur klaar}", "het vertrek van het werk is om vier uur"], "Letterlijk: *het weggaan van het werk*.", x="خروج"),
        na(SO, "Ik heb vijf jaar ervaring.", "عندي {خمس سنين/خمسة د السنين/5 سنين} {د/ديال} {الخبرة/خبرة}", "*ʿəndi xəms snīn d l-xibra*.", x="خبرة"),
        na(NW, "Ik hou van koken.", "{كايعجبني الطياب/كانبغي الطياب/كانبغي نطيب/كايعجبني نطيب}", "*kayʿjəbni ṭ-ṭyāb*.", x="طياب"),
        na(SO, "Wanneer kan ik beginnen?", "فوقاش {/أنا }{نقدر نبدا/ممكن نبدا/يمكن ليا نبدا}", "*fuqāš nəqdər nəbda?*", x="نبدا"),
    ]),
    ("Zelf spreken", [spreek(SO, "Speel hardop een sollicitatiegesprek voor een baan die je echt zou willen. Vertel over jezelf, je opleiding, je ervaring, waar je goed in bent en welke werktijden je wilt. Stel ook zelf twee vragen.",
        """عندي ديپلوم ف التجارة وخدمت عامين ف البيع. | ʿəndi diplūm f t-tijāra u xdəmt ʿāmayn f l-bīʿ. | Ik heb een diploma in handel en heb twee jaar in de verkoop gewerkt.
كانعرف نهضر الهولندية والدارجة، وكايعجبني نتعامل مع الناس. | kanʿrəf nəhḍər l-hulandiyya u d-dārija, u kayʿjəbni ntʿāməl mʿa n-nās. | Ik spreek Nederlands en Darija en ik ga graag met mensen om.""",
        ["Ik vertelde over opleiding en ervaring.", "Ik gebruikte minstens vier naamwoorden van werkwoorden.", "Ik gebruikte *kanʿrəf* voor wat ik kan.", "Ik stelde zelf twee vragen."],
        "Neem het op en doe het een dag later opnieuw. De tweede keer klink je altijd zekerder.")]),
]
toets = [
    ko(SO, "طلب الخدمة | sollicitatie\nمسؤول | verantwoordelijk\nتوقيت | werktijden\nسيڤي | cv\nشرا | aankoop"),
    mk(NW, "Welk woord is een naamwoord en geen werkwoord?", ["خروج", "خرج", "كايخرج"], "*xrūj*: het weggaan.", x="خروج"),
    mk(NW, "Wat betekent «كتبة زوينة»?", ["mooi handschrift, mooi geschreven", "een mooi boek", "hij schreef mooi"], "Het schrijven.", x="كتبة"),
    mk(SO, "Wat zeg je als je iets **geleerd** hebt?", ["كانعرف", "كانقدر", "كانتسنى"], "*Ik kan* in de zin van *ik weet hoe*.", x="خبرة"),
    mk(SO, "«هضر ليا على راسك». Wat doe je?", ["over jezelf vertellen", "over je hoofdpijn vertellen", "over je baas vertellen"], "«راسك»: jezelf.", x="راسك"),
    lu(SO, "غادي ندوز المقابلة نهار الخميس", "Wat gebeurt er donderdag?", ["een sollicitatiegesprek", "een examen", "een opleiding"], "*l-muqābala*."),
    lu(NW, "السياقة ف الليل كاتعييني", "Wat vindt deze persoon vermoeiend?", ["'s nachts rijden", "'s nachts werken", "'s nachts koken"], "*s-siyāqa f l-līl*."),
    iv(SO, "خدمت عامين ___ ف واحد المكتب.", "Ik (een vrouw) heb twee jaar als secretaresse op een kantoor gewerkt.", ["سكريتيرة", "كوميرسيال", "مسؤول"], "Beroep zonder *als*.", x="سكريتيرة"),
    iv(NW, "عندو محل د ___ والشرا.", "Hij heeft een zaak in koop en verkoop.", ["البيع", "الخروج", "التكوين"], "*l-bīʿ u š-šra*.", x="بيع"),
    od(SO, "Ze zeiden dat ze me deze week zouden bellen.", "قالو ليا بلي غادي يعيطو ليا هاد السيمانة.", "Doorvertellen met «بلي»."),
    an(SO, "المسؤولية كبيرة ولكن الصالير مزيان.", "l-masʾūliyya kbīra walākin ṣ-ṣālīr məzyān.", ["de verantwoordelijkheid is groot{,/} maar het {salaris/loon} is goed"], "«مسؤولية» is vrouwelijk.", x="مسؤولية"),
    na(SO, "Ik ben goed in verkopen. (een man)", "{/أنا }{مزيان/واعر/ناضي} ف البيع", "*āna məzyān f l-bīʿ*.", x="بيع"),
    na(SO, "Ze hebben me aangenomen.", "قبلوني{/ ف الخدمة}", "*qəbluni*.", x="قبلوني"),
]
les(2, 6, "L68", "Solliciteren", "Over werk, ervaring en vaardigheden praten", ["een eenvoudig sollicitatiegesprek voeren.", "van een werkwoord een naamwoord maken.", "vertellen wat ik kan en heb gedaan."], wd, gr, oef, toets)

# ───────────────────────────── H17 ─────────────────────────────
gr = [
    gram("Overzicht: wat iemand zei",
        tabel(["Hij zei", "Jij vertelt", "Sleutelwoord"], [
            ["أنا مشغول|āna məšġūl", "قال بلي مشغول|qāl bəlli məšġūl", "bəlli"], ["جي غدا!|ji ġədda!", "قال ليا نجي غدا|qāl liya nji ġədda", "kaal"], ["واش عندك الوقت؟|wāš ʿəndək l-wəqt?", "سولني واش عندي الوقت|səwwəlni wāš ʿəndi l-wəqt", "wāš"], ["فين ساكن؟|fīn sākən?", "سولني فين ساكن|səwwəlni fīn sākən", "vraagwoord"]], [0, 1]),
        waarom("Mededeling, opdracht, vraag: eerst bepaal je **wat voor zin** het was, dan kies je het sleutelwoord. De tijd laat je met rust, de persoon draai je om.")),
    gram("Overzicht: beleefd zijn in vier stappen",
        tabel(["Stap", "Darija", "Nederlands"], [
            ["groeten", "السلام عليكم|s-salāmu ʿlīkum", "goedendag"], ["openen", "إلا سمحتي|īla sməḥti", "pardon"], ["vragen", "واش ممكن…|wāš mumkin…", "zou het kunnen…"], ["bedanken", "الله يجازيك بخير|ḷḷāh yjāzīk bi-xīr", "heel erg bedankt"]], [1]),
        waarom("Beleefdheid is een volgorde, geen lijst woorden. Sla je de eerste stap over, dan helpen de andere drie niet meer.")),
    gram("Een volledig gesprek",
        vb("""شنو قالو ليك ف البنكة؟ | šnu qālu līk f l-bənka? | Wat zeiden ze bij de bank?
قالو ليا بلي الملف ناقص. | qālu liya bəlli l-miləff nāqəṣ. | Ze zeiden dat het dossier onvolledig is.
وشنو خاصك تجيب؟ | u šnu xəṣṣək tjīb? | En wat moet je meebrengen?
سولوني واش عندي كونطرا. قلت ليهم بلي عاد قبلوني ف الخدمة. | səwwluni wāš ʿəndi kunṭra. qəlt līhum bəlli ʿād qəbluni f l-xədma. | Ze vroegen of ik een contract had. Ik zei dat ik net was aangenomen.
وشحال بغيتي تاخد كريدي؟ | u šḥāl bġīti tāxud krīdi? | En hoeveel wil je lenen?
خمسين ألف درهم. نصحوني نتسنى حتى نخدم ست شهور. | xəmsīn ʾalf dərhəm. nəṣḥuni ntsənna ḥtta nəxdəm sətt šhūr. | Vijftigduizend dirham. Ze raadden me aan te wachten tot ik zes maanden werk.
عندهم الحق. وفر شوية ف هاد الوقت! | ʿəndhum l-ḥəqq. wəffər šwiyya f had l-wəqt! | Ze hebben gelijk. Spaar in die tijd een beetje!"""),
        letop("Zoek in dit gesprek een mededeling, een vraag en een advies die worden doorverteld.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "مطبوع | formulier\nحوالة | overschrijving\nخبرة | werkervaring\nكذبة | leugen\nنوبة | beurt"),
        ko(V, "كانوفر | ik spaar\nكانوقع | ik onderteken\nسحبت | ik nam op (geld)\nقبلوني | ze namen me aan\nشكا | hij klaagde"),
        lu(LO, "إلا سمحتي، شكون اللخر ف الصف؟", "Wat vraagt deze persoon?", ["wie de laatste in de rij is", "waar de rij begint", "wie er aan de beurt is"], "*škun l-ləxxər f ṣ-ṣəff*."),
        mk(NW, "Welk woord betekent *verkoop*?", ["بيع", "شرا", "دخول"], "Van «باع».", x="بيع"),
    ]),
    ("Doorvertellen en vragen", [
        mk(DV, "De buurvrouw vraagt: «فين مشا راجلك؟» Wat vertel jij (een vrouw)?", ["سولاتني فين مشا راجلي", "سولاتني فين مشا راجلك", "سولاتني واش مشا راجلي"], "*Jouw man* wordt *mijn man*.", x="سولني واش"),
        iv(DV, "با قال ليا ___ عندي الحق.", "Papa zei dat ik gelijk had.", ["بلي", "باش", "واش"], "Mededeling: «بلي».", x="قال بلي"),
        iv(DV, "الطبيب قال ليها ___ الدوا قبل الماكلة.", "De dokter zei dat ze het medicijn voor het eten moest innemen.", ["تاخد", "خدات", "كاتاخد"], "Opdracht: kaal, zij.", x="قال ليا باش"),
        iv(LO, "واش ممكن ___ ليا هاد الورقة بالدارجة؟", "Zou u me dit papier in het Darija kunnen uitleggen?", ["تشرح", "شرحتي", "كاتشرح"], "«ممكن» + kaal.", x="واش ممكن…؟"),
        vt(DV, "Zet «نصح» (aanraden) in de verleden tijd:", "nseh", "ana hiya huma", "*nṣəḥt, nəṣḥat, nəṣḥu*."),
    ]),
    ("Getallen en papieren", [
        mk(GE, "Hoe zeg je 45.000?", ["خمسة وربعين ألف", "ربعين وخمس آلاف", "ربع آلاف وخمسة"], "Eerst de eenheid, dan het tiental, dan *ʾalf*.", x="ألف"),
        od(LO, "Ik moet dit formulier vóór vrijdag ondertekenen.", "خاصني نوقع هاد المطبوع قبل الجمعة.", "«خاصني» + kaal."),
        lu(GE, "كانخلص ربع آلاف وخمسمية ف الشهر", "Hoeveel betaalt deze persoon per maand?", ["4500", "5400", "4050"], "*rəbʿ ālāf u xəmsmyya*."),
    ]),
    ("Vertalen", [
        an(DV, "حلف بلي عمرو ما شاف هاد الراجل.", "ḥləf bəlli ʿəmmru ma šāf had r-rājəl.", ["hij zwoer dat hij {deze/die} man {nog /}nooit {had gezien/gezien had/heeft gezien}"], "«عمرو ما»: nog nooit.", x="حلف"),
        an(SO, "خاصني التكوين باش نولي مسؤول.", "xəṣṣni t-təkwīn bāš nwəlli məsʾūl.", ["ik heb {een/de} {opleiding/training} nodig om {verantwoordelijke/leidinggevende/verantwoordelijk/chef} te worden"], "«باش نولي»: om te worden.", x="تكوين"),
        na(DV, "Ze zei dat ze morgen zou komen.", "{/هي }قالت {بلي/باللي} غادي تجي غدا", "*qālət bəlli ġādi tji ġədda*.", x="قال بلي"),
        na(LO, "Waar is loket nummer vijf?", "فين {/كاين }{الشباك/الگيشي} {رقم/نمرة} خمسة", "*fīn š-šəbbāk rəqm xəmsa?*", x="شباك"),
        na(GE, "Ik wil geld naar mijn moeder sturen.", "{/أنا }بغيت نصيفط {الفلوس/شي فلوس/فلوس} {لمي/ل مي/للواليدة}", "*bġīt nṣīfəṭ l-flūs l-mmi*.", x="حوالة"),
    ]),
    ("Zelf spreken", [spreek(DV, "Vertel hardop over een ochtend vol papierwerk: je ging langs gemeente, bank en post. Vertel door wat iedereen zei, vroeg en opdroeg, met bedragen en tijden.",
        """مشيت للمقاطعة، والموظف قال ليا بلي ناقصاني نسخة. | mšīt l-l-muqāṭaʿa, u l-muwəḍḍəf qāl liya bəlli nāqṣāni nusxa. | Ik ging naar het wijkkantoor en de ambtenaar zei dat ik een kopie miste.
من بعد سولوني ف البوسطة واش الكولية غالية. قلت ليهم فيها غير الحلوة! | mən bəʿd səwwluni f l-busṭa wāš l-kulya ġālya. qəlt līhum fīha ġīr l-ḥəlwa! | Daarna vroegen ze op het postkantoor of het pakketje waardevol was. Ik zei dat er alleen koekjes in zaten!""",
        ["Ik vertelde minstens zes uitspraken door.", "Ik gebruikte *bəlli*, *bāš* en *wāš*.", "Ik noemde minstens drie bedragen.", "Ik vertelde in volgorde."],
        "Papierwerk levert de beste verhalen op. Iedereen herkent het.")]),
]
toets = [
    ko(V, "قنصلية | consulaat\nدين | schuld\nسوء تفاهم | misverstand\nتوقيت | werktijden\nملف | dossier"),
    mk(DV, "Amina zegt: «ما كانعرفش». Wat vertel jij?", ["قالت بلي ما كاتعرفش", "قالت بلي ما كانعرفش", "قالت بلي ما عرفتش"], "Persoon om, tijd blijft.", x="قال بلي"),
    mk(LO, "Hoe vraag je beleefd om een kopie?", ["واش ممكن تعطيني نسخة؟", "عطيني نسخة دابا!", "فين نسختي؟"], "*Zou u me … kunnen geven?*", x="نسخة"),
    mk(GE, "«بعشر آلاف ريال». Hoeveel dirham?", ["500", "1.000", "200"], "10.000 gedeeld door 20.", x="آلاف"),
    mk(SO, "Wat vraagt de werkgever met «شنو الخبرة ديالك؟»?", ["naar je werkervaring", "naar je salaris", "naar je leeftijd"], "«خبرة»: ervaring.", x="خبرة"),
    lu(DV, "خبرني بلي المقابلة تبدلات لنهار التلات", "Wat is er veranderd?", ["het gesprek is nu op dinsdag", "het gesprek is nu op donderdag", "het gesprek gaat niet door"], "*nhār t-tlāt*."),
    lu(GE, "صيفطت ليهم ميتين وخمسين أورو", "Hoeveel is er gestuurd?", ["250 euro", "150 euro", "2.050 euro"], "*mītayn u xəmsīn*."),
    iv(LO, "إلا سمحتي، بغيت ___ واش هادا هو الصف.", "Pardon, ik wilde u vragen of dit de rij is.", ["نسولك", "سولتك", "تسولني"], "«بغيت» + kaal.", x="بغيت نسولك"),
    iv(NW, "بعد ___ من المدرسة، كايمشي للجردة.", "Na schooltijd (het uitgaan van school) gaat hij naar het park.", ["الخروج", "خرج", "كايخرج"], "Na «بعد» een naamwoord.", x="خروج"),
    vh(LO, "Vervoeg in het heden: «وافق» (akkoord gaan)", "wafeq", "ana huwa huma", "*kanwāfəq, kaywāfəq, kaywāfqu*."),
    vv(DV, "Vertel door: \"ze zei dat ze …\"", [("عيانة", "عيانة", "ʿəyyāna"), ("كانقلب على خدمة", "كاتقلب على خدمة", "katqəlləb ʿla xədma"), ("نسيت", "نسات", "nsāt")], "*Ik* wordt *zij*; bij «عيانة» verandert er niets."),
    od(DV, "Hij vroeg me hoeveel ik per maand verdien.", "سولني شحال كانصور ف الشهر.", "«كانصور» (*kanṣəwwər*): ik verdien."),
    an(LO, "الموظف طلب مني نجيب شهادة السكنى.", "l-muwəḍḍəf ṭləb mənni njīb šahādat s-sukna.", ["de {ambtenaar/medewerker} {vroeg me/vroeg mij/heeft me gevraagd} {om /}een {bewijs van woonplaats/woonbewijs} mee te {brengen/nemen}", "de {ambtenaar/medewerker} {vroeg me/vroeg mij} {om /}het {bewijs van woonplaats/woonbewijs} mee te {brengen/nemen}"], "«طلب من»: vragen om.", x="شهادة السكنى"),
    na(DV, "Hij zei dat ik moest tekenen.", "{/هو }قال ليا {/باش /خاصني }نوقع", "*qāl liya nwəqqəʿ*.", x="كانوقع"),
]
les(2, 6, "H17", "Herhaling blok 17", "Doorvertellen, loket, geld en werk", ["doorvertellen wat iemand zei, vroeg of opdroeg.", "beleefd zaken regelen aan een loket.", "over bedragen en werkervaring praten."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 65 tot en met 68 in je flashcards.")
