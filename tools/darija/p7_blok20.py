"""Darija, jaar 2 periode 7 blok 20: L77 t/m L80 en H20.  Gebruik: py tools/darija/p7_blok20.py (na werkwoorden_p7.py)"""
from dlib import *
tags(da_keuken="De Marokkaanse keuken: zo … als en de meeste", da_platteland="Stad en platteland vergelijken", da_sport="Sport en vrije tijd: beginnen, blijven, worden", da_film="Muziek, film en humor", da_nadruk="Nadruk door iets voorop te zetten")
V, D, LE, VE, VR, KA, BI, VO, NO, VG, RC, AV, DI, ME = "da-woorden", "da-gesprek", "da-lezen", "da-vertellen", "da-vroeger", "da-kaal", "da-bijzin", "da-volgorde", "da-nog", "da-vergelijken", "da-recept", "da-advies", "da-discussie", "da-mening"
KE, PL, SP, FI, NA_ = "da-keuken", "da-platteland", "da-sport", "da-film", "da-nadruk"

# ───────────────────────────── L77 ─────────────────────────────
wd = woorden(2, 7, "L77", """
قد | qədd | zo groot als, even … als | voegwoord
قد ما | qədd ma | zoveel als, hoe meer | voegwoord
أغلبية | ʾaġlabiyya | de meeste, de meerderheid | zelfstandig naamwoord
بسطيلة | bəsṭīla | hartige taart met kip en amandelen | zelfstandig naamwoord
رفيسة | rfīsa | gescheurd bladerdeeg met kip en linzen | zelfstandig naamwoord | Vaak na een geboorte.
طنجية | ṭənjiyya | stoofvlees in een kruik (Marrakech) | zelfstandig naamwoord
زعلوك | zəʿlūk | auberginesalade | zelfstandig naamwoord
راس الحانوت | rās l-ḥānūt | kruidenmengsel | zelfstandig naamwoord | Letterlijk: *het hoofd van de winkel*, het beste wat hij heeft.
خرقوم | xərqūm | kurkuma | zelfstandig naamwoord
تحميرة | təḥmīra | paprikapoeder | zelfstandig naamwoord
حامض مصير | ḥāməḍ mṣəyyər | ingelegde citroen | uitdrukking
سمن | smən | gerijpte, zoute boter | zelfstandig naamwoord
مرقة | mərqa | saus, jus | zelfstandig naamwoord
برقوق | bərqūq | pruimen | zelfstandig naamwoord
زبيب | zbīb | rozijnen | zelfstandig naamwoord
مقلي | məqli | gebakken | bijvoeglijk naamwoord
مشوي | məšwi | gegrild | bijvoeglijk naamwoord
مبخر | mbəxxər | gestoomd | bijvoeglijk naamwoord
كسكاس | kəskās | stoompan voor couscous | zelfstandig naamwoord
شهيوات | šhīwāt | lekkernijen | zelfstandig naamwoord (meervoud)
على العافية مهيلة | ʿla l-ʿāfya mhīla | op zacht vuur | uitdrukking
كانمرق | kanmərrəq | ik giet er saus over | werkwoord
مكونات | mukawwināt | ingrediënten | zelfstandig naamwoord (meervoud)
يدها حلوة | yəddha ḥluwa | zij kookt heerlijk | uitdrukking | Letterlijk: *haar hand is zoet*.
""")
gr = [
    gram("Zo … als: qədd en bḥāl",
        vb("""هاد الطاجين كبير قد هداك. | had ṭ-ṭājīn kbīr qədd hadāk. | Deze tajine is zo groot als die.
الطنجية بنينة بحال الطاجين. | ṭ-ṭənjiyya bnīna bḥāl ṭ-ṭājīn. | De tanjia is even lekker als de tajine."""),
        tabel(["Je vergelijkt…", "Woord", "Voorbeeld"], [
            ["maat, leeftijd, hoeveelheid", "قد|qədd", "كبير قدي|kbīr qəddi"], ["soort, smaak, uiterlijk", "بحال|bḥāl", "زوين بحالو|zwīn bḥālu"]], [1, 2]),
        waarom("«قد» betekent eigenlijk *maat*. Je vraagt ook «قداش؟» (*hoeveel?*) en zegt «هاد الصباط قدي» (*deze schoen is mijn maat*). Kun je het meten, gebruik dan «قد». Kun je het alleen zien of proeven, gebruik dan «بحال».")),
    gram("Hoe meer, hoe meer: qədd ma",
        vb("""زيد الملحة قد ما بغيتي. | zīd l-məlḥa qədd ma bġīti. | Doe er zoveel zout bij als je wilt.
قد ما طاب اللحم، قد ما ولى رطب. | qədd ma ṭāb l-lḥəm, qədd ma wəlla rṭəb. | Hoe langer het vlees gaart, hoe zachter het wordt."""),
        waarom("Weer dat «ما» dat een werkwoord mogelijk maakt, net als in «قبل ما» en «بلا ما». Zet je de helft twee keer neer, dan krijg je *hoe … hoe …*: de ene maat groeit mee met de andere.")),
    gram("De meeste en de beste",
        tabel(["Nederlands", "Darija", "Bouw"], [
            ["de meeste mensen", "أغلبية الناس|ʾaġlabiyyət n-nās", "meerderheid + de groep"], ["de beste tajine", "أحسن طاجين|ʾaḥsən ṭājīn", "beste + woord zonder lidwoord"], ["wat ik het lekkerst vind", "كتر حاجة كاتعجبني|ktər ḥāja katʿjəbni", "het meeste ding dat…"]], [1]),
        waarom("Na «أحسن» komt een woord **zonder** lidwoord: *beste tajine*. Er is er toch maar één de beste, dus aanwijzen hoeft niet.")),
    gram("Gesprek: welke couscous is de beste?",
        vb("""الكسكسو ديال مي أحسن كسكسو ف العالم! | l-kəsksu dyāl mmi ʾaḥsən kəsksu f l-ʿālam! | De couscous van mijn moeder is de beste ter wereld!
كلشي كايقول هاكا. شنو السر ديالها؟ | kulši kayqūl hāka. šnu s-sirr dyālha? | Dat zegt iedereen. Wat is haar geheim?
كاتبخرو تلاتة د المرات، ماشي بحال الأغلبية. | katbəxxru tlāta d l-mərrāt, māši bḥāl l-ʾaġlabiyya. | Ze stoomt hem drie keer, anders dan de meesten.
والمرقة؟ | u l-mərqa? | En de saus?
سبعة د الخضاري، السمن وراس الحانوت. قد ما طابت، قد ما بنات. | səbʿa d l-xḍāri, s-smən u rās l-ḥānūt. qədd ma ṭābət, qədd ma bnāt. | Zeven groenten, smen en ras el hanout. Hoe langer hij pruttelt, hoe lekkerder.
يدها حلوة بصح! فوقاش نجي ندوق؟ | yəddha ḥluwa b-ṣəḥḥ! fuqāš nji ndūq? | Ze kookt echt heerlijk! Wanneer kom ik proeven?"""),
        letop("Couscous eet je op **vrijdag**. Je prijst de kok met «يدها حلوة» of «تبارك الله على يديك».")),
]
oef = [
    ("Woorden herkennen", [
        ko(KE, "لوز | amandelen\nبرقوق | pruimen\nخرقوم | kurkuma\nمرقة | saus\nسمن | gerijpte, zoute boter"),
        ko(KE, "مقلي | gebakken\nمشوي | gegrild\nمبخر | gestoomd\nوصفة | recept\nزعلوك | auberginesalade"),
        lu(KE, "يدها حلوة", "Wat bedoelt men?", ["Zij kookt heerlijk.", "Zij heeft suiker aan haar handen.", "Zij eet graag zoet."], "Letterlijk: *haar hand is zoet*."),
        mk(KE, "Waarin stoom je couscous?", ["الكسكاس", "الطنجية", "البسطيلة"], "De stoompan.", x="كسكاس"),
    ]),
    ("Zo als, de meeste, de beste", [
        iv(KE, "ولدي طويل ___ باه.", "Mijn zoon is zo lang als zijn vader.", ["قد", "كتر", "على"], "Maat: «قد».", x="قد"),
        iv(KE, "كول ___ بغيتي، كاين بزاف!", "Eet zoveel je wilt, er is genoeg!", ["قد ما", "بلا ما", "قبل ما"], "*Zoveel als*.", x="قد ما"),
        iv(KE, "هادي أحسن ___ كليتها ف حياتي.", "Dit is de beste bastilla die ik ooit gegeten heb.", ["بسطيلة", "البسطيلة", "بسطيلات"], "Na «أحسن»: zonder lidwoord.", x="بسطيلة"),
        mk(KE, "Wat betekent «أغلبية الناس كايبغيو الحلو»?", ["De meeste mensen houden van zoet.", "Alle mensen houden van zoet.", "Weinig mensen houden van zoet."], "«أغلبية»: meerderheid.", x="أغلبية"),
        mk(KE, "Welke zin past bij *hoe … hoe …*?", ["قد ما كاتزيد السكر، قد ما كاتولي حلوة", "كاتزيد السكر بحال الحلوة", "أغلبية السكر ف الحلوة"], "Twee keer «قد ما».", x="قد ما"),
        lu(KE, "كتر حاجة كاتعجبني هي الرفيسة", "Wat vindt deze persoon het lekkerst?", ["rfissa", "couscous", "bastilla"], "*ktər ḥāja katʿjəbni*."),
    ]),
    ("In de keuken", [
        od(KE, "Laat de tajine twee uur op zacht vuur staan.", "خلي الطاجين ساعتين على العافية مهيلة.", "«خلي»: laat.", ["خلي الطاجين على العافية مهيلة ساعتين."]),
        od(KE, "Doe er kurkuma en paprikapoeder bij.", "زيد الخرقوم والتحميرة.", "Gebiedend + twee dingen.", ["زيد التحميرة والخرقوم."]),
        lu(KE, "اللحم بالبرقوق واللوز، هادي ماكلة د العراسات", "Bij welke gelegenheid eet je dit?", ["op bruiloften", "elke dag", "in ramadan"], "*makla d l-ʿrāsāt*."),
    ]),
    ("Vertalen", [
        an(KE, "الحوت المشوي صحي كتر من المقلي.", "l-ḥūt l-məšwi ṣəḥḥi ktər mən l-məqli.", ["{gegrilde vis/geroosterde vis} is gezonder dan {gebakken/gebakken vis/gefrituurde/gefrituurde vis}", "de gegrilde vis is gezonder dan de {gebakken/gebakken vis/gefrituurde}"], "«كتر من»: meer dan.", x="مشوي"),
        an(KE, "ما كاينة حتى ماكلة بحال ماكلة الدار.", "ma kāyna ḥtta makla bḥāl maklət d-dār.", ["er is geen eten {zoals/als} {het eten van thuis/eten van thuis/thuis/het eten thuis}", "{niets/geen eten} gaat boven {eten van thuis/het eten van thuis/thuis eten}"], "«حتى» + naamwoord: geen enkel.", x="بحال"),
        na(KE, "Zij is even oud als ik. (gebruik *groot*)", "{/هي }كبيرة {قدي/بحالي}", "*kbīra qəddi*.", x="قد"),
        na(KE, "de beste tajine", "{/هادا }أحسن طاجين", "*ʾaḥsən ṭājīn*.", x="طاجين"),
        na(KE, "Geef me het recept. (tegen een vrouw)", "عطيني {الوصفة/لوصفة}", "*ʿṭīni l-wəṣfa*.", x="وصفة"),
    ]),
    ("Zelf spreken", [spreek(KE, "Prijs hardop drie Marokkaanse gerechten. Vergelijk ze (groter, zo lekker als, de beste), leg van één gerecht de bereiding uit en vertel wat de meeste mensen erbij doen en jij niet.",
        """البسطيلة حلوة ومالحة ف نفس الوقت. ما كاينش بحالها! | l-bəsṭīla ḥluwa u mālḥa f nəfs l-wəqt. ma kāynš bḥālha! | Bastilla is zoet en hartig tegelijk. Er is niets zoals dat!
أغلبية الناس كايديرو بزاف د الزيت، ولكن أنا كاندير غير شوية. | ʾaġlabiyyət n-nās kaydīru bəzzāf d z-zīt, walākin āna kandīr ġīr šwiyya. | De meeste mensen gebruiken veel olie, maar ik doe er maar weinig in.""",
        ["Ik gebruikte *qədd* en *bḥāl* goed.", "Ik gebruikte *ʾaḥsən* zonder lidwoord.", "Ik gebruikte *ʾaġlabiyya* of *ktər ḥāja*.", "Ik legde de bereiding in volgorde uit."],
        "Vraag een Marokkaan wie de beste couscous maakt. Er is maar één goed antwoord: zijn moeder.")]),
]
toets = [
    ko(KE, "تحميرة | paprikapoeder\nحامض مصير | ingelegde citroen\nشهيوات | lekkernijen\nراس الحانوت | kruidenmengsel\nعلى العافية مهيلة | op zacht vuur"),
    mk(KE, "Wanneer kies je «قد» en niet «بحال»?", ["bij een maat of hoeveelheid", "bij een smaak", "bij een kleur"], "«قد»: maat.", x="قد"),
    mk(KE, "Welke is goed?", ["أحسن رفيسة", "أحسن الرفيسة", "الأحسن رفيسة"], "Geen lidwoord.", x="رفيسة"),
    mk(KE, "Uit welke stad komt de «طنجية»?", ["Marrakech", "Tanger", "Fes"], "De naam lijkt op Tanger, maar ze is van Marrakech.", x="طنجية"),
    mk(KE, "Wat betekent «عاون قد ما تقدر»?", ["Help zoveel je kunt.", "Help als je kunt.", "Je kunt niet helpen."], "«قد ما»: zoveel als.", x="قد ما"),
    lu(KE, "كانطيبو بالحامض المصير والزيتون", "Wat gaat erin?", ["ingelegde citroen en olijven", "pruimen en amandelen", "olijven en amandelen"], "*l-ḥāməḍ l-mṣəyyər u z-zītūn*."),
    lu(KE, "هاد الكسرونة قد هديك", "Wat hoor je?", ["Deze pan is even groot als die.", "Deze pan is groter dan die.", "Deze pan is van haar."], "*qədd hadīk*."),
    iv(KE, "___ الناس كاياكلو الكسكسو نهار الجمعة.", "De meeste mensen eten op vrijdag couscous.", ["أغلبية", "كتر", "أحسن"], "Meerderheid.", x="أغلبية"),
    iv(KE, "الصباط ماشي ___، صغير عليا.", "De schoenen zijn niet mijn maat, ze zijn me te klein.", ["قدي", "بحالي", "ديالي"], "*Mijn maat*.", x="قد"),
    od(KE, "Hoe meer je hem kent, hoe meer je hem waardeert.", "قد ما كاتعرفو، قد ما كايعجبك.", "Twee keer «قد ما»."),
    an(KE, "مرق الكسكسو بشوية بشوية.", "mərrəq l-kəsksu b-šwiyya b-šwiyya.", ["giet {de saus/saus/de jus} {beetje bij beetje/langzaam/stap voor stap/rustig} over de couscous", "giet {beetje bij beetje/langzaam/rustig} {de saus/saus} over de couscous"], "Van «مرقة»: saus.", x="كانمرق"),
    na(KE, "De meeste mensen drinken thee.", "{أغلبية/أغلب} الناس كايشربو {أتاي/اتاي}", "*ʾaġlabiyyət n-nās kayšərbu ʾatāy*.", x="أغلبية"),
    na(KE, "Hij is zo groot als mijn broer.", "{/هو }{كبير/طويل} قد خويا", "*kbīr qədd xūya*.", x="قد"),
]
les(2, 7, "L77", "De Marokkaanse keuken", "Gerechten prijzen en vergelijken", ["gerechten en hun bereiding bespreken.", "zeggen dat iets *even … als* iets anders is.", "*de meeste, de beste* en *hoe … hoe …* gebruiken."], wd, gr, oef, toets)

