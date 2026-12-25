"""Darija, jaar 1 periode 4 blok 11: L41 t/m L44 en H11.  Gebruik: py tools/darija/p4_blok11.py (na werkwoorden_p4.py)"""
from dlib import *
tags(da_meervoudsvormen="Meervoud: huizen, deuren, mannen", da_aantallen="Aantallen en tweetallen", da_datum="Leeftijd en datum", da_bezig="Onderweg zijn en bezig zijn", da_weer="Het weer en de seizoenen")
V, D, TD, PR = "da-woorden", "da-gesprek", "da-tijd", "da-prijzen"
MV, AA, DT, BZ, WE, HH, AW, VG = "da-meervoudsvormen", "da-aantallen", "da-datum", "da-bezig", "da-weer", "da-hem-haar", "da-aan-wie", "da-vergelijken"

# ───────────────────────────── L41 ─────────────────────────────
wd = woorden(1, 4, "L41", """
رجال | rjāl | mannen | zelfstandig naamwoord (meervoud) | Eén: «راجل» (*rājəl*). | رجالة
عيالات | ʿyālāt | vrouwen | zelfstandig naamwoord (meervoud) | Eén: «مرا» (*mra*), een heel ander woord.
دراري | drāri | kinderen, jongens | zelfstandig naamwoord (meervoud) | Voor jongens, of jongens en meisjes samen.
ديور | dyūr | huizen | zelfstandig naamwoord (meervoud) | Eén: «دار» (*dār*).
بيبان | bībān | deuren | zelfstandig naamwoord (meervoud) | Eén: «باب» (*bāb*).
كراسا | krāsa | stoelen | zelfstandig naamwoord (meervoud) | Eén: «كرسي» (*kursi*). | كراسى
طبالي | ṭbāli | tafels | zelfstandig naamwoord (meervoud) | Eén: «طبلة» (*ṭəbla*).
كيسان | kīsān | glazen | zelfstandig naamwoord (meervoud) | Eén: «كاس» (*kās*).
صيكان | ṣīkān | tassen | zelfstandig naamwoord (meervoud) | Eén: «صاك» (*ṣāk*).
وراق | wrāq | papieren, bladeren | zelfstandig naamwoord (meervoud) | Eén: «ورقة» (*wərqa*). *Papieren* zijn ook je documenten.
مدن | mudun | steden | zelfstandig naamwoord (meervoud) | Eén: «مدينة» (*mdīna*).
زناقي | znāqi | straten | zelfstandig naamwoord (meervoud) | Eén: «زنقة» (*zənqa*).
حوانت | ḥwānət | winkels | zelfstandig naamwoord (meervoud) | Eén: «حانوت» (*ḥānūt*).
مشاكل | mašākil | problemen | zelfstandig naamwoord (meervoud) | Eén: «مشكل» (*muškil*).
تصاور | tṣāwər | foto's | zelfstandig naamwoord (meervoud) | Eén: «تصويرة» (*təṣwīra*).
كلاب | klāb | honden | zelfstandig naamwoord (meervoud) | Eén: «كلب» (*kəlb*).
قطوط | qṭūṭ | katten | zelfstandig naamwoord (meervoud) | Eén: «قط» (*qəṭṭ*).
سراول | srāwəl | broeken | zelfstandig naamwoord (meervoud) | Eén: «سروال» (*sərwāl*).
قمايج | qmāyəj | overhemden | zelfstandig naamwoord (meervoud) | Eén: «قميجة» (*qmijja*).
طوموبيلات | ṭumubīlāt | auto's | zelfstandig naamwoord (meervoud) | Eén: «طوموبيل» (*ṭumubīl*).
كبار | kbār | grote (meer dan één);volwassenen | bijvoeglijk naamwoord (meervoud)
صغار | ṣġār | kleine (meer dan één);jonge kinderen | bijvoeglijk naamwoord (meervoud)
جداد | jdād | nieuwe (meer dan één) | bijvoeglijk naamwoord (meervoud)
زوينين | zwīnīn | mooie (meer dan één) | bijvoeglijk naamwoord (meervoud)
""")
gr = [
    gram("Twee soorten meervoud",
        vb("""الطوموبيلات ديال الجيران | ṭ-ṭumubīlāt dyāl j-jīrān | de auto's van de buren
الديور ف هاد الحومة كبار. | d-dyūr f had l-ḥūma kbār. | De huizen in deze wijk zijn groot."""),
        tekst("Bij sommige woorden plak je iets achteraan: «ـات» (*-āt*) of «ـين» (*-īn*). Bij de meeste korte, alledaagse woorden verandert het woord **vanbinnen**: *dār → dyūr*."),
        tabel(["Soort", "Eén", "Meer"], [
            ["plakken: -āt", "طوموبيل|ṭumubīl", "طوموبيلات|ṭumubīlāt"], ["plakken: -āt", "ساعة|sāʿa", "ساعات|sāʿāt"], ["plakken: -īn (mensen)", "خدام|xəddām", "خدامين|xəddāmīn"], ["vanbinnen", "دار|dār", "ديور|dyūr"], ["vanbinnen", "كلب|kəlb", "كلاب|klāb"]], [1, 2]),
        waarom("Dat vanbinnen veranderen ken je uit het Nederlands: *stad – steden*, *schip – schepen*. Bij ons is het een uitzondering, in het Darija is het de gewoonte. De medeklinkers (*k-l-b*) dragen de betekenis en de klinkers vertellen of het er één of meer zijn."),
        letop("Leenwoorden plakken bijna altijd *-āt*: *ṭumubīlāt, tilifūnāt, ṭāksiyāt*. Twijfel je bij een vreemd woord, kies dan *-āt*.")),
    gram("Vijf patronen die steeds terugkomen",
        tabel(["Klinkt als", "Eén", "Meer"], [
            ["· · ā ·", "كلب|kəlb", "كلاب|klāb"], ["· · ā ·", "راجل|rājəl", "رجال|rjāl"], ["· · ū ·", "دار|dār", "ديور|dyūr"], ["· · ū ·", "قط|qəṭṭ", "قطوط|qṭūṭ"], ["· ī · ān", "باب|bāb", "بيبان|bībān"], ["· ī · ān", "كاس|kās", "كيسان|kīsān"], ["· · ā · ə ·", "سروال|sərwāl", "سراول|srāwəl"], ["· · ā · ə ·", "حانوت|ḥānūt", "حوانت|ḥwānət"], ["· · ā · i", "طبلة|ṭəbla", "طبالي|ṭbāli"], ["· · ā · i", "زنقة|zənqa", "زناقي|znāqi"]], [1, 2]),
        waarom("Elke punt is een medeklinker. Zie je het ritme? Een meervoud is een melodie waarop je de medeklinkers zingt. Je kunt niet altijd voorspellen welke melodie een woord kiest, maar je **herkent** een meervoud wel. Leer daarom elk woord met zijn meervoud erbij."),
        letop("Een paar woorden doen niet mee: «مرا – عيالات» (*vrouw – vrouwen*). Zo'n paar leer je los.")),
    gram("Tellen: drie van de kinderen",
        vb("""عندي تلاتة د الولاد. | ʿəndi tlāta d l-wlād. | Ik heb drie kinderen.
كاينين خمسة د الكراسا. | kāynīn xəmsa d l-krāsa. | Er zijn vijf stoelen.
عندنا عشرين كرسي. | ʿəndna ʿəšrīn kursi. | We hebben twintig stoelen."""),
        tekst("Van 3 tot en met 10: **getal + «د» + lidwoord + meervoud**. Vanaf 11 staat het woord in het **enkelvoud**: «عشرين كرسي»."),
        waarom("Bij een klein aantal zie je de dingen nog los voor je: *drie van de kinderen*. Bij een groot aantal telt alleen het getal, en dan is *stoel* genoeg. Zo zeggen wij ook *twintig jaar* en *honderd euro*, zonder meervoud."),
        letop("Bij twee: «جوج د الولاد» (*jūj d l-wlād*).")),
    gram("Grote huizen: ook het bijvoeglijk naamwoord",
        tabel(["Eén", "Meer", "Nederlands"], [
            ["كبير|kbīr", "كبار|kbār", "groot"], ["صغير|ṣġīr", "صغار|ṣġār", "klein"], ["جديد|jdīd", "جداد|jdād", "nieuw"], ["طويل|ṭwīl", "طوال|ṭwāl", "lang"], ["زوين|zwīn", "زوينين|zwīnīn", "mooi"], ["عيان|ʿəyyān", "عيانين|ʿəyyānīn", "moe"]], [0, 1]),
        waarom("Dezelfde twee soorten als bij de naamwoorden: korte woorden met een *ī* wisselen die voor een *ā*, de rest krijgt *-īn*.")),
    gram("Gesprek: het nieuwe huis",
        vb("""شحال د البيوت كاينين ف الدار الجديدة؟ | šḥāl d l-byūt kāynīn f d-dār j-jdīda? | Hoeveel kamers zijn er in het nieuwe huis?
ربعة د البيوت كبار، وجوج د الحمامات. | rəbʿa d l-byūt kbār, u jūj d l-ḥəmmāmāt. | Vier grote kamers en twee badkamers.
وشريتو حوايج جداد؟ | u šrītu ḥwāyəj jdād? | En hebben jullie nieuwe spullen gekocht?
إييه، ستة د الكراسا وجوج د الطبالي. | iyyəh, sətta d l-krāsa u jūj d ṭ-ṭbāli. | Ja, zes stoelen en twee tafels.
والدراري، فرحانين؟ | u d-drāri, fərḥānīn? | En de kinderen, zijn ze blij?
بزاف! كاينين دراري صغار ف الزنقة. | bəzzāf! kāynīn drāri ṣġār f z-zənqa. | Heel blij! Er zijn kleine kinderen in de straat."""),
        letop("«شحال د» + lidwoord + meervoud is *hoeveel*: «شحال د الناس؟», «شحال د الولاد؟».")),
]
oef = [
    ("Woorden herkennen", [
        ko(MV, "ديور | huizen\nبيبان | deuren\nرجال | mannen\nكلاب | honden\nكيسان | glazen"),
        ko(MV, "عيالات | vrouwen\nدراري | kinderen\nحوانت | winkels\nتصاور | foto's\nمدن | steden"),
        lu(MV, "طبالي", "Wat hoor je?", ["tafels", "een tafel", "stoelen"], "Je hoorde *ṭbāli*, het meervoud van *ṭəbla*."),
        mk(MV, "Van welk woord is «سراول» het meervoud?", ["سروال", "ساروت", "سرجم"], "*sərwāl → srāwəl*.", x="سراول"),
    ]),
    ("Van één naar meer", [
        vv(MV, "Geef het meervoud:", [("دار", "ديور", "dyūr"), ("قط", "قطوط", "qṭūṭ"), ("كلب", "كلاب", "klāb")], "Vanbinnen veranderen."),
        vv(MV, "Geef het meervoud:", [("باب", "بيبان", "bībān"), ("كاس", "كيسان", "kīsān"), ("صاك", "صيكان", "ṣīkān")], "Het patroon *· ī · ān*."),
        vv(MV, "Geef het meervoud van het bijvoeglijk naamwoord:", [("كبير", "كبار", "kbār"), ("جديد", "جداد", "jdād"), ("زوين", "زوينين", "zwīnīn")], "*ī → ā*, of *-īn*."),
        mk(MV, "Welk woord is **geen** meervoud?", ["كرسي", "كراسا", "كيسان"], "«كرسي» is één stoel.", x="كراسا"),
        lu(MV, "العيالات خدامين والدراري ف المدرسة", "Wie zijn er op school?", ["de kinderen", "de vrouwen", "de mannen"], "*d-drāri f l-mədrāsa*."),
    ]),
    ("Tellen", [
        iv(AA, "شريت تلاتة ___ القمايج.", "Ik heb drie overhemden gekocht.", ["د", "من", "ف"], "3 tot en met 10: «د» + lidwoord.", x="قمايج"),
        iv(AA, "ف القسم كاينين عشرين ___.", "In het lokaal zijn twintig stoelen.", ["كرسي", "كراسا", "الكراسا"], "Vanaf 11 het enkelvoud.", x="كرسي"),
        iv(AA, "عندو ربعة د ___.", "Hij heeft vier honden.", ["الكلاب", "الكلب", "كلب"], "3 tot en met 10: het meervoud.", x="كلاب"),
        od(AA, "Er zijn vijf winkels in onze straat.", "كاينين خمسة د الحوانت ف الزنقة ديالنا.", "Getal + «د» + lidwoord + meervoud.", ["ف الزنقة ديالنا. كاينين خمسة د الحوانت"]),
        od(MV, "De kleine kinderen spelen met de katten.", "الدراري الصغار كايلعبو مع القطوط.", "Ook «صغار» krijgt het lidwoord."),
    ]),
    ("Vertalen", [
        an(MV, "عندنا مشاكل كبار مع الجيران.", "ʿəndna mašākil kbār mʿa j-jīrān.", ["{we/wij} hebben {grote/veel} problemen met de buren"], "«كبار» hoort bij «مشاكل».", x="مشاكل"),
        an(AA, "شحال د المدن شفتي ف المغرب؟", "šḥāl d l-mudun šəfti f l-məġrib?", ["hoeveel steden heb {je/jij} {in Marokko gezien/gezien in Marokko}?", "hoeveel steden zag {je/jij} in Marokko?"], "«شحال د» + meervoud.", x="مدن"),
        na(AA, "Ik heb drie kinderen.", "عندي {تلاتة/تلت} {د/ديال} {الولاد/الدراري}", "*ʿəndi tlāta d l-wlād*.", x="دراري"),
        na(MV, "nieuwe huizen", "ديور جداد", "*dyūr jdād*.", x="ديور"),
        na(MV, "De mannen zijn moe.", "{الرجال/الرجالة} عيانين", "*r-rjāl ʿəyyānīn*.", x="رجال"),
    ]),
    ("Zelf spreken", [spreek(AA, "Loop hardop door je huis en tel: deuren, stoelen, tafels, glazen, kamers en mensen. Zeg bij elk iets over hoe ze zijn.",
        """ف دارنا كاينين خمسة د البيبان وربعة د البيوت. البيوت صغار ولكن زوينين. | f dārna kāynīn xəmsa d l-bībān u rəbʿa d l-byūt. l-byūt ṣġār walākin zwīnīn. | In ons huis zijn vijf deuren en vier kamers. De kamers zijn klein maar mooi.
عندنا طناش كاس وستة د الكراسا جداد. | ʿəndna ṭnāš kās u sətta d l-krāsa jdād. | We hebben twaalf glazen en zes nieuwe stoelen.""",
        ["Ik gebruikte zes verschillende meervouden.", "Bij 3 tot en met 10 gebruikte ik *d l-* + meervoud.", "Bij 11 of meer gebruikte ik het enkelvoud.", "Mijn bijvoeglijke naamwoorden stonden ook in het meervoud."],
        "Schrijf bij elk nieuw woord meteen het meervoud op en zeg ze samen hardop: *dār, dyūr*.")]),
]
toets = [
    ko(MV, "وراق | papieren\nقمايج | overhemden\nزناقي | straten\nقطوط | katten\nصيكان | tassen"),
    mk(MV, "Wat is het meervoud van «مرا»?", ["عيالات", "مرات", "مراين"], "Een heel ander woord.", x="عيالات"),
    mk(MV, "Hoe maken leenwoorden meestal hun meervoud?", ["met *-āt*", "met *-īn*", "vanbinnen"], "*ṭumubīl → ṭumubīlāt*.", x="طوموبيلات"),
    mk(AA, "Welke vorm is goed?", ["تلاتة د الديور", "تلاتة دار", "تلاتة د الدار"], "3 tot en met 10: «د» + lidwoord + meervoud.", x="ديور"),
    mk(AA, "Welke vorm is goed?", ["تلاتين كتاب", "تلاتين كتوبة", "تلاتين د الكتوبة"], "Vanaf 11: enkelvoud.", x="كتاب"),
    lu(MV, "البيبان محلولين", "Wat hoor je?", ["De deuren zijn open.", "De deur is open.", "De deuren zijn dicht."], "*l-bībān* is meervoud."),
    lu(AA, "شريت جوج د السراول", "Hoeveel broeken?", ["twee", "drie", "tien"], "*jūj*: twee."),
    iv(MV, "عندي سباط جديد وحوايج ___.", "Ik heb nieuwe schoenen en nieuwe kleren.", ["جداد", "جديد", "صغار"], "«حوايج» is meervoud.", x="جداد"),
    vv(MV, "Geef het meervoud:", [("راجل", "رجال", "rjāl"), ("حانوت", "حوانت", "ḥwānət"), ("طبلة", "طبالي", "ṭbāli")], "Drie patronen."),
    od(MV, "Ik heb de foto's van de kinderen gezien.", "شفت التصاور ديال الدراري.", "«ديال» tussen twee meervouden."),
    an(MV, "الناس الكبار كايشربو أتاي والصغار كايلعبو.", "n-nās l-kbār kayšərbu atāy u ṣ-ṣġār kayləʿbu.", ["de {volwassenen/grote mensen/ouderen} drinken thee en de {kinderen/kleintjes/kleinen/kleine kinderen} spelen"], "«الكبار» en «الصغار» kunnen ook los staan.", x="كبار"),
    na(AA, "Er zijn vier stoelen.", "{كاينين/كاين} ربعة {د/ديال} {الكراسا/الكراسى}", "*kāynīn rəbʿa d l-krāsa*.", x="كراسا"),
    na(MV, "de grote steden", "المدن {الكبار/الكبيرة}", "*l-mudun l-kbār*.", x="مدن"),
]
les(1, 4, "L41", "Eén en veel", "Over meerdere dingen praten", ["het meervoud van alledaagse woorden herkennen en gebruiken.", "aantallen noemen met *d l-*.", "meerdere dingen beschrijven."], wd, gr, oef, toets)