# ───────────────────────────── L78 ─────────────────────────────
wd = woorden(2, 7, "L78", """
بدوي | bədwi | plattelander;landelijk | bijvoeglijk naamwoord
مديني | mdīni | stadsmens;stads | bijvoeglijk naamwoord
قل | qəll | minder | bijwoord
كتر وكتر | ktər u ktər | steeds meer | uitdrukking | | كثر وكثر
مواصلات | muwāṣalāt | openbaar vervoer | zelfstandig naamwoord (meervoud)
هدوء | hudūʾ | rust, stilte | zelfstandig naamwoord | | هدو
بقرة | bəgra | koe | zelfstandig naamwoord | | بگرة
معزة | məʿza | geit | zelfstandig naamwoord
حصادة | ḥṣāda | oogst | zelfstandig naamwoord
زرع | zrəʿ | graan | zelfstandig naamwoord
كانزرع | kanzrəʿ | ik zaai, ik plant | werkwoord
تراكتور | trāktūr | tractor | zelfstandig naamwoord | Uit het Frans.
غيس | ġīs | modder | zelfstandig naamwoord
جفاف | jafāf | droogte | zelfstandig naamwoord
غلا | ġla | de hoge prijzen | zelfstandig naamwoord
بطالة | biṭāla | werkloosheid | zelfstandig naamwoord
مرافق | marāfiq | voorzieningen | zelfstandig naamwoord (meervoud)
بحال بحال | bḥāl bḥāl | precies hetzelfde | uitdrukking
من جهة | mən jiha | aan de ene kant | uitdrukking
ومن جهة أخرى | u mən jiha uxra | en aan de andere kant | uitdrukking
كانرتاح كتر | kanrtāḥ ktər | ik voel me er prettiger | uitdrukking
فرق كبير | fərq kbīr | een groot verschil | uitdrukking
""")
gr = [
    gram("Meer en minder: ktər en qəll",
        vb("""ف البادية كاين الهدوء كتر من المدينة. | f l-bādya kāyn l-hudūʾ ktər mən l-mdīna. | Op het platteland is er meer rust dan in de stad.
الناس كايخلصو ف الكرا قل من هنا. | n-nās kayxəlləṣu f l-kra qəll mən hna. | De mensen betalen er minder huur dan hier."""),
        tabel(["Je vergelijkt…", "Darija", "Nederlands"], [
            ["een ding", "كتر د الخدمة|ktər d l-xədma", "meer werk"], ["een ding", "قل د الناس|qəll d n-nās", "minder mensen"], ["een handeling", "كانمشي كتر|kanmši ktər", "ik loop meer"], ["steeds", "كتر وكتر|ktər u ktər", "steeds meer"]], [1]),
        waarom("«كتر» en «قل» staan **achter** een werkwoord (*ik loop meer*) en met «د» **voor** een ding (*meer van werk*). Dat «د» kende je al van «بزاف د» en «شوية د»: elke hoeveelheid hangt met «د» aan haar ding.")),
    gram("Lange vergelijkingen",
        vb("""العيشة ف المدينة أصعب ملي تكون ما عندكش الخدمة. | l-ʿīša f l-mdīna ʾaṣʿəb məlli tkūn ma ʿəndəkš l-xədma. | Het leven in de stad is moeilijker als je geen werk hebt.
كانرتاح هنا كتر من فين كنت ساكن. | kanrtāḥ hna ktər mən fīn kunt sākən. | Ik voel me hier prettiger dan waar ik woonde."""),
        tekst("Na «من» mag ook een halve zin komen: *dan **waar ik woonde***."),
        waarom("Veel woorden hebben een korte vergelijkende vorm (*kbər, ṣġər, ṣʿəb*), maar bij twijfel is «كتر» altijd goed: «صعيب كتر». Beter een lange vorm die klopt dan een korte die je moet gokken.")),
    gram("Twee kanten laten zien",
        vb("""من جهة، المدينة فيها المرافق. ومن جهة أخرى، فيها الزحام والغلا. | mən jiha, l-mdīna fīha l-marāfiq. u mən jiha uxra, fīha z-zḥām u l-ġla. | Aan de ene kant heeft de stad voorzieningen. Aan de andere kant is er drukte en is het duur."""),
        waarom("Wie twee kanten noemt, klinkt eerlijk en is moeilijk tegen te spreken. Het is ook een handige truc bij een examen: je hebt meteen twee dingen om over te praten."),
        letop("«بدوي» kan een compliment zijn (*echt, van het land*) of een belediging (*boers*). Over eten is het altijd lof: «الدجاج البلدي».")),
    gram("Gesprek: stadsmus en veldmuis",
        vb("""كيفاش كاتعيش ف داك الصداع؟ | kīfāš katʿīš f dāk ṣ-ṣdāʿ? | Hoe kun je in die herrie leven?
والفت! ف الدوار ما كاين والو من بعد المغرب. | wālft! f d-duwwār ma kāyn wālu mən bəʿd l-məġrib. | Ik ben het gewend! In het dorp is er niks te doen na zonsondergang.
كاينين النجوم! والحليب من البقرة نيشان. | kāynīn n-njūm! u l-ḥlīb mən l-bəgra nīšān. | Er zijn sterren! En melk rechtstreeks van de koe.
وإلا مرضتي؟ السبيطار بعيد بساعتين. | u īla mrəḍti? s-sbīṭār bʿīd b-sāʿtayn. | En als je ziek wordt? Het ziekenhuis is twee uur rijden.
عندك الحق ف هادي. ولكن الناس عندنا كايعاونو بعضياتهم كتر. | ʿəndək l-ḥəqq f hadi. walākin n-nās ʿəndna kayʿāwnu bəʿḍiyyāthum ktər. | Daar heb je gelijk in. Maar bij ons helpen de mensen elkaar meer.
إيوا، خلينا نتبادلو سيمانة! | īwa, xəllīna ntbādlu sīmāna! | Nou, laten we een week ruilen!"""),
        letop("«بعيد بساعتين»: *twee uur ver*. Afstand in tijd geef je met «ب».")),
]
oef = [
    ("Woorden herkennen", [
        ko(PL, "بقرة | koe\nمعزة | geit\nزرع | graan\nغيس | modder\nجفاف | droogte"),
        ko(PL, "مواصلات | openbaar vervoer\nهدوء | rust, stilte\nبطالة | werkloosheid\nغلا | de hoge prijzen\nمرافق | voorzieningen"),
        lu(PL, "بحال بحال", "Wat betekent dit?", ["precies hetzelfde", "heel anders", "steeds meer"], "Twee keer «بحال»."),
        mk(PL, "Wat doet een boer in de herfst?", ["كايزرع", "كايشطح", "كايوقع"], "Hij zaait.", x="كانزرع"),
    ]),
    ("Meer of minder", [
        iv(PL, "ف القرية كاينين الناس ___ من المدينة.", "In het dorp zijn er minder mensen dan in de stad.", ["قل", "كتر", "قد"], "Minder: «قل».", x="قل"),
        iv(PL, "دابا كانخدم ___ من شحال هادي.", "Ik werk nu meer dan vroeger.", ["كتر", "قل", "قد"], "Meer, achter het werkwoord.", x="كتر وكتر"),
        iv(PL, "بغيت شوية ___ الهدوء.", "Ik wil een beetje rust.", ["د", "من", "ف"], "Hoeveelheid + «د».", x="هدوء"),
        mk(PL, "Hoe zeg je \"minder drukte\"?", ["قل د الزحام", "قل الزحام د", "الزحام قل د"], "Met «د».", x="قل"),
        mk(PL, "Waarmee laat je twee kanten zien?", ["من جهة… ومن جهة أخرى", "بحال بحال", "كتر وكتر"], "Aan de ene en de andere kant.", x="من جهة"),
        lu(PL, "الما ولا قليل كتر وكتر", "Wat gebeurt er?", ["Er is steeds minder water.", "Er is steeds meer water.", "Het water is op."], "*qlīl ktər u ktər*: steeds schaarser."),
    ]),
    ("Zinnen bouwen", [
        od(PL, "De huren in de stad zijn duurder dan op het platteland.", "الكرا ف المدينة غالي كتر من البادية.", "«غالي كتر من»."),
        od(PL, "Mijn grootouders woonden in een dorp zonder elektriciteit.", "جدي وجداتي كانو ساكنين ف دوار بلا ضو.", "«بلا» + ding.", ["جداتي وجدي كانو ساكنين ف دوار بلا ضو."]),
        lu(PL, "هاد العام الحصادة قليلة على ود الجفاف", "Waarom is de oogst klein?", ["door de droogte", "door de regen", "door de prijzen"], "*ʿla wədd j-jafāf*: vanwege."),
    ]),
    ("Vertalen", [
        an(PL, "ولاد المدينة ما كايعرفوش منين كايجي الحليب!", "wlād l-mdīna ma kayʿərfūš mnīn kayji l-ḥlīb!", ["{stadskinderen/kinderen uit de stad/de kinderen uit de stad/kinderen van de stad} weten niet waar {de melk/melk} vandaan komt", "{stadskinderen/kinderen uit de stad} weten niet waar melk vandaan komt"], "«منين»: waarvandaan.", x="مديني"),
        an(PL, "من جهة رخيص، ومن جهة أخرى بعيد.", "mən jiha rxīṣ, u mən jiha uxra bʿīd.", ["aan de ene kant {is het /}goedkoop{,/} {en /maar /}aan de andere kant {is het /}ver{/ weg}"], "Twee kanten.", x="ومن جهة أخرى"),
        na(PL, "Hier is minder werk.", "هنا {كاينة/كاين} قل {د/ديال} الخدمة", "*hna kāyna qəll d l-xədma*.", x="قل"),
        na(PL, "Er is een groot verschil.", "كاين {/واحد ال}فرق كبير", "*kāyn fərq kbīr*.", x="فرق كبير"),
        na(PL, "Ik houd meer van het platteland.", "{/أنا }كانبغي البادية كتر", "*kanbġi l-bādya ktər*.", x="بادية"),
    ]),
    ("Zelf spreken", [spreek(PL, "Vergelijk hardop twee plekken die je goed kent, bijvoorbeeld je eigen stad en een dorp in Marokko: werk, rust, vervoer, prijzen, mensen. Eindig met waar jij zou willen wonen en waarom.",
        """المواصلات ف مدينتي مزيانين، ولكن الدوار فيه الهوا نقي كتر. | l-muwāṣalāt f mdīnti məzyānīn, walākin d-duwwār fīh l-hwa nqi ktər. | Het openbaar vervoer in mijn stad is goed, maar in het dorp is de lucht schoner.
كون كان عليا، نسكن ف البادية ونخدم من الدار. | kūn kān ʿliya, nəskun f l-bādya u nəxdəm mən d-dār. | Als het aan mij lag, zou ik op het platteland wonen en thuis werken.""",
        ["Ik vergeleek op minstens vijf punten.", "Ik gebruikte *ktər* en *qəll*.", "Ik gebruikte *mən jiha… u mən jiha uxra*.", "Ik eindigde met een wens met *kūn*."],
        "Laat iemand anders de tegenpartij spelen. Wie overtuigt wie?")]),
]
toets = [
    ko(PL, "بدوي | plattelander\nمديني | stadsmens\nتراكتور | tractor\nحصادة | oogst\nفرق كبير | een groot verschil"),
    mk(PL, "Waar staat «كتر» bij een werkwoord?", ["achter het werkwoord", "voor het werkwoord", "aan het begin van de zin"], "«كانمشي كتر».", x="كتر وكتر"),
    mk(PL, "Welke is goed?", ["كتر د المرافق", "كتر المرافق د", "كتر ف المرافق"], "Hoeveelheid + «د».", x="مرافق"),
    mk(PL, "Wat betekent «بعيد بنص ساعة»?", ["een half uur ver", "over een half uur", "sinds een half uur"], "Afstand in tijd met «ب»."),
    mk(PL, "«جوج ديور بحال بحال». Hoe zijn de huizen?", ["precies hetzelfde", "heel verschillend", "even duur en even oud"], "*bḥāl bḥāl*.", x="بحال بحال"),
    lu(PL, "الشباب كايمشيو للمدن حيت ما كايناش الخدمة", "Waarom trekken jongeren naar de stad?", ["Er is geen werk.", "Er is geen water.", "Er is geen school."], "*ma kāynāš l-xədma*."),
    lu(PL, "طاحت الشتا والطريق ولات كلها غيس", "Hoe is de weg nu?", ["vol modder", "afgesloten", "schoon"], "*ġīs*: modder."),
    iv(PL, "العيشة ولات غالية ___.", "Het leven wordt steeds duurder.", ["كتر وكتر", "بحال بحال", "قل د"], "Steeds meer.", x="كتر وكتر"),
    iv(PL, "عندهم خمسة د ___ وكايبيعو الحليب.", "Ze hebben vijf koeien en verkopen melk.", ["البقرات", "الزرع", "التراكتور"], "Meervoud van «بقرة»: *bəgrāt*.", x="بقرة"),
    od(PL, "Ik slaap hier beter dan waar ik woonde.", "كاننعس هنا أحسن من فين كنت ساكن.", "Na «من» een halve zin.", ["كاننعس أحسن هنا من فين كنت ساكن."]),
    an(PL, "كون كانت المواصلات، كاع ما نمشيو من الدوار.", "kūn kānət l-muwāṣalāt, gāʿ ma nmšīw mən d-duwwār.", ["als er {openbaar vervoer/vervoer} was{,/} zouden {we/wij} {helemaal niet/nooit/echt niet} uit het dorp {weggaan/vertrekken}", "als er {openbaar vervoer/vervoer} was{,/} gingen {we/wij} {helemaal niet/nooit} uit het dorp weg"], "«كاع ما»: helemaal niet.", x="مواصلات"),
    na(PL, "De stad is duurder.", "المدينة {غالية كتر/أغلى/غلى}", "*l-mdīna ġālya ktər*.", x="غلا"),
    na(PL, "Op het platteland is er meer rust.", "ف البادية كاين الهدوء كتر", "*f l-bādya kāyn l-hudūʾ ktər*.", x="هدوء"),
]
les(2, 7, "L78", "Stad en platteland", "Twee manieren van leven vergelijken", ["twee plekken uitgebreid vergelijken.", "*meer, minder* en *steeds meer* gebruiken.", "twee kanten van een zaak laten zien."], wd, gr, oef, toets)

# ───────────────────────────── L79 ─────────────────────────────
wd = woorden(2, 7, "L79", """
هواية | hiwāya | hobby | zelfstandig naamwoord
تيران | tirān | sportveld | zelfstandig naamwoord | Uit het Frans (*terrain*).
حكم | ḥakam | scheidsrechter | zelfstandig naamwoord
لاعب | lāʿib | speler | zelfstandig naamwoord
مدرب | mudərrib | trainer | zelfstandig naamwoord
مشجعين | mušəjjiʿīn | supporters | zelfstandig naamwoord (meervoud)
بيت د الماتش | bīt d l-mātš | doelpunt | uitdrukking | | هدف
ماركا | mārka | hij scoorde | werkwoord | Uit het Frans (*marquer*).
تعادلنا | tʿādəlna | we speelden gelijk | werkwoord
خسارة | xsāra | verlies;wat jammer | zelfstandig naamwoord
كاس العالم | kās l-ʿālam | het wereldkampioenschap | uitdrukking
كانتريني | kantrini | ik train | werkwoord | Uit het Frans (*s'entraîner*).
لاصال | la-ṣāl | de sportschool | zelfstandig naamwoord | Uit het Frans (*la salle*).
كانعوم | kanʿūm | ik zwem | werkwoord
كانتسابق | kantsābəq | ik doe een wedstrijdje | werkwoord
كانصيد | kanṣīd | ik vis, ik jaag | werkwoord
كارطة | karṭa | kaartspel | zelfstandig naamwoord
كانرسم | kanrsəm | ik teken | werkwoord
كانجمع | kanjməʿ | ik verzamel, ik ruim op | werkwoord
وقت الفراغ | wəqt l-farāġ | vrije tijd | uitdrukking
رجع كايلعب | rjəʿ kayləʿb | hij speelt weer | uitdrukking
كانشجع | kanšəjjəʿ | ik moedig aan, ik ben supporter van | werkwoord
""")
gr = [
    gram("Beginnen, blijven, worden: twee werkwoorden samen",
        vb("""بديت كانتريني ف يناير. | bdīt kantrini f yannāyər. | Ik begon in januari te trainen.
بقينا كانلعبو حتى ظلام الحال. | bqīna kanləʿbu ḥtta ḍlām l-ḥāl. | We bleven spelen tot het donker werd.
وليت كانجري كل صباح. | wəllīt kanjri kul ṣbāḥ. | Ik ben elke ochtend gaan hardlopen."""),
        tabel(["Werkwoord 1", "+ ka-vorm", "Betekenis"], [
            ["بدا|bda", "بدا كايعوم|bda kayʿūm", "hij begon te zwemmen"], ["بقا|bqa", "بقا كايعوم|bqa kayʿūm", "hij bleef zwemmen"], ["ولى|wəlla", "ولى كايعوم|wəlla kayʿūm", "hij is gaan zwemmen (nieuw)"], ["رجع|rjəʿ", "رجع كايعوم|rjəʿ kayʿūm", "hij zwemt weer"], ["حبس|ḥbəs", "ما بقاش كايعوم|ma bqāš kayʿūm", "hij zwemt niet meer"]], [0, 1]),
        waarom("Het eerste werkwoord zegt **in welke fase** de handeling zit, het tweede wat er gebeurt. Omdat de handeling loopt of herhaald wordt, staat het tweede in de *ka-*vorm. Zo heb je met vijf kleine werkwoorden de hele levensloop van een hobby.")),
    gram("Beide werkwoorden dezelfde persoon",
        vb("""بداو كايغنيو. | bdāw kayġənniw. | Ze begonnen te zingen.
واش مازال ما وليتي كاتفهم؟ | wāš māzāl ma wəllīti katfhəm? | Begin je het nog steeds niet te begrijpen?"""),
        tekst("In de toekomst wordt alles kaal: «غادي نبدا نتريني» (*ik ga beginnen met trainen*)."),
        waarom("Het Darija heeft geen *te*. In het Nederlands zegt *te trainen* niet wie er traint. In het Darija kan dat niet: elk werkwoord heeft zijn eigen persoon. *Ik begon ik-train.*")),
    gram("Praten over een wedstrijd",
        vb("""شحال ف الماتش؟ — جوج لواحد. | šḥāl f l-mātš? — jūj l-wāḥəd. | Wat is de stand? — Twee-één.
ربحنا ف الدقيقة اللخرة! | rbəḥna f d-dqīqa l-lxra! | We wonnen in de laatste minuut!
خسارة! الحكم ما شافش. | xsāra! l-ḥakam ma šāfš. | Wat jammer! De scheidsrechter zag het niet."""),
        waarom("«خسارة» is letterlijk *verlies*, maar iedereen gebruikt het voor *wat zonde*: een gemiste trein, een gevallen taart. Eén woord uit het stadion dat de hele week van pas komt.")),
    gram("Gesprek: de halve finale",
        vb("""شفتي الماتش البارح؟ | šəfti l-mātš l-bārəḥ? | Heb je de wedstrijd gisteren gezien?
إييه! ملي ماركا اللاعب، بدينا كانغوتو كاملين! | iyyeh! məlli mārka l-lāʿib, bdīna kanġəwwtu kāmlīn! | Ja! Toen die speler scoorde, begonnen we allemaal te schreeuwen!
أنا نعست بين الشوطين… | āna nʿəst bīn š-šūṭayn… | Ik viel in slaap in de rust…
ما يمكنش! بقا الجمهور كايغني حتى الصباح. | ma yəmkənš! bqa l-jumhūr kayġənni ḥtta ṣ-ṣbāḥ. | Dat kan niet! Het publiek bleef tot de ochtend zingen.
من نهار تزاد ولدي، وليت كاننعس مع الدجاج. | mən nhār tzād wəldi, wəllīt kannʿəs mʿa d-djāj. | Sinds mijn zoon geboren is, ga ik met de kippen op stok.
خسارة! المرة الجاية نشوفوه ف القهوة. | xsāra! l-mərra j-jāya nšūfūh f l-qəhwa. | Zonde! De volgende keer kijken we in het café."""),
        letop("Bij een belangrijke wedstrijd is het hele café vol en de straat leeg. Wil je Darija leren? Ga daar zitten.")),
]
oef = [
    ("Woorden herkennen", [
        ko(SP, "هواية | hobby\nتيران | sportveld\nحكم | scheidsrechter\nلاعب | speler\nجمهور | publiek"),
        ko(SP, "كانعوم | ik zwem\nكانرسم | ik teken\nكانصيد | ik vis\nكانتريني | ik train\nكانشجع | ik moedig aan"),
        lu(SP, "خسارة!", "Wat voelt deze persoon?", ["spijt: wat jammer", "blijdschap", "angst"], "*Wat zonde!*"),
        mk(SP, "Waar train je met gewichten?", ["لاصال", "التيران", "البحر"], "De sportschool.", x="لاصال"),
    ]),
    ("De fase van een hobby", [
        iv(SP, "___ كانتعلم العوم ملي كان عندي ست سنين.", "Ik begon te leren zwemmen toen ik zes was.", ["بديت", "بقيت", "رجعت"], "Beginnen.", x="كانعوم"),
        iv(SP, "بقاو ___ حتى نص الليل.", "Ze bleven kaarten tot middernacht.", ["كايلعبو", "لعبو", "يلعبو"], "Na «بقى»: *ka-*.", x="كارطة"),
        iv(SP, "من بعد المرض، ___ كايجري.", "Na zijn ziekte loopt hij weer hard.", ["رجع", "بقا", "حبس"], "Weer: «رجع».", x="رجع كايلعب"),
        mk(SP, "Wat betekent «ولات كاترسم مزيان»?", ["Ze is goed gaan tekenen.", "Ze tekent niet meer.", "Ze tekende vroeger goed."], "«ولى»: worden, iets nieuws.", x="كانرسم"),
        mk(SP, "Hoe zeg je \"ik zwem niet meer\"?", ["ما بقيتش كانعوم", "ما بديتش كانعوم", "ما رجعتش كانعوم"], "«ما بقاش»: niet meer.", x="كانعوم"),
        vh(SP, "Vervoeg in het heden: «عام» (zwemmen)", "am", "ana nti huma", "*kanʿūm, katʿūmi, kayʿūmu*."),
    ]),
    ("De wedstrijd", [
        od(SP, "Het publiek begon te zingen toen ze scoorden.", "الجمهور بدا كايغني ملي ماركاو.", "«بدا» + *ka-*.", ["ملي ماركاو، الجمهور بدا كايغني."]),
        od(SP, "We speelden gelijk, niemand won.", "تعادلنا، حتى واحد ما ربح.", "«حتى واحد ما».", ["حتى واحد ما ربح تعادلنا،"]),
        lu(SP, "ربحو تلاتة لزيرو", "Wat was de uitslag?", ["3-0", "3-2", "0-3"], "*tlāta l-zīru*."),
    ]),
    ("Vertalen", [
        an(SP, "ف وقت الفراغ كانجمع التصاور القدام.", "f wəqt l-farāġ kanjməʿ t-tṣāwər l-qdām.", ["in mijn vrije tijd verzamel ik oude foto's", "ik verzamel in mijn vrije tijd oude foto's", "ik verzamel oude foto's in mijn vrije tijd"], "«كانجمع»: verzamelen.", x="كانجمع"),
        an(SP, "المدرب بقا كايغوت طول الماتش.", "l-mudərrib bqa kayġəwwət ṭūl l-mātš.", ["de trainer bleef de hele wedstrijd {schreeuwen/roepen}", "de trainer schreeuwde de hele wedstrijd{/ door}"], "«طول»: de hele.", x="مدرب"),
        na(SP, "Ik begon te lachen.", "{/أنا }بديت {كانضحك/نضحك}", "*bdīt kanḍḥək*.", x="كانضحك"),
        na(SP, "Wat is je hobby? (tegen een man)", "{شنو/شنو هي/آش هي} {الهواية ديالك/هوايتك}", "*šnu hiya l-hiwāya dyālək?*", x="هواية"),
        na(SP, "Wij wonnen.", "{/حنا }ربحنا", "*rbəḥna*.", x="ربحنا"),
    ]),
    ("Zelf spreken", [spreek(SP, "Vertel hardop de levensloop van een hobby of sport: wanneer begon je, hoelang bleef je het doen, stopte je, en begon je weer? Doe daarna een minuut verslag van een (verzonnen) wedstrijd.",
        """بديت كانلعب الكورة ف الدرب، ومن بعد وليت كانتريني مع فريق. | bdīt kanləʿb l-kūra f d-dərb, u mən bəʿd wəllīt kantrini mʿa farīq. | Ik begon in de straat te voetballen en ging later bij een club trainen.
دابا اللاعب خدا الكورة… داز على الأول… وماركا! | dāba l-lāʿib xda l-kūra… dāz ʿla l-ʾuwwəl… u mārka! | Nu heeft de speler de bal… hij gaat langs de eerste… en scoort!""",
        ["Ik gebruikte *bda, bqa* en *wəlla* met een *ka-*vorm.", "Beide werkwoorden hadden dezelfde persoon.", "Ik gebruikte *ma bqītš* of *rjəʿt*.", "Mijn verslag had een begin en een eindstand."],
        "Zet het geluid van een voetbalwedstrijd uit en doe zelf het commentaar.")]),
]
toets = [
    ko(SP, "وقت الفراغ | vrije tijd\nكاس العالم | het wereldkampioenschap\nمدرب | trainer\nتعادلنا | we speelden gelijk\nكارطة | kaartspel"),
    mk(SP, "Welke vorm krijgt het tweede werkwoord na «بدا» in het verleden?", ["de *ka-*vorm", "de verleden tijd", "*ġādi*"], "«بديت كانتريني».", x="كانتريني"),
    mk(SP, "Wat betekent «بقا كايشوف فيا»?", ["Hij bleef naar me kijken.", "Hij begon naar me te kijken.", "Hij kijkt niet meer naar me."], "«بقى»: blijven."),
    mk(SP, "Wat betekent «رجعو كايهضرو»?", ["Ze praten weer met elkaar.", "Ze kwamen praten.", "Ze praten niet meer."], "«رجع» + *ka-*: weer.", x="رجع كايلعب"),
    mk(SP, "De stand is 2-2. Wat zeg je?", ["تعادلنا", "ربحنا", "خسرنا"], "Gelijkspel.", x="تعادلنا"),
    lu(SP, "الحكم بدا الماتش معطل حيت صبات الشتا", "Waarom begon de wedstrijd laat?", ["door de regen", "door het publiek", "door de scheidsrechter"], "*ḥīt ṣəbbāt š-šta*."),
    lu(SP, "ولات كاتمشي للاصال كل نهار", "Wat is er veranderd?", ["Ze gaat nu elke dag naar de sportschool.", "Ze gaat niet meer naar de sportschool.", "Ze werkt in de sportschool."], "*wəllāt*: nieuwe gewoonte."),
    iv(SP, "بدات الدرية ___.", "Het meisje begon te huilen.", ["كاتبكي", "بكات", "كايبكي"], "Zij + *ka-*."),
    iv(SP, "غادي نبدا ___ العام الجاي.", "Ik ga volgend jaar beginnen met trainen.", ["نتريني", "تريني", "يتريني"], "Toekomst: alles kaal, ik.", x="كانتريني"),
    vt(SP, "Zet «خسر» (verliezen) in de verleden tijd:", "khser", "ana huma hna", "*xsərt, xəsru, xsərna*."),
    od(SP, "Mijn vader ging elke zondag vissen.", "با كان كايصيد الحوت كل نهار الحد.", "Gewoonte van vroeger.", ["با كان كل نهار الحد كايصيد الحوت.", "كل نهار الحد با كان كايصيد الحوت."]),
    an(SP, "بقينا كانضحكو حتى بكينا.", "bqīna kanḍəḥku ḥtta bkīna.", ["{we/wij} bleven lachen tot {we/wij} {huilden/moesten huilen/ervan huilden}", "{we/wij} lachten tot {we/wij} {huilden/moesten huilen/ervan huilden}"], "«حتى» + verleden.", x="كانضحك"),
    na(SP, "Zij begonnen te spelen.", "{/هوما }بداو {كايلعبو/يلعبو}", "*bdāw kayləʿbu*.", x="كانلعبو"),
]
les(2, 7, "L79", "Sport en vrije tijd", "Beginnen, blijven en worden", ["over hobby's en wedstrijden praten.", "zeggen dat je iets begint, blijft doen of weer doet.", "kort verslag doen van een wedstrijd."], wd, gr, oef, toets)