# ───────────────────────────── L42 ─────────────────────────────
wd = woorden(1, 4, "L42", """
شحال ف عمرك؟ | šḥāl f ʿəmrək? | hoe oud ben je? | uitdrukking | Letterlijk: *hoeveel is er in je leven?* | شحال فعمرك؟
عمري | ʿəmri | mijn leeftijd | zelfstandig naamwoord
يومين | yūmayn | twee dagen | zelfstandig naamwoord
شهرين | šəhrayn | twee maanden | zelfstandig naamwoord
عامين | ʿāmayn | twee jaar | zelfstandig naamwoord
سنين | snīn | jaren (3 tot en met 10) | zelfstandig naamwoord (meervoud) | Eén: «عام» (*ʿām*).
تزاديت | tzādīt | ik ben geboren | werkwoord
تاريخ | tārīx | datum;geschiedenis | zelfstandig naamwoord
ألف | ʾaləf | duizend | telwoord | | الف
ألفين | ʾalfayn | tweeduizend | telwoord | | الفين
يناير | yanāyər | januari | zelfstandig naamwoord
فبراير | fəbrāyər | februari | zelfstandig naamwoord
مارس | mārs | maart | zelfstandig naamwoord
أبريل | ʾabrīl | april | zelfstandig naamwoord
ماي | māy | mei | zelfstandig naamwoord
يونيو | yunyu | juni | zelfstandig naamwoord
يوليوز | yulyūz | juli | zelfstandig naamwoord
غشت | ġušt | augustus | zelfstandig naamwoord
شتنبر | šutanbir | september | zelfstandig naamwoord
أكتوبر | ʾuktūbər | oktober | zelfstandig naamwoord
نونبر | nuwanbir | november | zelfstandig naamwoord
دجنبر | dujanbir | december | zelfstandig naamwoord
""")
gr = [
    gram("Twee dagen in één woord",
        vb("""بقيت ف فاس يومين. | bqīt f Fās yūmayn. | Ik ben twee dagen in Fes gebleven.
عندو عامين. | ʿəndu ʿāmayn. | Hij is twee jaar oud."""),
        tabel(["Eén", "Twee", "Nederlands"], [
            ["يوم|yūm", "يومين|yūmayn", "dag, twee dagen"], ["شهر|šhər", "شهرين|šəhrayn", "maand, twee maanden"], ["عام|ʿām", "عامين|ʿāmayn", "jaar, twee jaar"], ["مية|myya", "ميتين|myatayn", "honderd, tweehonderd"], ["ألف|ʾaləf", "ألفين|ʾalfayn", "duizend, tweeduizend"]], [0, 1]),
        tekst("Bij tijd en grote getallen plak je **-ayn** achter het woord. Het getal *twee* is dan niet nodig. Bij al het andere zeg je «جوج د»: «جوج د الكتوبة»."),
        waarom("Dit is een restje van een oud *tweetal*. Zulke resten blijven hangen in woorden die je elke dag gebruikt, vooral bij tellen en tijd. Je kent er al een paar: *yəddīn* en *rəjlīn* (handen, voeten) komen uit dezelfde hoek."),
        letop("Niet «جوج يامات» als je *twee dagen* bedoelt. Bij weken zeg je wel «جوج د السيمانات».")),
    gram("Hoe oud ben je?",
        vb("""شحال ف عمرك؟ | šḥāl f ʿəmrək? | Hoe oud ben je?
عندي تلاتين عام. | ʿəndi tlātīn ʿām. | Ik ben dertig.
بنتي عندها ست سنين. | bənti ʿəndha sətt snīn. | Mijn dochter is zes."""),
        tekst("Je **hebt** jaren in het Darija, net als in het Frans. Het woord voor *jaar* hangt af van het aantal:"),
        tabel(["Aantal", "Vorm", "Voorbeeld"], [
            ["1", "عام|ʿām", "عندو عام|ʿəndu ʿām"], ["2", "عامين|ʿāmayn", "عندو عامين|ʿəndu ʿāmayn"], ["3 – 10", "سنين|snīn", "خمس سنين|xəms snīn"], ["11 en meer", "عام|ʿām", "عشرين عام|ʿəšrīn ʿām"]], [1, 2]),
        waarom("Herken je de regel van les 41? Tot en met 10 meervoud, daarna enkelvoud. Alleen valt hier de «د» weg en wordt het getal korter: *xəmsa* maar *xəms snīn*. Woorden die altijd samen staan, slijten aan elkaar vast."),
        letop("De korte getallen: *tlət, rbəʿ, xəms, sətt, sbəʿ, tmən, tsəʿ, ʿšər* + *snīn*. Bij 11 tot en met 19 hoor je vaak een *-əl* ertussen: *ṭnāšəl ʿām* (twaalf jaar).")),
    gram("De datum en je geboortejaar",
        vb("""شمن نهار ف الشهر اليوم؟ | šmən nhār f š-šhər l-yūm? | De hoeveelste is het vandaag?
اليوم خمسة وعشرين دجنبر. | l-yūm xəmsa u ʿəšrīn dujanbir. | Vandaag is het 25 december.
تزاديت ف عشرة ماي، ألف وتسعمية وتسعين. | tzādīt f ʿəšra māy, ʾaləf u təsʿmyya u təsʿīn. | Ik ben geboren op 10 mei 1990."""),
        tekst("Een datum is **getal + maand**, zonder iets ertussen. Een jaartal lees je helemaal uit: 1990 is *duizend en negenhonderd en negentig*, 2005 is «ألفين وخمسة»."),
        waarom("De maandnamen lijken op de Franse en Nederlandse, want ze gaan allemaal terug op het Latijn. Let op de vier van september tot en met december: *šutanbir, ʾuktūbər, nuwanbir, dujanbir*."),
        letop("Veel mensen zeggen gewoon het nummer van de maand: «شهر خمسة» (*šhər xəmsa*), maand vijf, is mei.")),
    gram("Gesprek: aan het loket",
        vb("""السمية الكاملة، عافاك. | s-smiyya l-kāmla, ʿāfāk. | Uw volledige naam, alstublieft.
نادية العلوي. | Nādya l-ʿAlawi. | Nadia Alaoui.
فوقاش تزاديتي؟ | fuqāš tzādīti? | Wanneer bent u geboren?
تلاتة غشت، ألف وتسعمية وخمسة وتمانين. | tlāta ġušt, ʾaləf u təsʿmyya u xəmsa u tmānīn. | 3 augustus 1985.
عندك الولاد؟ شحال ف عمرهم؟ | ʿəndək l-wlād? šḥāl f ʿəmrhum? | Hebt u kinderen? Hoe oud zijn ze?
الولد عندو طناش عام والبنت سبع سنين. | l-wəld ʿəndu ṭnāš ʿām u l-bənt sbəʿ snīn. | De jongen is twaalf en het meisje zeven.
صافي، رجعي من هنا يومين. | ṣāfi, rəjʿi mən hna yūmayn. | Klaar, kom over twee dagen terug."""),
        letop("«من هنا» + tijd is *over …*: «من هنا شهر» (*over een maand*).")),
]
oef = [
    ("Woorden herkennen", [
        ko(DT, "يناير | januari\nمارس | maart\nيوليوز | juli\nغشت | augustus\nشتنبر | september"),
        ko(DT, "يومين | twee dagen\nشهرين | twee maanden\nعامين | twee jaar\nسنين | jaren\nألفين | tweeduizend"),
        lu(DT, "نونبر", "Wat hoor je?", ["november", "december", "september"], "Je hoorde *nuwanbir*."),
        mk(DT, "Welke maand komt na «أبريل»?", ["ماي", "مارس", "يونيو"], "Na april komt mei.", x="ماي"),
    ]),
    ("Leeftijd", [
        iv(DT, "ولدي عندو خمس ___.", "Mijn zoon is vijf.", ["سنين", "عام", "عامين"], "3 tot en met 10: «سنين».", x="سنين"),
        iv(DT, "جدي عندو تمانين ___.", "Mijn opa is tachtig.", ["عام", "سنين", "عامين"], "11 en meer: «عام».", x="عام"),
        mk(DT, "Hoe vraag je hoe oud iemand is?", ["شحال ف عمرك؟", "شحال ف عندك؟", "شحال ف الساعة؟"], "*šḥāl f ʿəmrək?*", x="شحال ف عمرك؟"),
        mk(DT, "Hoe zeg je \"Ik ben twintig\"?", ["عندي عشرين عام", "أنا عشرين عام", "عندي عشرين سنين"], "Je *hebt* jaren.", x="عام"),
        lu(DT, "ختي عندها ربعين عام", "Hoe oud is de zus?", ["40", "14", "4"], "*rəbʿīn*: veertig; *rbəʿṭāš*: veertien."),
        vv(DT, "Geef het tweetal:", [("يوم", "يومين", "yūmayn"), ("شهر", "شهرين", "šəhrayn"), ("عام", "عامين", "ʿāmayn")], "*-ayn* erachter."),
    ]),
    ("Data", [
        lu(DT, "العرس ف خمسطاش غشت", "Wanneer is de bruiloft?", ["15 augustus", "5 augustus", "15 april"], "*xəmsṭāš ġušt*."),
        lu(DT, "تزاد ف ألفين وعشرة", "In welk jaar is hij geboren?", ["2010", "2020", "1910"], "*ʾalfayn u ʿəšra*."),
        iv(DT, "___ ف شهر يناير.", "Ik ben in januari geboren.", ["تزاديت", "تزاد", "تزادت"], "Ik: *-t* na *ī*.", x="تزاديت"),
        od(DT, "Mijn verjaardag is op 6 juni.", "عيد الميلاد ديالي ف ستة يونيو.", "Getal + maand."),
        od(DT, "Ik ben twee maanden in Tanger gebleven.", "بقيت شهرين ف طنجة.", "Het tweetal: «شهرين».", ["بقيت ف طنجة. شهرين", "شهرين بقيت ف طنجة."]),
    ]),
    ("Vertalen", [
        an(DT, "تزادت ف الرباط هادي تلاتين عام.", "tzādət f r-Rbāṭ hādi tlātīn ʿām.", ["{ze/zij} {is dertig jaar geleden in Rabat geboren/is in Rabat geboren dertig jaar geleden/werd dertig jaar geleden in Rabat geboren/is 30 jaar geleden in Rabat geboren}"], "«هادي» + tijd: geleden.", x="تزاديت"),
        an(DT, "شنو التاريخ ديال الامتحان؟", "šnu t-tārīx dyāl l-imtiḥān?", ["wat is de datum van het examen?", "wat is de examendatum?"], "«تاريخ»: datum.", x="تاريخ"),
        na(DT, "Hoe oud ben je?", "شحال {ف عمرك/فعمرك/عندك ف عمرك/عندك من عام}", "*šḥāl f ʿəmrək?*", x="شحال ف عمرك؟"),
        na(DT, "Mijn dochter is twee.", "بنتي {عندها/ف عمرها} عامين", "*bənti ʿəndha ʿāmayn*.", x="عامين"),
        na(DT, "Vandaag is het tien maart.", "اليوم {/هو }عشرة {/ف }مارس", "*l-yūm ʿəšra mārs*.", x="مارس"),
    ]),
    ("Zelf spreken", [spreek(DT, "Noem hardop de datum van vandaag, je geboortedatum en je leeftijd. Doe hetzelfde voor drie familieleden en vertel wat jullie op verjaardagen doen.",
        """تزاديت ف عشرين أكتوبر، ألف وتسعمية وتمانية وتمانين. عندي تمنية وتلاتين عام. | tzādīt f ʿəšrīn ʾuktūbər, ʾaləf u təsʿmyya u tmənya u tmānīn. ʿəndi tmənya u tlātīn ʿām. | Ik ben geboren op 20 oktober 1988. Ik ben achtendertig.
ولدي تزاد ف فبراير. عندو تسع سنين. | wəldi tzād f fəbrāyər. ʿəndu tsəʿ snīn. | Mijn zoon is in februari geboren. Hij is negen.""",
        ["Ik noemde de datum van vandaag.", "Ik las een heel jaartal uit.", "Ik gebruikte *snīn* tot en met 10 en *ʿām* daarboven.", "Ik gebruikte *ʿəndi, ʿəndu* of *ʿəndha* voor de leeftijd."],
        "Zeg een maand lang elke ochtend de datum hardop. Dan ken je de maanden en de getallen.")]),
]
toets = [
    ko(DT, "فبراير | februari\nأبريل | april\nيونيو | juni\nأكتوبر | oktober\nدجنبر | december"),
    mk(DT, "Hoe zeg je \"twee maanden\"?", ["شهرين", "جوج شهر", "شهور"], "*-ayn* erachter.", x="شهرين"),
    mk(DT, "Welke vorm is goed?", ["سبع سنين", "سبعين سنين", "سبعة عام"], "Zeven jaar: *sbəʿ snīn*.", x="سنين"),
    mk(DT, "Wat betekent «من هنا يومين»?", ["over twee dagen", "twee dagen geleden", "twee dagen lang"], "«من هنا» + tijd: over.", x="يومين"),
    mk(DT, "Welk jaar is «ألفين وعشرين»?", ["2020", "1920", "2012"], "*ʾalfayn u ʿəšrīn*.", x="ألفين"),
    lu(DT, "الامتحان نهار تلاتين يناير", "Wanneer is het examen?", ["30 januari", "3 januari", "30 juni"], "*tlātīn yanāyər*."),
    lu(DT, "عمي عندو ستين عام", "Hoe oud is de oom?", ["60", "16", "6"], "*səttīn*: zestig."),
    iv(DT, "بنتي ف ___ عشر سنين.", "Mijn dochter is tien.", ["عمرها", "عندها", "عمرك"], "*In haar leven*: *f ʿəmrha*.", x="عمري"),
    vv(DT, "Geef de vorm van \"geboren zijn\":", [("ik", "تزاديت", "tzādīt"), ("hij", "تزاد", "tzād"), ("zij (één vrouw)", "تزادت", "tzādət")], "Ik: *-īt*."),
    od(DT, "Ik ben geboren in 1995 in Amsterdam.", "تزاديت عام خمسة وتسعين ف أمستردام.", "Vaak noem je alleen de laatste twee cijfers.", ["تزاديت ف أمستردام. عام خمسة وتسعين"]),
    an(DT, "سكنت ف بلجيكا عامين.", "skənt f bəljīka ʿāmayn.", ["ik {heb twee jaar in België gewoond/woonde twee jaar in België/heb 2 jaar in België gewoond}"], "«عامين»: twee jaar.", x="عامين"),
    na(DT, "Ik ben dertig.", "{/أنا }عندي تلاتين عام", "*ʿəndi tlātīn ʿām*.", x="عام"),
    na(DT, "vijf augustus", "خمسة {/ف }غشت", "*xəmsa ġušt*.", x="غشت"),
]
les(1, 4, "L42", "Datum en leeftijd", "Mijn leeftijd en geboortedatum", ["vragen en zeggen hoe oud iemand is.", "een datum en een jaartal noemen.", "*twee dagen, maanden, jaren* in één woord zeggen."], wd, gr, oef, toets)