# ───────────────────────────── L80 ─────────────────────────────
wd = woorden(2, 7, "L80", """
أغنية | uġniya | liedje | zelfstandig naamwoord | | غنية
كانغني | kanġənni | ik zing | werkwoord
مغني | muġənni | zanger | zelfstandig naamwoord | Vrouw: «مغنية» (*muġənniya*).
الشعبي | š-šəʿbi | chaabi, volksmuziek | zelfstandig naamwoord
الراي | r-rāy | raï | zelfstandig naamwoord
گناوة | gnāwa | gnawamuziek | zelfstandig naamwoord | | كناوة
مهرجان | mahrajān | festival | zelfstandig naamwoord
كلمات | kalimāt | tekst (van een lied) | zelfstandig naamwoord (meervoud)
بندير | bəndīr | handtrommel | zelfstandig naamwoord
ممثل | mumattil | acteur | zelfstandig naamwoord
بطل | baṭal | held, hoofdpersoon | zelfstandig naamwoord
نهاية | nihāya | einde | zelfstandig naamwoord
حلقة | ḥalqa | aflevering | zelfstandig naamwoord
مسرحية | məsrəḥiyya | toneelstuk | zelfstandig naamwoord
كوميديا | kumidya | komedie | zelfstandig naamwoord
نكتة | nukta | mop, grap | zelfstandig naamwoord
كايدور على | kaydūr ʿla | gaat over (film, boek) | uitdrukking | | كايهضر على
كايستاهل | kaystāhəl | is het waard, verdient het | werkwoord
ما فيه ما يتشاف | ma fīh ma ytšāf | er is niks aan (om te zien) | uitdrukking
بالضحك | b ḍ-ḍəḥk | voor de grap | uitdrukking
كانقلد | kanqəlləd | ik doe na, ik imiteer | werkwoord
مشهور | məšhūr | beroemd | bijvoeglijk naamwoord
""")
gr = [
    gram("Iets voorop zetten voor nadruk",
        vb("""هاد الفيلم، شفتو تلاتة د المرات. | had l-film, šəftu tlāta d l-mərrāt. | Die film heb ik drie keer gezien.
النكات، ما كانعقلش عليهم. | n-nukat, ma kanʿqəlš ʿlīhum. | Moppen, die onthoud ik niet."""),
        tabel(["Gewoon", "Met nadruk"], [
            ["شفت هاد الفيلم|šəft had l-film", "هاد الفيلم، شفتو|had l-film, šəftu"], ["كانعرف ديك المغنية|kanʿrəf dīk l-muġənniya", "ديك المغنية، كانعرفها|dīk l-muġənniya, kanʿrəfha"], ["عجبني الصوت ديالو|ʿjəbni ṣ-ṣūt dyālu", "هو، عجبني الصوت ديالو|huwa, ʿjəbni ṣ-ṣūt dyālu"]], [0, 1]),
        waarom("Wat je vooropzet, krijgt het licht. Maar op zijn oude plek valt een gat, en dat vul je met een klein *hem, haar, hen*. Je kent het van «اللي»: *de film die ik hem zag*. Het Nederlands doet het ook: *die film, **die** heb ik gezien*.")),
    gram("Navertellen: tegenwoordige tijd",
        vb("""الفيلم كايدور على واحد الراجل كايخسر الذاكرة. | l-film kaydūr ʿla wāḥəd r-rājəl kayxsər d-dākira. | De film gaat over een man die zijn geheugen verliest.
ف النهاية، كايعرف بلي البطل هو خوه. | f n-nihāya, kayʿrəf bəlli l-baṭal huwa xūh. | Aan het eind ontdekt hij dat de held zijn broer is."""),
        waarom("Wat je zelf meemaakte, vertel je in de verleden tijd. Een film speelt zich elke keer opnieuw af, dus vertel je hem in de *ka-*vorm. In het Nederlands doe je dat ook."),
        letop("Verklap niet alles! «ما غاديش نقول ليك النهاية» (*ik ga je het einde niet vertellen*).")),
    gram("Aanraden of afraden",
        tabel(["Oordeel", "Darija", "Nederlands"], [
            ["zeer goed", "كايستاهل، خاصك تشوفو|kaystāhəl, xəṣṣək tšūfu", "de moeite waard, je moet hem zien"], ["gaat wel", "ماشي خايب|māši xāyb", "niet slecht"], ["slecht", "ما فيه ما يتشاف|ma fīh ma ytšāf", "niks aan"], ["te lang", "طويل على والو|ṭwīl ʿla wālu", "lang om niets"]], [1]),
        waarom("«ما فيه ما…» is een patroon: *er is niets in om te…* Met «ما يتشاف» (zien), «ما يتسمع» (horen), «ما يتقال» (zeggen). De *t-* uit les 56 maakt er *gezien worden* van.")),
    gram("Gesprek: wat kijken we vanavond?",
        vb("""هاد المسلسل، شفتيه؟ | had l-musalsal, šəftīh? | Deze serie, heb je die gezien?
غير الحلقة اللولة. على شنو كايدور؟ | ġīr l-ḥalqa l-luwwla. ʿla šnu kaydūr? | Alleen de eerste aflevering. Waar gaat hij over?
على واحد العائلة كاتورث فندق قديم. الممثلين زوينين! | ʿla wāḥəd l-ʿāʾila katwərt fundəq qdīm. l-mumattilīn zwīnīn! | Over een familie die een oud hotel erft. De acteurs zijn goed!
الدراما، كاتجيب ليا النعاس. ما كاينش شي كوميديا؟ | d-drāma, katjīb liya n-nʿās. ma kāynš ši kumidya? | Van drama val ik in slaap. Is er geen komedie?
كاينة وحدة، ولكن ما فيها ما يتشاف. | kāyna wəḥda, walākin ma fīha ma ytšāf. | Er is er een, maar daar is niks aan.
صافي، عاود ليا نتا شي نكتة. هادي أحسن! | ṣāfi, ʿāwəd liya nta ši nukta. hadi ʾaḥsən! | Goed, vertel jij me dan een mop. Dat is beter!"""),
        letop("Een Marokkaanse mop begint vaak met «واحد النهار، واحد…» of «هادا واحد…». Je hoeft dus alleen nog de clou te kennen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(FI, "أغنية | liedje\nمغني | zanger\nصوت | stem\nنكتة | mop\nممثل | acteur"),
        ko(FI, "نهاية | einde\nبطل | held\nحلقة | aflevering\nمسرحية | toneelstuk\nمشهور | beroemd"),
        lu(FI, "ما فيه ما يتشاف", "Wat vindt deze persoon van de film?", ["Er is niks aan.", "Hij is de moeite waard.", "Hij is grappig."], "*Niets in om te zien.*"),
        mk(FI, "Welke muziek komt uit Noord-Afrika en speelt met een gimbri en metalen kleppers?", ["گناوة", "الراي", "الشعبي"], "Gnawa, met een spirituele oorsprong.", x="گناوة"),
    ]),
    ("Voorop en nadruk", [
        iv(NA_, "هاد الأغنية، ديما كانسمع___.", "Dit liedje luister ik altijd.", ["ها", "و", "هم"], "«أغنية» is vrouwelijk.", x="أغنية"),
        iv(NA_, "ديك المسرحية، ___ العام اللي فات.", "Dat toneelstuk heb ik vorig jaar gezien.", ["شفتها", "شفت", "شفتهم"], "Vul het gat: *-ha*.", x="مسرحية"),
        iv(NA_, "الممثلين، كانعرف___ كاملين.", "De acteurs ken ik allemaal.", ["هم", "ها", "و"], "Groep: *-hum*.", x="ممثل"),
        mk(NA_, "Zet nadruk op de film: «شفت هاد الفيلم».", ["هاد الفيلم، شفتو", "هاد الفيلم، شفت", "شفتو هاد"], "Voorop + *-u*.", x="فيلم"),
        mk(FI, "In welke tijd vertel je een film na?", ["met de *ka-*vorm", "in de verleden tijd", "met *ġādi*"], "Een film speelt steeds opnieuw.", x="كايدور على"),
        lu(FI, "الفيلم كايدور على جوج صحاب كايتلفو ف الصحرا", "Waar gaat de film over?", ["twee vrienden die verdwalen in de woestijn", "twee broers in de woestijn", "twee vrienden aan zee"], "*kaytəlfu f ṣ-ṣəḥra*."),
    ]),
    ("Zinnen bouwen", [
        od(NA_, "Mijn telefoon, waar heb ik die gelaten?", "التيليفون ديالي، فين خليتو؟", "Voorop, dan het gat vullen."),
        od(FI, "Deze film is de moeite waard, je moet hem zien.", "هاد الفيلم كايستاهل، خاصك تشوفو.", "Een aanrader.", ["خاصك تشوفو. هاد الفيلم كايستاهل،"]),
        lu(FI, "صوتها زوين، ولكن الكلمات خايبين", "Wat vindt deze persoon van het lied?", ["mooie stem, slechte tekst", "slechte stem, mooie tekst", "alles is mooi"], "*l-kalimāt xāybīn*."),
    ]),
    ("Vertalen", [
        an(FI, "ف النهاية البطل كايموت.", "f n-nihāya l-baṭal kaymūt.", ["{aan het eind/aan het einde/op het eind/op het einde/uiteindelijk} {sterft/gaat} de {held/hoofdpersoon}{/ dood}"], "Navertellen: *kay-*.", x="نهاية"),
        an(NA_, "هاد النكتة، سمعتها ميات مرة.", "had n-nukta, sməʿtha myāt mərra.", ["{deze mop/dit grapje/deze grap/die mop}{,/} {/die }heb ik {al /}honderd keer gehoord", "ik heb {deze mop/deze grap/die mop} {al /}honderd keer gehoord"], "Voorop: nadruk.", x="نكتة"),
        na(NA_, "Die film heb ik gezien.", "{هاد/داك/هداك} الفيلم{،/} شفتو", "*had l-film, šəftu*.", x="شفتو"),
        na(FI, "Waar gaat het over?", "على {شنو/آش} {كايدور/كايهضر}", "*ʿla šnu kaydūr?*", x="كايدور على"),
        na(FI, "Zij zingt goed.", "{/هي }كاتغني مزيان", "*katġənni məzyān*.", x="كانغني"),
    ]),
    ("Zelf spreken", [spreek(FI, "Vertel hardop een film of serie na in minstens tien zinnen: wie, waar, wat gebeurt er? Beveel hem daarna aan of raad hem af. Sluit af met een mop.",
        """هاد الفيلم، شفتو مع خويا. كايدور على واحد الشيباني كايهرب من الدار. | had l-film, šəftu mʿa xūya. kaydūr ʿla wāḥəd š-šībāni kayhrəb mən d-dār. | Die film heb ik met mijn broer gezien. Hij gaat over een oude man die van huis wegloopt.
واحد المعلم سول التلميد: علاش جيتي معطل؟ قال ليه: حيت الجرس صونا قبل ما نوصل! | wāḥəd l-mʿəlləm səwwəl t-təlmīd: ʿlāš jīti mʿəṭṭəl? qāl lih: ḥīt j-jaras ṣuna qbəl ma nuwṣəl! | Een meester vroeg een leerling: waarom ben je te laat? Hij zei: omdat de bel ging voordat ik er was!""",
        ["Ik vertelde met de *ka-*vorm.", "Ik zette minstens drie keer iets voorop en vulde het gat.", "Ik gaf een oordeel met *kaystāhəl* of *ma fīh ma ytšāf*.", "Ik vertelde een mop met een clou."],
        "Een mop in een vreemde taal die aankomt: dat is het echte examen.")]),
]
toets = [
    ko(FI, "بندير | handtrommel\nكلمات | tekst (van een lied)\nكوميديا | komedie\nكانقلد | ik doe na\nبالضحك | voor de grap"),
    mk(NA_, "Wat moet je doen als je iets vooropzet?", ["op de oude plek *hem, haar* of *hen* zetten", "het werkwoord weglaten", "«اللي» toevoegen"], "Het gat vullen."),
    mk(NA_, "Welke zin is goed?", ["الكلمات، حفظتهم", "الكلمات، حفظت", "الكلمات، حفظتو"], "Meervoud: *-hum*.", x="كلمات"),
    mk(FI, "Je vond de serie geweldig. Wat zeg je?", ["كايستاهل", "ما فيه ما يتشاف", "طويل على والو"], "De moeite waard.", x="كايستاهل"),
    mk(FI, "Wat betekent «قلتها غير بالضحك»?", ["Ik zei het maar voor de grap.", "Ik zei het lachend tegen haar.", "Ik zei alleen een mop."], "«بالضحك»: voor de grap.", x="بالضحك"),
    lu(FI, "الحلقة اللخرة غدا مع التسعود", "Wat is er morgen om negen uur?", ["de laatste aflevering", "de eerste aflevering", "een nieuwe film"], "*l-ḥalqa l-lxra*."),
    lu(NA_, "هاد المغنية، مي كاتبغيها بزاف", "Wie houdt van deze zangeres?", ["mijn moeder", "ik", "iedereen"], "*mmi katbġīha*."),
    iv(FI, "الفيلم كايدور ___ حياة واحد اللاعب.", "De film gaat over het leven van een speler.", ["على", "ف", "من"], "«كايدور على».", x="كايدور على"),
    iv(NA_, "الدراري، شكون غادي ___؟", "De kinderen, wie gaat die ophalen?", ["يجيبهم", "يجيب", "يجيبو"], "Groep: *-hum*.", x="دراري"),
    vh(FI, "Vervoeg in het heden: «غنى» (zingen)", "ghenna", "ana huwa ntuma", "*kanġənni, kayġənni, katġənniw*."),
    od(NA_, "Deze stad, die zal ik nooit vergeten.", "هاد المدينة، عمرني ما ننساها.", "«ننساها»: haar."),
    an(FI, "كايقلد مدير المدرسة وكلشي كايضحك.", "kayqəlləd mudīr l-mədrāsa u kulši kayḍḥək.", ["hij {doet de schooldirecteur na/doet de directeur van de school na/imiteert de schooldirecteur/imiteert de directeur van de school} en {iedereen/allemaal} {lacht/lachen}"], "«كانقلد»: nadoen.", x="كانقلد"),
    na(FI, "Hij is een beroemde zanger.", "{/هو }{مغني/واحد المغني} مشهور", "*muġənni məšhūr*.", x="مشهور"),
]
les(2, 7, "L80", "Muziek, film en humor", "Navertellen en aanraden", ["een film of serie navertellen en beoordelen.", "nadruk geven door iets voorop te zetten.", "een mop vertellen."], wd, gr, oef, toets)