# ───────────────────────────── L43 ─────────────────────────────
wd = woorden(1, 4, "L43", """
جاي | jāy | onderweg hierheen;komend | deelwoord
جاية | jāyya | onderweg hierheen (over een vrouw);komend (vrouwelijk) | deelwoord
راجع | rājəʿ | onderweg terug | deelwoord
راجعة | rājʿa | onderweg terug (over een vrouw) | deelwoord
گالس | gāləs | (is) aan het zitten, zit | deelwoord | | جالس;كالس
واقف | wāqəf | (is) aan het staan, staat | deelwoord
ناعس | nāʿəs | (is) aan het slapen, slaapt | deelwoord
راكب | rākəb | zit in (een voertuig) | deelwoord
نازل | nāzəl | stapt uit, gaat omlaag | deelwoord
لابس | lābəs | heeft aan, draagt | deelwoord
هاز | hāzz | draagt, heeft bij zich | deelwoord
مسافر | msāfər | op reis;reiziger | deelwoord
كار | kār | reisbus, streekbus | zelfstandig naamwoord | Een stadsbus is «طوبيس».
باطو | baṭu | boot | zelfstandig naamwoord | Uit het Frans (*bateau*).
مينا | mīna | haven | zelfstandig naamwoord | | مرسى
حدود | ḥudūd | grens | zelfstandig naamwoord
ديوانة | dīwāna | douane | zelfstandig naamwoord
فيزا | viza | visum | zelfstandig naamwoord
روطار | ruṭār | vertraging | zelfstandig naamwoord | Uit het Frans (*retard*). | روتار
گيشي | gīši | loket | zelfstandig naamwoord | Uit het Frans (*guichet*). | كيشي
ألي روتور | ali-rutūr | retour | uitdrukking | Uit het Frans (*aller-retour*). | الي روتور;أليروتور
طريق السلامة | ṭrīq s-salāma | goede reis | uitdrukking
""")
gr = [
    gram("Nu bezig of onderweg: gāləs, jāy, rājəʿ",
        vb("""أنا جاي! | āna jāy! | Ik kom eraan! (een man)
سلمى گالسة حدا السرجم. | Salma gālsa ḥda s-sərjəm. | Salma zit bij het raam.
الدراري ناعسين. | d-drāri nāʿsīn. | De kinderen slapen."""),
        tekst("Voor *onderweg zijn, zitten, staan, slapen* en *aanhebben* gebruik je op dit moment geen *ka-*, maar het **deelwoord**. Het patroon: een lange **ā** na de eerste letter."),
        tabel(["Werkwoord", "Man", "Vrouw", "Groep"], [
            ["zitten", "گالس|gāləs", "گالسة|gālsa", "گالسين|gālsīn"], ["slapen", "ناعس|nāʿəs", "ناعسة|nāʿsa", "ناعسين|nāʿsīn"], ["terug", "راجع|rājəʿ", "راجعة|rājʿa", "راجعين|rājʿīn"], ["komen", "جاي|jāy", "جاية|jāyya", "جايين|jāyyīn"], ["gaan", "غادي|ġādi", "غادية|ġādya", "غاديين|ġādyīn"]], [1, 2, 3]),
        waarom("Een deelwoord is een bijvoeglijk naamwoord: het beschrijft hoe iemand er **nu bij zit**. Daarom krijgt het geen *ik* of *jij*, maar wel *-a* en *-īn*, net als *ʿəyyān*. Je kent het al zonder het te weten: *sākən* (wonend) en *xəddām* (werkend).")),
    gram("Het verschil met ka-",
        tabel(["Altijd, vaak (ka-)", "Nu (deelwoord)"], [
            ["كاننعس بكري|kannʿəs bəkri", "أنا ناعس|āna nāʿəs"], ["كانلبس الجلابة|kanlbəs j-jəllāba", "أنا لابس الجلابة|āna lābəs j-jəllāba"], ["كانمشي للسوق|kanmši l-s-sūq", "أنا غادي للسوق|āna ġādi l-s-sūq"]], [0, 1]),
        tekst("Links staat een **gewoonte**: *ik slaap vroeg, ik draag weleens een djellaba, ik ga (altijd) naar de markt*. Rechts zie je het nu gebeuren."),
        waarom("Bij *eten* en *schrijven* kan *ka-* ook *nu* betekenen: daar gebeurt iets. Bij *zitten, slapen, aanhebben* gebeurt er niets, het is een **toestand**. En *onderweg zijn* voelt voor het Darija ook als een toestand. Toestand is dus deelwoord."),
        letop("Zo snap je ook «غادي» beter. *āna ġādi* is *ik ben onderweg*, *āna ġādi nākul* is *ik ga eten*. Eerst was het lopen, daarna werd het de toekomst.")),
    gram("Niet: māši of ma…š",
        vb("""أنا ماشي ناعس! | āna māši nāʿəs! | Ik slaap niet!
هو ماشي جاي. | huwa māši jāy. | Hij komt niet."""),
        tekst("Een deelwoord ontken je zoals een bijvoeglijk naamwoord: met **«ماشي»**."),
        waarom("«ماشي» hoort bij wat iets of iemand **is**, «ما … ش» bij wat iemand **doet**. Het deelwoord zegt hoe iemand is."),
        letop("Bij *ġādi* als toekomst weet je al dat het «ما غاديش» is: daar is het een hulpwerkwoord geworden. Je hoort ook «ما جايش» voor *hij komt niet*.")),
    gram("Gesprek: een kaartje kopen",
        vb("""سلام، بغيت تيكي لمراكش، عافاك. | slām, bġīt tiki l-Mərrākəš, ʿāfāk. | Hallo, ik wil graag een kaartje naar Marrakesh.
ماشي ولا ألي روتور؟ | māši wəlla ali-rutūr? | Enkele reis of retour?
ألي روتور. فوقاش كايخرج التران؟ | ali-rutūr. fuqāš kayxrəj t-trān? | Retour. Hoe laat vertrekt de trein?
مع الجوج، ولكن فيه روطار د ربع ساعة. | mʿa j-jūj, walākin fīh ruṭār d rbəʿ sāʿa. | Om twee uur, maar hij heeft een kwartier vertraging.
ماشي مشكل. واش هاد البلاصة خاوية؟ | māši muškil. wāš had l-blāṣa xāwya? | Geen probleem. Is deze plaats vrij?
لا، واحد السيد گالس هنا. | la, wāḥəd s-siyyəd gāləs hna. | Nee, hier zit een meneer.
واخا، شكرا. طريق السلامة! | wāxxa, šukran. ṭrīq s-salāma! | Oké, bedankt. Goede reis!"""),
        letop("Hier is «ماشي» (*māši*) het deelwoord van *gaan*: *alleen heen*. Het klinkt net als «ماشي» van *niet*; de situatie maakt het duidelijk. «خاوي» (*xāwi*), vrouwelijk «خاوية», is *leeg, vrij*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "كار | reisbus\nباطو | boot\nحدود | grens\nديوانة | douane\nروطار | vertraging"),
        ko(BZ, "گالس | zit\nواقف | staat\nناعس | slaapt\nلابس | heeft aan\nراجع | onderweg terug"),
        lu(BZ, "أنا جاية", "Wie zegt dit?", ["een vrouw", "een man", "een groep"], "*jāyya*: vrouwelijk."),
        mk(D, "Iemand vertrekt op reis. Wat zeg je?", ["طريق السلامة", "بصحتك", "الله يشافيك"], "*Goede reis!*", x="طريق السلامة"),
    ]),
    ("Het deelwoord", [
        vv(BZ, "Geef het deelwoord van \"zitten\":", [("man", "گالس", "gāləs"), ("vrouw", "گالسة", "gālsa"), ("groep", "گالسين", "gālsīn")], "*-a* en *-īn*, zoals bij een bijvoeglijk naamwoord."),
        vv(BZ, "Geef het deelwoord van \"terugkomen\":", [("man", "راجع", "rājəʿ"), ("vrouw", "راجعة", "rājʿa"), ("groep", "راجعين", "rājʿīn")], "Lange *ā* na de eerste letter."),
        iv(BZ, "سكتو! البنت ___.", "Stil! Het meisje slaapt.", ["ناعسة", "كاتنعس", "ناعس"], "Nu, een toestand: het deelwoord.", x="ناعس"),
        iv(BZ, "شكون هاد السيد اللي ___ كاسكيطة؟", "Wie is die meneer die een pet op heeft?", ["لابس", "لابسة", "راكب"], "Hij heeft aan: *lābəs*.", x="لابس"),
        mk(BZ, "Welke zin gaat over **nu**?", ["أنا غادي للخدمة", "كانمشي للخدمة", "مشيت للخدمة"], "*Ik ben onderweg.*", x="غادي"),
        mk(BZ, "Hoe zeg je \"Ze slaapt niet\"?", ["ماشي ناعسة", "ما ناعسة", "ما نعستش"], "Deelwoord: «ماشي». «ما نعستش» is *ik sliep niet*.", x="ناعس"),
    ]),
    ("Op reis", [
        lu(V, "التران فيه روطار د نص ساعة", "Hoeveel vertraging?", ["een half uur", "een kwartier", "een uur"], "*nəṣṣ sāʿa*."),
        iv(V, "شري التيكي من ___.", "Koop het kaartje bij het loket.", ["الگيشي", "الباطو", "الحدود"], "«گيشي»: loket.", x="گيشي"),
        od(BZ, "De reizigers staan voor de bus.", "المسافرين واقفين قدام الكار.", "Groep: *-īn*.", ["قدام الكار. المسافرين واقفين"]),
        od(BZ, "We zijn onderweg terug uit Spanje met de boot.", "حنا راجعين من إسپانيا ف الباطو.", "«راجعين من»: terug uit.", ["حنا راجعين ف الباطو. من إسپانيا"]),
    ]),
    ("Vertalen", [
        an(BZ, "فين نتا؟ — أنا راكب ف الطوبيس.", "fīn nta? — āna rākəb f ṭ-ṭūbīs.", ["waar ben {je/jij}? {—/-/ } ik zit in de bus", "waar ben {je/jij}? ik zit in de bus"], "«راكب»: in een voertuig zitten.", x="راكب"),
        an(BZ, "هاز باليزة كبيرة.", "hāzz bālīza kbīra.", ["{hij/ik} {draagt/draag} een grote koffer", "hij heeft een grote koffer bij zich"], "«هاز»: dragen, bij je hebben.", x="هاز"),
        na(BZ, "Ik kom eraan! (een man)", "{/أنا }جاي", "*āna jāy*.", x="جاي"),
        na(BZ, "De kinderen slapen. (nu)", "{الدراري/الولاد} ناعسين", "*d-drāri nāʿsīn*.", x="ناعس"),
        na(V, "Ik wil een retour naar Fes.", "{/أنا }بغيت {/تيكي }{ألي روتور/اليروتور} {لفاس/ل فاس}", "*bġīt ali-rutūr l-Fās*.", x="ألي روتور"),
    ]),
    ("Zelf spreken", [spreek(BZ, "Beschrijf hardop een perron of een foto met mensen: wie zit, staat, slaapt, komt aan, wat hebben ze aan en bij zich? Koop daarna een kaartje.",
        """واحد المرا گالسة ولابسة جلابة زرقة. راجلها واقف وهاز الباليزة. | wāḥəd l-mra gālsa u lābsa jəllāba zərqa. rājəlha wāqəf u hāzz l-bālīza. | Een vrouw zit en heeft een blauwe djellaba aan. Haar man staat en draagt de koffer.
بغيت جوج تيكيات لطنجة. فوقاش كايوصل التران؟ | bġīt jūj tikiyāt l-Ṭanja. fuqāš kaywṣəl t-trān? | Ik wil twee kaartjes naar Tanger. Hoe laat komt de trein aan?""",
        ["Ik gebruikte minstens zes deelwoorden.", "Ik gaf ze *-a* of *-īn* waar dat moest.", "Ik zei wat mensen aanhebben.", "Ik kocht een kaartje en vroeg naar de tijd."],
        "Een druk station is de beste oefenplek: beschrijf in je hoofd iedereen die je ziet.")]),
]
toets = [
    ko(V, "مينا | haven\nفيزا | visum\nمسافر | reiziger\nنازل | stapt uit\nگيشي | loket"),
    mk(BZ, "Wat betekent «أنا راجع»?", ["Ik ben onderweg terug.", "Ik ben teruggekomen.", "Ik ga vaak terug."], "Een deelwoord: nu onderweg.", x="راجع"),
    mk(BZ, "Welke zin is een gewoonte?", ["كانلبس سباط كحل", "أنا لابس سباط كحل", "غادي نلبس سباط كحل"], "*Ka-* bij een gewoonte.", x="لابس"),
    mk(BZ, "Een groep vrienden is onderweg. Wat zeggen ze?", ["حنا جايين", "حنا جاي", "حنا كانجيو"], "Groep: *jāyyīn*.", x="جاي"),
    mk(BZ, "Hoe ontken je een deelwoord?", ["met *māši*", "met *ma … š*", "met *la*"], "Zoals bij een bijvoeglijk naamwoord."),
    lu(BZ, "الراجل ناعس والمرا واقفة", "Wat hoor je?", ["De man slaapt en de vrouw staat.", "De man staat en de vrouw slaapt.", "De man slaapt en de vrouw zit."], "*nāʿəs … wāqfa*."),
    lu(V, "الكار كايوصل مع التسعود ونص", "Hoe laat komt de bus aan?", ["half tien", "half negen", "negen uur"], "*Negen en een half* is half tien."),
    iv(BZ, "مي ___ حدا با.", "Mijn moeder zit naast mijn vader.", ["گالسة", "گالس", "گالسين"], "Vrouw: *-a*.", x="گالس"),
    vv(BZ, "Geef het deelwoord van \"komen\":", [("man", "جاي", "jāy"), ("vrouw", "جاية", "jāyya"), ("groep", "جايين", "jāyyīn")], "*jāy, jāyya, jāyyīn*."),
    od(BZ, "Wie is dat meisje dat een groene jurk aanheeft?", "شكون ديك البنت اللي لابسة كسوة خضرة؟", "«اللي» is hier *die, dat*."),
    an(V, "سولونا ف الديوانة شنو هازين ف الباليزة.", "səwwlūna f d-dīwāna šnu hāzzīn f l-bālīza.", ["{bij de douane vroegen ze ons/ze vroegen ons bij de douane/bij de douane hebben ze ons gevraagd/ze hebben ons bij de douane gevraagd} wat {we/wij} in {de/onze} koffer {hadden/hebben/dragen}"], "*hāzzīn*: bij ons hebben.", x="ديوانة"),
    na(BZ, "Zij komt eraan.", "{/هي }جاية", "*hiya jāyya*.", x="جاية"),
    na(V, "Goede reis!", "{طريق السلامة/بالسلامة}", "*ṭrīq s-salāma*.", x="طريق السلامة"),
]
les(1, 4, "L43", "Reizen", "Een kaartje kopen en een reis beschrijven", ["zeggen dat iemand onderweg is, zit, staat of slaapt.", "beschrijven wat iemand aanheeft en bij zich heeft.", "een kaartje kopen."], wd, gr, oef, toets)

# ───────────────────────────── L44 ─────────────────────────────
wd = woorden(1, 4, "L44", """
الجو | j-jəww | het weer | zelfstandig naamwoord
الصهد | ṣ-ṣəhd | de hitte | zelfstandig naamwoord
البرد | l-bərd | de kou | zelfstandig naamwoord
كاتصب الشتا | katṣəbb š-šta | het regent | uitdrukking | Letterlijk: *de regen giet*. | الشتا كاتصب;كاطيح الشتا
الشمس طالعة | š-šəms ṭālʿa | de zon schijnt | uitdrukking | Letterlijk: *de zon is opgekomen*.
ريح | rīḥ | wind | zelfstandig naamwoord
تلج | təlj | sneeuw, ijs | zelfstandig naamwoord
سحاب | sḥāb | wolken | zelfstandig naamwoord
ضبابة | ḍbāba | mist | zelfstandig naamwoord
رعد | rʿəd | donder, onweer | zelfstandig naamwoord
برق | bərq | bliksem | zelfstandig naamwoord
رطوبة | rṭūba | vocht, luchtvochtigheid | zelfstandig naamwoord
درجة | dərja | graad | zelfstandig naamwoord | Meervoud: «درجات» (*dərjāt*).
فصل | fəṣl | seizoen | zelfstandig naamwoord | Meervoud: «فصول» (*fṣūl*).
الشتوة | š-šətwa | de winter | zelfstandig naamwoord
الربيع | r-rbīʿ | de lente | zelfstandig naamwoord
الخريف | l-xrīf | de herfst | zelfstandig naamwoord
مضل | mḍəll | paraplu, parasol | zelfstandig naamwoord | | باراسول
گمرة | gəmra | maan | zelfstandig naamwoord | | قمرة
نجوم | njūm | sterren | zelfstandig naamwoord (meervoud) | Eén: «نجمة» (*nəjma*).
""")
gr = [
    gram("Het weer zonder 'het'",
        vb("""كاين الصهد اليوم. | kāyn ṣ-ṣəhd l-yūm. | Het is heet vandaag.
كاتصب الشتا. | katṣəbb š-šta. | Het regent.
الجو زوين. | j-jəww zwīn. | Het is mooi weer."""),
        tekst("In het Nederlands doet *het* bij het weer niets: *het regent*. Wie regent er dan? Het Darija heeft zo'n leeg woordje niet. Je kiest uit drie manieren:"),
        tabel(["Manier", "Darija", "Nederlands"], [
            ["er is …", "كاين الصهد|kāyn ṣ-ṣəhd", "het is heet"], ["er is …", "كاين الريح|kāyn r-rīḥ", "het waait"], ["iets doet iets", "كاتصب الشتا|katṣəbb š-šta", "het regent"], ["iets doet iets", "كايطيح التلج|kayṭīḥ t-təlj", "het sneeuwt"], ["het weer is …", "الجو بارد|j-jəww bārəd", "het is koud"]], [1]),
        waarom("Elke zin heeft een echt onderwerp: de hitte **is er**, de regen **giet**, de sneeuw **valt**, het weer **is** koud. Zoek dus steeds het ding dat er is of iets doet."),
        letop("«شتا» is vrouwelijk (*kat-ṣəbb*), «تلج» mannelijk (*kay-ṭīḥ*).")),
    gram("Koud: het weer, het water of ik?",
        tabel(["Darija", "Nederlands"], [
            ["الجو بارد|j-jəww bārəd", "het is koud (weer)"], ["كاين البرد|kāyn l-bərd", "het is koud (buiten)"], ["الما بارد|l-ma bārəd", "het water is koud"], ["فيا البرد|fiyya l-bərd", "ik heb het koud"]], [0]),
        waarom("*Bārəd* beschrijft een ding, *l-bərd* is de kou zelf. Die kou kan **er zijn** (*kāyn*) of **in jou zitten** (*fiyya*), net als honger en dorst uit les 12."),
        letop("Over jezelf zeg je nooit «أنا بارد»: dat betekent dat je een koele, saaie persoon bent.")),
    gram("Was, wordt en warmer dan",
        vb("""البارح كان الصهد. | l-bārəḥ kān ṣ-ṣəhd. | Gisteren was het heet.
غدا غادي تصب الشتا. | ġədda ġādi tṣəbb š-šta. | Morgen gaat het regenen.
اليوم سخن من البارح. | l-yūm sxən mən l-bārəḥ. | Vandaag is het warmer dan gisteren.
كايبان ليا غادي يطيح التلج. | kaybān liya ġādi yṭīḥ t-təlj. | Het lijkt me dat het gaat sneeuwen."""),
        tekst("Alle tijden werken gewoon door: *kāyn* wordt **kān** in het verleden, *katṣəbb* wordt **ṣəbbat** (*het heeft geregend*: «صبات الشتا») en **ġādi tṣəbb** in de toekomst."),
        waarom("Ook «كايبان ليا» (*het lijkt me*) en «خاص» (*het moet, het is nodig*) zijn zinnen zonder persoon. Letterlijk: *het verschijnt aan mij*. Zo geef je voorzichtig je mening.")),
    gram("Gesprek: bellen met Marokko",
        vb("""كيفاش الجو عندكم؟ | kīfāš j-jəww ʿəndkum? | Wat voor weer is het bij jullie?
خايب! كاتصب الشتا وكاين الريح. وعندكم؟ | xāyb! katṣəbb š-šta u kāyn r-rīḥ. u ʿəndkum? | Slecht! Het regent en het waait. En bij jullie?
الشمس طالعة، تلاتين درجة! | š-šəms ṭālʿa, tlātīn dərja! | De zon schijnt, dertig graden!
يا سلام! أنا فيا البرد دابا. | ya salām! āna fiyya l-bərd dāba. | Heerlijk! Ik heb het nu koud.
أجيو عندنا ف الربيع، الجو كايكون زوين بزاف. | ājiw ʿəndna f r-rbīʿ, j-jəww kaykūn zwīn bəzzāf. | Kom in de lente naar ons toe, dan is het weer heel mooi.
إن شاء الله! ما تنساوش الكسكسو! | n šāʾ ḷḷāh! ma tənsāwš l-ksəksu! | Hopelijk! Vergeet de couscous niet!"""),
        letop("«كايكون» (*kaykūn*) is *is meestal*. Gebruik het voor hoe iets elk jaar of vaak is; voor nu laat je *zijn* weg.")),
]
oef = [
    ("Woorden herkennen", [
        ko(WE, "ريح | wind\nتلج | sneeuw\nسحاب | wolken\nضبابة | mist\nبرق | bliksem"),
        ko(WE, "الشتوة | de winter\nالربيع | de lente\nالخريف | de herfst\nصيف | zomer\nفصل | seizoen"),
        lu(WE, "كاتصب الشتا", "Wat hoor je?", ["Het regent.", "Het sneeuwt.", "Het waait."], "Je hoorde *katṣəbb š-šta*."),
        mk(WE, "Wat neem je mee als het regent?", ["مضل", "نجوم", "گمرة"], "Een paraplu.", x="مضل"),
    ]),
    ("Zinnen zonder persoon", [
        iv(WE, "___ الريح برا.", "Het waait buiten.", ["كاين", "كاينة", "هو"], "*Er is wind*; «ريح» neemt hier «كاين».", x="ريح"),
        iv(WE, "ف هولندا ___ التلج ف الشتوة.", "In Nederland sneeuwt het in de winter.", ["كايطيح", "كايصب", "كايهضر"], "Sneeuw *valt*.", x="تلج"),
        iv(WE, "ف الصيف كاين ___ ف مراكش.", "In de zomer is het heet in Marrakesh.", ["الصهد", "التلج", "الضبابة"], "«الصهد»: hitte.", x="الصهد"),
        mk(WE, "Hoe zeg je \"Ik heb het koud\"?", ["فيا البرد", "أنا بارد", "الجو بارد"], "De kou zit *in mij*.", x="البرد"),
        mk(WE, "Wat betekent «كايبان ليا»?", ["het lijkt me", "het bevalt me", "het doet me pijn"], "*Het verschijnt aan mij.*"),
        lu(WE, "الجو بارد ولكن الشمس طالعة", "Wat voor weer is het?", ["koud en zonnig", "warm en zonnig", "koud en bewolkt"], "*bārəd … š-šəms ṭālʿa*."),
    ]),
    ("Gisteren, morgen, warmer", [
        iv(WE, "البارح ___ الضبابة ف الطريق.", "Gisteren was er mist op de weg.", ["كانت", "كاينة", "غادي"], "«ضبابة» is vrouwelijk.", x="ضبابة"),
        iv(WE, "خود المضل، ___ تصب الشتا.", "Neem de paraplu, het gaat regenen.", ["غادي", "كانت", "باش"], "Toekomst: «غادي».", x="مضل"),
        od(WE, "In de herfst is Nederland kouder dan Marokko.", "ف الخريف هولندا برد من المغرب.", "*Kouder dan*: «برد من» (*brəd mən*).", ["هولندا برد من المغرب ف الخريف."]),
        od(WE, "Gisteren heeft het de hele dag geregend.", "البارح صبات الشتا النهار كامل.", "*ṣəbbat*: zij goot.", ["صبات الشتا البارح النهار كامل.", "البارح النهار كامل صبات الشتا."]),
    ]),
    ("Vertalen", [
        an(WE, "ف الليل كانو النجوم والگمرة زوينين.", "f l-līl kānu n-njūm u l-gəmra zwīnīn.", ["{'s nachts/in de nacht/s nachts} waren de sterren en de maan mooi"], "«النجوم»: de sterren.", x="نجوم"),
        an(WE, "شمن فصل كايعجبك؟", "šmən fəṣl kayʿəjbək?", ["welk seizoen {vind je leuk/vind jij leuk/bevalt je/vind je mooi/vind je het leukst/vind je fijn}?", "van welk seizoen {houd/hou} {je/jij}?"], "«شمن»: welk.", x="فصل"),
        na(WE, "Het regent.", "{كاتصب الشتا/الشتا كاتصب/كاطيح الشتا/كاتطيح الشتا}", "*katṣəbb š-šta*.", x="كاتصب الشتا"),
        na(WE, "Het is mooi weer.", "الجو {زوين/مزيان}", "*j-jəww zwīn*.", x="الجو"),
        na(WE, "Gisteren was het heet.", ["البارح {كان/كان فيه} {الصهد/سخون}", "كان الصهد البارح", "البارح كان الجو سخون", "الجو كان سخون البارح"], "*l-bārəḥ kān ṣ-ṣəhd*.", x="الصهد"),
    ]),
    ("Zelf spreken", [spreek(WE, "Doe hardop het weerbericht voor gisteren, vandaag en morgen, in Nederland en in Marokko. Vertel daarna welk seizoen je het leukst vindt en waarom.",
        """البارح كان الجو خايب، اليوم الشمس طالعة وغدا غادي يكون الريح. | l-bārəḥ kān j-jəww xāyb, l-yūm š-šəms ṭālʿa u ġədda ġādi ykūn r-rīḥ. | Gisteren was het slecht weer, vandaag schijnt de zon en morgen gaat het waaien.
كايعجبني الربيع، حيت ماشي بارد وماشي سخون. | kayʿjəbni r-rbīʿ, ḥīt māši bārəd u māši sxūn. | Ik houd van de lente, omdat het niet koud en niet heet is.""",
        ["Ik gebruikte *kāyn, kān* en *ġādi ykūn*.", "Ik zei dat het regent, waait of sneeuwt.", "Ik noemde een temperatuur in graden.", "Ik vergeleek twee dagen of landen."],
        "Vraag bij elk telefoongesprek met Marokko eerst naar het weer. Het is de makkelijkste opening die er is.")]),
]
toets = [
    ko(WE, "رعد | donder\nرطوبة | vocht\nدرجة | graad\nگمرة | maan\nمضل | paraplu"),
    mk(WE, "In welk seizoen valt «يناير» in Marokko?", ["الشتوة", "الصيف", "الربيع"], "Januari is winter.", x="الشتوة"),
    mk(WE, "Hoe zeg je \"Het waait\"?", ["كاين الريح", "كايريح", "هو الريح"], "*Er is wind.*", x="ريح"),
    mk(WE, "Wat betekent «الما بارد»?", ["Het water is koud.", "Ik heb het koud.", "Het is koud weer."], "*Bārəd* beschrijft een ding.", x="بارد"),
    mk(WE, "Hoe zeg je \"Vandaag is het warmer dan gisteren\"?", ["اليوم سخن من البارح", "اليوم سخون من البارح", "البارح سخن من اليوم"], "Vergelijken: korte vorm + «من».", x="سخون"),
    lu(WE, "غدا غادي يطيح التلج", "Wat hoor je?", ["Morgen gaat het sneeuwen.", "Morgen gaat het regenen.", "Gisteren sneeuwde het."], "*t-təlj*: de sneeuw."),
    lu(WE, "كاين البرق والرعد، سد السرجم", "Wat voor weer is het?", ["onweer", "mist", "hitte"], "*l-bərq u r-rʿəd*."),
    iv(WE, "البارح ___ الصهد بزاف.", "Gisteren was het heel heet.", ["كان", "كاين", "غادي"], "Verleden van *kāyn*: «كان».", x="الصهد"),
    iv(WE, "ما ___ الشمس اليوم.", "Er is vandaag geen zon.", ["كايناش", "كانتش", "عندهاش"], "«شمس» is vrouwelijk: *ma kāynāš*.", x="شمس"),
    od(WE, "Morgen gaat het regenen, neem de paraplu mee.", "غدا غادي تصب الشتا، جيب معاك المضل.", "Toekomst en opdracht."),
    an(WE, "ملي كاتصب الشتا كانبقى ف الدار.", "məlli katṣəbb š-šta kanbqa f d-dār.", ["{als/wanneer} het regent{,/} blijf ik {thuis/in huis}", "ik blijf thuis {als/wanneer} het regent"], "«ملي»: als, wanneer.", x="كاتصب الشتا"),
    na(WE, "Het is koud vandaag.", ["{الجو بارد/كاين البرد} اليوم", "اليوم {الجو بارد/كاين البرد/بارد}"], "*kāyn l-bərd l-yūm*.", x="البرد"),
    na(WE, "De zon schijnt.", "الشمس {طالعة/كاينة}", "*š-šəms ṭālʿa*.", x="الشمس طالعة"),
]
les(1, 4, "L44", "Het weer en de seizoenen", "Over het weer praten", ["zeggen wat voor weer het is, was en wordt.", "de seizoenen noemen en vergelijken.", "voorzichtig mijn mening geven met *kaybān liya*."], wd, gr, oef, toets)