# ───────────────────────────── H20 ─────────────────────────────
gr = [
    gram("Overzicht: vergelijken op vijf manieren",
        tabel(["Je zegt", "Darija", "Voorbeeld"], [
            ["meer", "كتر من|ktər mən", "غالي كتر من|ġāli ktər mən"], ["minder", "قل من|qəll mən", "كاناكل قل من|kanākul qəll mən"], ["even (maat)", "قد|qədd", "كبير قدي|kbīr qəddi"], ["net als", "بحال|bḥāl", "بنين بحالو|bnīn bḥālu"], ["de beste", "أحسن|ʾaḥsən", "أحسن فيلم|ʾaḥsən film"]], [1, 2]),
        waarom("Kun je het **tellen of meten**? Dan «كتر, قل, قد». Kun je het alleen **zien, proeven of voelen**? Dan «بحال». Met die vraag kies je bijna altijd goed.")),
    gram("Overzicht: wat komt er na het eerste werkwoord?",
        tabel(["Eerste", "Tweede", "Voorbeeld"], [
            ["بدا، بقا، ولى|bda, bqa, wəlla", "ka-", "بدا كايهضر|bda kayhḍər"], ["بغا، قدر، خلى|bġa, qdər, xəlla", "kaal", "بغا يهضر|bġa yhḍər"], ["ġādi + begin", "kaal", "غادي يبدا يهضر|ġādi yəbda yhḍər"]], [0, 2]),
        waarom("*Beginnen, blijven, worden* gaan over iets wat **loopt**: *ka-*. *Willen, kunnen, laten* gaan over iets wat nog **moet komen**: kaal. Dat onderscheid kende je al uit jaar 1; nu gebruik je het in langere zinnen."),
        letop("Na «بدا» hoor je ook wel een kale vorm. Beide zijn goed; *ka-* is het veiligst.")),
    gram("Een volledig gesprek",
        vb("""هاد المهرجان، كنت كانمشي ليه كل عام. | had l-mahrajān, kunt kanmši lih kul ʿām. | Naar dit festival ging ik elk jaar.
وعلاش ما بقيتيش كاتمشي؟ | u ʿlāš ma bqītīš katmši? | En waarom ga je niet meer?
ولى فيه الزحام كتر وكتر. الصوت، ما بقاش كايتسمع! | wəlla fīh z-zḥām ktər u ktər. ṣ-ṣūt, ma bqāš kaytsməʿ! | Het werd steeds drukker. Het geluid hoor je niet meer!
كاين واحد صغير ف البادية. گناوة، الماكلة والهدوء. | kāyn wāḥəd ṣġīr f l-bādya. gnāwa, l-makla u l-hudūʾ. | Er is een klein festival op het platteland. Gnawa, eten en rust.
واش كايستاهل؟ | wāš kaystāhəl? | Is het de moeite waard?
أحسن حفلة شفتها ف حياتي! بقينا كانشطحو حتى الفجر. | ʾaḥsən ḥəfla šəftha f ḥyāti! bqīna kanšəṭḥu ḥtta l-fjər. | Het beste feest dat ik ooit heb gezien! We bleven dansen tot de dageraad."""),
        letop("Zoek in dit gesprek: twee keer iets vooropgezet, drie fases en drie vergelijkingen.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "مرقة | saus\nهدوء | rust, stilte\nحكم | scheidsrechter\nصوت | stem\nوصفة | recept"),
        ko(V, "كانعوم | ik zwem\nكانغني | ik zing\nكانزرع | ik zaai\nكانرسم | ik teken\nكايستاهل | is het waard"),
        lu(SP, "رجعت كانتريني من بعد العطلة", "Wat hoor je?", ["Ik train weer sinds de vakantie.", "Ik stopte met trainen in de vakantie.", "Ik ga na de vakantie beginnen."], "*rjəʿt ka-*: weer."),
        mk(V, "Welk woord hoort bij het platteland?", ["التراكتور", "الحلقة", "لاصال"], "De tractor.", x="تراكتور"),
    ]),
    ("Kies de goede bouw", [
        iv(KE, "هاد البيت كبير ___ الصالون.", "Deze kamer is zo groot als de woonkamer.", ["قد", "كتر", "د"], "Maat.", x="قد"),
        iv(PL, "كاين هنا ___ د الصداع.", "Hier is minder lawaai.", ["قل", "قد", "أحسن"], "«قل د».", x="قل"),
        iv(NA_, "البقرة، شكون كايعطي___ الماكلة؟", "De koe, wie geeft haar te eten?", ["ها", "و", "هم"], "Vrouwelijk.", x="بقرة"),
        iv(SP, "بقات ___ حتى نعسات.", "Ze bleef zingen tot ze in slaap viel.", ["كاتغني", "غنات", "كانغني"], "Zij + *ka-*.", x="كانغني"),
        mk(KE, "Welke is goed?", ["أحسن أغنية", "أحسن الأغنية", "الأغنية أحسن من كلشي هي"], "«أحسن» + woord zonder lidwoord.", x="أغنية"),
    ]),
    ("Zinnen bouwen", [
        od(SP, "Sinds hij in de stad woont, sport hij niet meer.", "ملي ولى ساكن ف المدينة، ما بقاش كايدير الرياضة.", "*Niet meer*.", ["ما بقاش كايدير الرياضة. ملي ولى ساكن ف المدينة،"]),
        od(KE, "De meeste mensen vergeten het zout.", "أغلبية الناس كاينساو الملحة.", "«أغلبية» + groep."),
        lu(PL, "ف الشتا كاينة قل د المواصلات", "Wat is er in de winter?", ["minder openbaar vervoer", "meer openbaar vervoer", "meer modder"], "*qəll d l-muwāṣalāt*."),
    ]),
    ("Vertalen", [
        an(FI, "هاد النكتة، ما فهمتهاش!", "had n-nukta, ma fhəmthāš!", ["{deze mop/deze grap/die mop/die grap}{,/} {/die }{begreep/snapte/snap/begrijp} ik niet", "{deze mop/deze grap/die mop/die grap}{,/} {/die }heb ik niet {begrepen/gesnapt}", "ik {begreep/snapte/snap/begrijp} {deze mop/deze grap/die mop/die grap} niet"], "Voorop + *-ha*.", x="نكتة"),
        an(KE, "طيب قد ما بغيتي، أنا غادي ناكل كلشي.", "ṭəyyəb qədd ma bġīti, āna ġādi nākul kulši.", ["kook zoveel {je/als je} wilt{,/} ik {ga alles opeten/eet alles op/zal alles opeten/ga alles eten}"], "«قد ما»: zoveel als.", x="قد ما"),
        na(NA_, "Dat liedje ken ik.", "{هاد/ديك/هديك} {الأغنية/الغنية/لغنية}{،/} كانعرفها", "*dīk l-uġniya, kanʿrəfha*.", x="أغنية"),
        na(SP, "Ik zing niet meer.", "{/أنا }ما {بقيتش/بقيت} كانغني", "*ma bqītš kanġənni*.", x="كانغني"),
        na(PL, "Er is meer werk in de stad.", "{كاينة/كاين} الخدمة كتر ف المدينة", "*kāyna l-xədma ktər f l-mdīna*.", x="كتر وكتر"),
    ]),
    ("Zelf spreken", [spreek(ME, "Maak hardop een radiopraatje van drie minuten: beveel een gerecht, een plek, een sport en een liedje aan. Vergelijk steeds met iets anders en zet minstens vier keer iets voorop.",
        """المدينة ديال شفشاون، خاصكم تشوفوها. ما كاينش بحالها! | l-mdīna dyāl Šəfšāwən, xəṣṣkum tšūfūha. ma kāynš bḥālha! | De stad Chefchaouen, die moeten jullie zien. Er is er geen zoals zij!
والعوم، بديت كانديرو هاد العام ووليت كانعوم حسن من ولدي. | u l-ʿūm, bdīt kandīru had l-ʿām u wəllīt kanʿūm ḥsən mən wəldi. | En zwemmen, daar ben ik dit jaar mee begonnen, en ik zwem nu beter dan mijn zoon.""",
        ["Ik gaf vier aanbevelingen.", "Ik zette minstens vier keer iets voorop en vulde het gat.", "Ik gebruikte *qədd, bḥāl, ktər* en *qəll*.", "Ik gebruikte *bda, bqa* of *wəlla*."],
        "Neem het op, luister terug en tel hoe vaak je *ih… uh…* zegt. Vervang het door «يعني» of «إيوا».")]),
]
toets = [
    ko(V, "بسطيلة | hartige taart met kip en amandelen\nمواصلات | openbaar vervoer\nهواية | hobby\nنهاية | einde\nجفاف | droogte"),
    mk(KE, "Welk woord kies je bij *even oud als*?", ["قد", "بحال بحال", "كتر"], "Leeftijd is een maat.", x="قد"),
    mk(SP, "Welke zin betekent \"Ze is gaan hardlopen (nieuwe gewoonte)\"?", ["ولات كاتجري", "بقات كاتجري", "ما بقاتش كاتجري"], "«ولى» + *ka-*.", x="كانجري"),
    mk(NA_, "Waar ligt de nadruk in «الكسكسو، كانطيبو أنا»?", ["op de couscous en op mij", "op het koken", "op de tijd"], "Voorop: couscous; achteraan: *ik*.", x="كسكسو"),
    mk(PL, "Wat betekent «العيشة هنا أهنى من فين كنت»?", ["Het leven is hier rustiger dan waar ik was.", "Het leven is hier drukker dan waar ik was.", "Ik was hier vroeger rustiger."], "«من فين كنت»: dan waar ik was.", x="هاني"),
    lu(FI, "ما عجبونيش الممثلين، ولكن القصة كاتستاهل", "Wat vond deze persoon goed?", ["het verhaal", "de acteurs", "het einde"], "*l-qiṣṣa katstāhəl*."),
    lu(KE, "كتر حاجة كانكره هي البصل", "Waar heeft deze persoon de grootste hekel aan?", ["ui", "knoflook", "vis"], "*l-bəṣla*, hier «البصل»: ui."),
    iv(SP, "ملي سمعو الموسيقى، بداو ___.", "Toen ze de muziek hoorden, begonnen ze te dansen.", ["كايشطحو", "شطحو", "كايشطح"], "Zij (groep) + *ka-*.", x="كانشطح"),
    iv(KE, "هادا أحسن ___ ف المغرب.", "Dit is het beste strand van Marokko.", ["شاطئ", "الشاطئ", "شواطئ"], "Zonder lidwoord.", x="شاطئ"),
    vt(SP, "Zet «ربح» (winnen) in de verleden tijd:", "rbeh", "ana hiya hna", "*rbəḥt, rəbḥat, rbəḥna*."),
    vv(NA_, "Vul het gat na «هاد …، شفت…» (*die … heb ik gezien*):", [("الفيلم", "شفتو", "šəftu"), ("المسرحية", "شفتها", "šəftha"), ("الممثلين", "شفتهم", "šəfthum")], "*hem, haar, hen*."),
    od(PL, "Aan de ene kant wil ik rust, aan de andere kant wil ik werk.", "من جهة بغيت الهدوء، ومن جهة أخرى بغيت الخدمة.", "Twee kanten."),
    an(SP, "قد ما كانتريني، قد ما كانحس براسي مزيان.", "qədd ma kantrini, qədd ma kanḥəss b-rāsi məzyān.", ["hoe meer ik train{,/} hoe beter ik me voel"], "*Hoe … hoe …*", x="قد ما"),
    na(FI, "Is de film de moeite waard?", "واش {/هاد }الفيلم كايستاهل", "*wāš l-film kaystāhəl?*", x="كايستاهل"),
]
les(2, 7, "H20", "Herhaling blok 20", "Vergelijken, fases en nadruk", ["op vijf manieren vergelijken.", "vertellen hoe iets begint, doorgaat en verandert.", "iets met nadruk aanbevelen."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 77 tot en met 80 in je flashcards.")