# ───────────────────────────── H11 ─────────────────────────────
gr = [
    gram("Overzicht: tellen",
        tabel(["Aantal", "Dingen en mensen", "Jaren"], [
            ["1", "ولد واحد|wəld wāḥəd", "عام|ʿām"], ["2", "جوج د الولاد|jūj d l-wlād", "عامين|ʿāmayn"], ["3 – 10", "خمسة د الولاد|xəmsa d l-wlād", "خمس سنين|xəms snīn"], ["11 en meer", "عشرين ولد|ʿəšrīn wəld", "عشرين عام|ʿəšrīn ʿām"]], [1, 2]),
        waarom("Eén gedachte verklaart de hele tabel: kleine aantallen zie je als losse dingen (meervoud), grote aantallen als een getal met een etiket (enkelvoud). Twee heeft bij tijd nog zijn eigen vorm.")),
    gram("Overzicht: hoe iets is, nu",
        tabel(["Wat?", "Voorbeeld", "Niet"], [
            ["eigenschap", "هو عيان|huwa ʿəyyān", "ماشي عيان|māši ʿəyyān"], ["toestand, onderweg", "هو گالس|huwa gāləs", "ماشي گالس|māši gāləs"], ["er is, weer", "كاين الريح|kāyn r-rīḥ", "ما كاينش الريح|ma kāynš r-rīḥ"], ["handeling", "كاياكل|kayākul", "ما كاياكلش|ma kayākulš"]], [1, 2]),
        waarom("Boven staat wat iemand **is**: *māši*. Onder wat er is of gebeurt: *ma … š*. Vraag jezelf af: is dit een beschrijving of een gebeurtenis?")),
    gram("Een volledig gesprek",
        vb("""ألو، فين نتوما؟ | ʾalu, fīn ntuma? | Hallo, waar zijn jullie?
حنا راكبين ف الكار، جايين عندكم. | ḥna rākbīn f l-kār, jāyyīn ʿəndkum. | We zitten in de bus, we komen naar jullie toe.
والدراري؟ | u d-drāri? | En de kinderen?
ناعسين بتلاتة. كاين الصهد ف الكار! | nāʿsīn b-tlāta. kāyn ṣ-ṣəhd f l-kār! | Ze slapen alle drie. Het is heet in de bus!
شحال غادي تبقاو عندنا؟ | šḥāl ġādi təbqāw ʿəndna? | Hoelang blijven jullie bij ons?
يومين ولا تلت يام. العرس نهار عشرين غشت. | yūmayn wəlla tlət yyām. l-ʿərs nhār ʿəšrīn ġušt. | Twee of drie dagen. De bruiloft is op 20 augustus.
مرحبا بيكم! أنا واقف قدام المحطة، لابس قميجة بيضة. | mərḥba bīkum! āna wāqəf qəddām l-məḥəṭṭa, lābəs qmijja biḍa. | Welkom! Ik sta voor het station, ik heb een wit overhemd aan."""),
        letop("Bij dagen gaat het net als bij jaren: «يومين», «تلت يام» (*tlət yyām*), «عشرين يوم». En «بتلاتة» (*b-tlāta*) is *met z'n drieën, alle drie*.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(MV, "كراسا | stoelen\nحوانت | winkels\nسراول | broeken\nوراق | papieren\nبيبان | deuren"),
        ko(V, "شتنبر | september\nسحاب | wolken\nمينا | haven\nتاريخ | datum\nگيشي | loket"),
        lu(BZ, "العيالات واقفين والرجال گالسين", "Wat hoor je?", ["De vrouwen staan en de mannen zitten.", "De mannen staan en de vrouwen zitten.", "De vrouwen staan en de kinderen zitten."], "*l-ʿyālāt wāqfīn … r-rjāl gālsīn*."),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["باطو", "الربيع", "الخريف"], "«باطو» is een boot; de andere twee zijn seizoenen.", x="باطو"),
    ]),
    ("Aantallen en leeftijden", [
        iv(AA, "ف الزنقة كاينين ربعة د ___.", "In de straat zijn vier winkels.", ["الحوانت", "الحانوت", "حانوت"], "3 tot en met 10: meervoud.", x="حوانت"),
        iv(AA, "ف هاد الدوار كاينين خمسين ___.", "In dit dorp zijn vijftig huizen.", ["دار", "ديور", "الديور"], "Vanaf 11: enkelvoud.", x="ديور"),
        iv(DT, "بنت ختي عندها تلت ___.", "Mijn nichtje is drie.", ["سنين", "عام", "شهرين"], "3 tot en met 10: «سنين».", x="سنين"),
        vv(MV, "Geef het meervoud:", [("مدينة", "مدن", "mudun"), ("مشكل", "مشاكل", "mašākil"), ("كرسي", "كراسا", "krāsa")], "Vanbinnen veranderen."),
        lu(DT, "تزاديت ف تسعود دجنبر", "Wanneer is deze persoon geboren?", ["9 december", "19 december", "9 november"], "*tsʿūd dujanbir*."),
    ]),
    ("Nu, onderweg en het weer", [
        iv(BZ, "سلمى، فين نتي؟ — أنا ___!", "Salma, waar ben je? — Ik kom eraan!", ["جاية", "جاي", "كانجي"], "Een vrouw, nu onderweg.", x="جاية"),
        mk(BZ, "Welke zin is goed?", ["هي ماشي ناعسة", "هي ما ناعسة", "هي ما كاينش ناعسة"], "Deelwoord: «ماشي».", x="ناعس"),
        od(WE, "Het is koud en ik heb geen jas aan.", "كاين البرد وأنا ماشي لابس الجاكيطة.", "«ماشي» + deelwoord."),
        od(BZ, "De chauffeur staat naast de bus.", "الشيفور واقف حدا الكار.", "Eén man: *wāqəf*.", ["حدا الكار. الشيفور واقف"]),
        lu(WE, "ف مارس كاتصب الشتا بزاف", "Wat hoor je?", ["In maart regent het veel.", "In mei regent het veel.", "In maart sneeuwt het veel."], "*f mārs*."),
    ]),
    ("Vertalen", [
        an(AA, "شحال د الناس جاو للحفلة؟", "šḥāl d n-nās jāw l-l-ḥəfla?", ["hoeveel mensen {kwamen/zijn} {/er }naar het feest{/ gekomen}?"], "«شحال د»: hoeveel.", x="حفلة"),
        an(DT, "كنت ف المغرب هادي عامين.", "kunt f l-məġrib hādi ʿāmayn.", ["ik was {twee/2} jaar geleden in Marokko", "{twee/2} jaar geleden was ik in Marokko"], "«هادي عامين»: twee jaar geleden.", x="عامين"),
        na(MV, "De huizen zijn klein.", "الديور صغار", "*d-dyūr ṣġār*.", x="ديور"),
        na(BZ, "We zijn onderweg terug.", "{/حنا }راجعين", "*ḥna rājʿīn*.", x="راجع"),
        na(WE, "Het waait vandaag.", ["{كاين/كاينة} الريح اليوم", "اليوم {كاين/كاينة} الريح"], "*kāyn r-rīḥ l-yūm*.", x="ريح"),
    ]),
    ("Zelf spreken", [spreek(D, "Bel hardop (gespeeld) een vriend terwijl je op reis bent: waar je zit, wie erbij zijn en wat ze doen, wat voor weer het is, wanneer je aankomt en hoelang je blijft.",
        """ألو! أنا راكب ف التران، راجع من فاس. الدراري گالسين حدايا. | ʾalu! āna rākəb f t-trān, rājəʿ mən Fās. d-drāri gālsīn ḥdāya. | Hallo! Ik zit in de trein, ik ben op de terugweg uit Fes. De kinderen zitten naast me.
كاتصب الشتا هنا. غادي نوصلو مع الخمسة ونبقاو تلت يام. | katṣəbb š-šta hna. ġādi nwəṣlu mʿa l-xəmsa u nbqāw tlət yyām. | Het regent hier. We komen om vijf uur aan en blijven drie dagen.""",
        ["Ik gebruikte vier deelwoorden.", "Ik vertelde over het weer.", "Ik gebruikte een aantal met *d l-* of *snīn / yyām*.", "Ik noemde een datum of tijd."],
        "Bel eens echt iemand, al is het voor één minuut. Bellen is moeilijker dan praten, want je ziet geen gezicht.")]),
]
toets = [
    ko(V, "حدود | grens\nنجوم | sterren\nعيالات | vrouwen\nروطار | vertraging\nيوليوز | juli"),
    mk(MV, "Wat is het meervoud van «كاس»?", ["كيسان", "كاسات", "كوس"], "*kās → kīsān*.", x="كيسان"),
    mk(AA, "Welke vorm is goed?", ["ستة د الكلاب", "ستة د الكلب", "ستة كلب"], "3 tot en met 10: «د» + lidwoord + meervoud.", x="كلاب"),
    mk(DT, "Hoe zeg je \"twee jaar geleden\"?", ["هادي عامين", "من هنا عامين", "عامين غدا"], "«هادي»: geleden; «من هنا»: over.", x="عامين"),
    mk(BZ, "Wat past bij \"nu\"?", ["أنا لابس جلابة", "كانلبس جلابة", "لبست جلابة"], "Een toestand: het deelwoord.", x="لابس"),
    lu(AA, "عندي ستة د الخوت", "Hoeveel broers en zussen?", ["zes", "drie", "zeven"], "*sətta*: zes."),
    lu(WE, "الجو سخون، ربعين درجة", "Hoe warm is het?", ["40 graden", "14 graden", "30 graden"], "*rəbʿīn dərja*."),
    iv(MV, "شرينا كراسا ___.", "We hebben nieuwe stoelen gekocht.", ["جداد", "جديد", "جديدة"], "Meervoud: *jdād*.", x="جداد"),
    iv(BZ, "الدراري ___ قدام التلفازة.", "De kinderen zitten voor de televisie.", ["گالسين", "گالس", "گالسة"], "Groep: *-īn*.", x="گالس"),
    vv(DT, "Geef het tweetal:", [("شهر", "شهرين", "šəhrayn"), ("ألف", "ألفين", "ʾalfayn"), ("عام", "عامين", "ʿāmayn")], "*-ayn*."),
    vv(BZ, "Geef het deelwoord van \"slapen\":", [("man", "ناعس", "nāʿəs"), ("vrouw", "ناعسة", "nāʿsa"), ("groep", "ناعسين", "nāʿsīn")], "Lange *ā*."),
    od(DT, "Mijn opa is geboren in de winter, in januari.", "جدي تزاد ف الشتوة، ف يناير.", "*tzād*: hij is geboren.", ["ف الشتوة، جدي تزاد ف يناير."]),
    an(WE, "ما كايناش الشمس، كاين غير السحاب.", "ma kāynāš š-šəms, kāyn ġīr s-sḥāb.", ["er is geen zon{,/} {er zijn alleen wolken/alleen wolken/er is alleen bewolking}"], "«غير»: alleen.", x="سحاب"),
    na(DT, "Hij is vijf.", "{/هو }{عندو/ف عمرو} {خمس/خمسة د} {سنين/السنين}", "*ʿəndu xəms snīn*.", x="سنين"),
]
les(1, 4, "H11", "Herhaling blok 11", "Meervoud, aantallen, onderweg en het weer", ["tellen met het goede meervoud.", "zeggen wat iemand nu doet of aanheeft.", "over data, leeftijd en het weer praten."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 41 tot en met 44 in je flashcards, telkens enkelvoud en meervoud samen.")
