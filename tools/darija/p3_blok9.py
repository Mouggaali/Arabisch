"""Darija, jaar 1 periode 3 blok 9: L33 t/m L36, H09 en PT3.  Gebruik: py tools/darija/p3_blok9.py (na werkwoorden_p3.py)"""
from dlib import *
tags(da_toekomst="Toekomst", da_kaal="Kaal werkwoord na willen, kunnen en moeten", da_gebiedend="Opdrachten en verboden", da_weg="De weg en de taxi")
V, D, Q, TD, PL, PR = "da-woorden", "da-gesprek", "da-vragen", "da-tijd", "da-plaats", "da-prijzen"
VT, NV, VR, VE, ZW, LI, DO = "da-verleden", "da-niet-verleden", "da-vroeger", "da-vertellen", "da-zwak", "da-lichaam", "da-dokter"
TK, KA, GB, WG = "da-toekomst", "da-kaal", "da-gebiedend", "da-weg"

# ───────────────────────────── L33 ─────────────────────────────
wd = woorden(1, 3, "L33", """
غادي | ġādi | gaan (zal, toekomst) | hulpwoord | Voor alle personen goed. In snelle spraak: «غا» (*ġa*). | غا
غادية | ġādya | gaan (zal, over een vrouw) | hulpwoord | Mag, maar «غادي» is ook goed.
غاديين | ġādyīn | gaan (zullen, over een groep) | hulpwoord | Mag, maar «غادي» is ook goed.
ما غاديش | ma ġādīš | gaat niet, zal niet | hulpwoord | | ماغاديش
إن شاء الله | n šāʾ ḷḷāh | hopelijk, als God het wil | uitdrukking | Hoort bij bijna elk plan. | نشالله;ان شاء الله;انشاء الله
بعد غدا | bəʿd ġədda | overmorgen | bijwoord
السيمانة الجاية | s-sīmāna j-jāyya | volgende week | uitdrukking | Letterlijk: *de komende week*.
العام الجاي | l-ʿām j-jāy | volgend jaar | uitdrukking
من دابا شوية | mən dāba šwiyya | straks, over een poosje | uitdrukking | Letterlijk: *vanaf nu een beetje*.
مستقبل | mustaqbəl | toekomst | zelfstandig naamwoord
مشروع | məšrūʿ | plan, project | zelfstandig naamwoord
عرضة | ʿərḍa | uitnodiging, etentje | zelfstandig naamwoord
قراية | qrāya | studie, school | zelfstandig naamwoord | Familie van «كانقرا».
نسافر | nsāfər | (dat) ik reis | werkwoord | Kale vorm, na «غادي» of «بغيت».
نزور | nzūr | (dat) ik bezoek | werkwoord
نبدا | nəbda | (dat) ik begin | werkwoord
نتزوج | nətzəwwəj | (dat) ik trouw | werkwoord | Familie van «مزوج».
نتعلم | nətʿəlləm | (dat) ik leer | werkwoord
نبدل | nbəddəl | (dat) ik verander, wissel | werkwoord
ندوز | ndūz | (dat) ik langskom, doorbreng | werkwoord
""")
gr = [
    gram("Ik ga: ġādi + kaal werkwoord",
        vb("""غدا غادي نمشي للبحر. | ġədda ġādi nəmši l-l-bḥər. | Morgen ga ik naar het strand.
شنو غادي ديري السيمانة الجاية؟ | šnu ġādi ddīri s-sīmāna j-jāyya? | Wat ga je volgende week doen? (tegen een vrouw)
كريم غادي يجي مع التمنية. | Karīm ġādi yji mʿa t-tmənya. | Karim komt om acht uur."""),
        tekst("De toekomst maak je met **«غادي»** en het werkwoord **zonder ka-**. De persoonsletter blijft wel staan:"),
        tabel(["Wie", "Heden", "Toekomst"], [[a[0], a[1], b[1]] for a, b in zip(vtabel("msha", "ana nta nti huwa hiya hna ntuma huma", "heden", False), vtabel("msha", "ana nta nti huwa hiya hna ntuma huma", "toekomst", False))], [1, 2]),
        waarom("«غادي» betekent letterlijk *gaande*. Het Nederlands doet precies hetzelfde: *ik ga eten*. En waarom geen *ka-*? *Ka-* is het seintje dat iets nu gebeurt. Een plan gebeurt nog niet, dus dat seintje past er niet bij."),
        letop("Er is een **ə** bij gekomen: *kan-mši*, maar *nə-mši*. Zonder *ka-* staan er anders drie medeklinkers op een rij. Voor een lange klinker hoeft dat niet: *kan-šūf → n-šūf*.")),
    gram("Niet gaan: ma ġādīš",
        vb("""ما غاديش نخدم غدا. | ma ġādīš nəxdəm ġədda. | Ik ga morgen niet werken.
سلمى ما غاديش تجي للعرس. | Salma ma ġādīš tji l-l-ʿərs. | Salma komt niet naar de bruiloft."""),
        tekst("De sandwich gaat om «غادي», **niet** om het werkwoord. Het werkwoord erachter blijft zoals het is."),
        waarom("«ما … ش» pakt altijd het eerste woord in dat de tijd draagt: in het heden *ka-…*, in het verleden het werkwoord zelf, bij vroeger *kān* en hier *ġādi*. Zoek dus het tijdwoord en pak dat in."),
        letop("Je hoort ook «ماغانمشيش» (*ma ġa-nəmšīš*), met het korte «غا» erin. Dat hoef je alleen te herkennen.")),
    gram("Straks, morgen, volgend jaar",
        vb("""من دابا شوية غادي نبداو. | mən dāba šwiyya ġādi nəbdāw. | Straks gaan we beginnen.
العام الجاي غادي نتزوج، إن شاء الله. | l-ʿām j-jāy ġādi nətzəwwəj, n šāʾ ḷḷāh. | Volgend jaar ga ik trouwen, als het God belieft."""),
        tekst("«الجاي» (*j-jāy*, vrouwelijk «الجاية») is *de komende*. Tegenover «اللي فات» (*de voorbije*) uit les 25 vormt het een vast paar."),
        waarom("«إن شاء الله» zeg je bij bijna elk plan: niemand heeft de toekomst in de hand. Het klinkt dus niet twijfelachtig maar beleefd. Wie het weglaat, kan overmoedig overkomen.")),
    gram("Gesprek: plannen voor de zomer",
        vb("""شنو غادي ديرو ف الصيف؟ | šnu ġādi ddīru f ṣ-ṣīf? | Wat gaan jullie in de zomer doen?
غادي نسافرو للمغرب ونزورو العائلة. | ġādi nsāfru l-l-məġrib u nzūru l-ʿāʾila. | We gaan naar Marokko en bezoeken de familie.
فوقاش غادي تمشيو؟ | fuqāš ġādi təmšiw? | Wanneer gaan jullie?
الشهر الجاي، إن شاء الله. ونتي؟ | š-šhər j-jāy, n šāʾ ḷḷāh. u nti? | Volgende maand, als het God belieft. En jij?
أنا ما غاديش نسافر. غادي نبدا خدمة جديدة. | āna ma ġādīš nsāfər. ġādi nəbda xədma jdīda. | Ik ga niet op reis. Ik begin met een nieuwe baan.
مبروك! الله يسهل عليك. | məbrūk! ḷḷāh ysəhhəl ʿlīk. | Gefeliciteerd! Veel succes."""),
        letop("«الله يسهل عليك» (*ḷḷāh ysəhhəl ʿlīk*) is *moge God het je makkelijk maken*: veel succes. In een rijtje plannen hoef je «غادي» maar één keer te zeggen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(TD, "بعد غدا | overmorgen\nالسيمانة الجاية | volgende week\nالعام الجاي | volgend jaar\nمن دابا شوية | straks\nإن شاء الله | hopelijk"),
        ko(V, "مشروع | plan\nعرضة | uitnodiging\nقراية | studie\nنتزوج | (dat) ik trouw\nنزور | (dat) ik bezoek"),
        lu(V, "مستقبل", "Wat hoor je?", ["toekomst", "plan", "uitnodiging"], "Je hoorde «مستقبل» (*mustaqbəl*)."),
        mk(TD, "Vandaag is het maandag. Welke dag is «بعد غدا»?", ["الاربع", "التلات", "الحد"], "Overmorgen is woensdag.", x="بعد غدا"),
    ]),
    ("ġādi + werkwoord", [
        vh(TK, "Zet «خدم» (werken) in de toekomst:", "khdem", "ana nta huwa hiya", "«غادي» + persoonsletter + stam, zonder *ka-*.", tijd="toekomst"),
        vh(TK, "Zet «سافر» (reizen) in de toekomst:", "safer", "hna ntuma huma", "De *-u* van de groep blijft.", tijd="toekomst"),
        iv(TK, "غدا غادي ___ عند جدي.", "Morgen ga ik naar mijn opa.", ["نمشي", "كانمشي", "مشيت"], "Na «غادي» geen *ka-*.", x="غادي"),
        iv(TK, "الضياف غادي ___ مع الستة.", "De gasten komen om zes uur aan.", ["يوصلو", "كايوصلو", "وصلو"], "Zij: *y-…-u*.", x="ضياف"),
        mk(TK, "Welke zin gaat over de toekomst?", ["غادي ناكل", "كاناكل", "كليت"], "«غادي» + kaal werkwoord.", x="غادي"),
        lu(TK, "غادي نشريو الدار", "Wat hoor je?", ["Wij gaan het huis kopen.", "Wij hebben het huis gekocht.", "Zij gaan het huis kopen."], "*ġādi nəšriw*: wij gaan kopen."),
    ]),
    ("Niet gaan", [
        iv(TK, "أنا ___ نخرج اليوم.", "Ik ga vandaag niet naar buiten.", ["ما غاديش", "ماشي غادي", "ما كاينش"], "De sandwich om «غادي».", x="ما غاديش"),
        mk(TK, "Hoe zeg je \"We gaan niet winnen\"?", ["ما غاديش نربحو", "غادي ما نربحوش", "ما كانربحوش"], "Alleen «غادي» wordt ingepakt.", x="ما غاديش"),
        od(TK, "Mijn zus komt morgen niet, ze is ziek.", "ختي ما غاديش تجي غدا، حيت مريضة.", "«ما غاديش» + kaal werkwoord.", ["غدا، ختي ما غاديش تجي حيت مريضة.", "ختي غدا، ما غاديش تجي حيت مريضة."]),
        od(TK, "Volgende week ga ik beginnen met mijn studie.", "السيمانة الجاية غادي نبدا القراية.", "Tijd vooraan, dan «غادي».", ["غادي نبدا القراية السيمانة الجاية."]),
    ]),
    ("Vertalen", [
        an(TK, "بعد غدا غادي نزورو جداتي.", "bəʿd ġədda ġādi nzūru jəddāti.", ["overmorgen {gaan/zullen} {we/wij} mijn oma bezoeken", "overmorgen bezoeken {we/wij} mijn oma", "{we/wij} {gaan/bezoeken} overmorgen {naar mijn oma/mijn oma}", "{we/wij} gaan overmorgen mijn oma bezoeken", "overmorgen gaan {we/wij} naar mijn oma"], "*nzūru*: wij bezoeken.", x="نزور"),
        an(TK, "واش غادي تجيو للعرضة؟", "wāš ġādi tjiw l-l-ʿərḍa?", ["komen jullie naar {het etentje/het feest/de uitnodiging}?", "{gaan/zullen} jullie naar {het etentje/het feest} {komen/gaan}?"], "*tjiw*: jullie komen.", x="عرضة"),
        na(TK, "Ik ga morgen werken.", ["{/أنا }{غادي/غا} نخدم غدا", "غدا {/أنا }{غادي/غا} نخدم"], "*ġədda ġādi nəxdəm*.", x="غادي"),
        na(TK, "Ik ga niet reizen.", "{/أنا }{ما غاديش/ماغاديش/ما غاديش } نسافر", "*ma ġādīš nsāfər*.", x="نسافر"),
        na(TK, "Hij gaat trouwen.", "{/هو }{غادي/غا} يتزوج", "*ġādi yətzəwwəj*.", x="نتزوج"),
    ]),
    ("Zelf spreken", [spreek(TK, "Vertel hardop je plannen voor morgen, volgende week en volgend jaar (elk minstens twee). Zeg ook twee dingen die je niet gaat doen.",
        """غدا غادي نفيق بكري ونمشي للسوق. ما غاديش نخدم. | ġədda ġādi nfīq bəkri u nəmši l-s-sūq. ma ġādīš nəxdəm. | Morgen word ik vroeg wakker en ga ik naar de markt. Ik ga niet werken.
العام الجاي غادي نتعلم نسوق، إن شاء الله. | l-ʿām j-jāy ġādi nətʿəlləm nsūq, n šāʾ ḷḷāh. | Volgend jaar ga ik leren autorijden, hopelijk.""",
        ["Ik gebruikte zes keer *ġādi* + werkwoord.", "Ik zei geen *ka-* na *ġādi*.", "Ik gebruikte twee keer *ma ġādīš*.", "Ik gebruikte *n šāʾ ḷḷāh*."],
        "Zeg elke avond in twee zinnen wat je morgen gaat doen. De volgende avond vertel je in het verleden of het gelukt is.")]),
]
toets = [
    ko(V, "نبدا | (dat) ik begin\nنتعلم | (dat) ik leer\nنبدل | (dat) ik verander\nندوز | (dat) ik langskom"),
    mk(V, "Wat zeg je bij bijna elk plan?", ["إن شاء الله", "بصحتك", "للأسف"], "*Als God het wil.*", x="إن شاء الله"),
    mk(TK, "Welke zin is goed?", ["غادي نشرب أتاي", "غادي كانشرب أتاي", "غادي شربت أتاي"], "Na «غادي» het kale werkwoord.", x="غادي"),
    mk(TK, "Waar komt de «ش» in \"zij gaat niet slapen\"?", ["aan «غادي»", "aan het werkwoord", "nergens"], "«ما غاديش تنعس».", x="ما غاديش"),
    mk(TD, "Wat is het tegenovergestelde van «السيمانة اللي فاتت»?", ["السيمانة الجاية", "العام الجاي", "أول البارح"], "Vorige en volgende week.", x="السيمانة الجاية"),
    lu(TK, "غادي يشري طوموبيل جديدة", "Wat hoor je?", ["Hij gaat een nieuwe auto kopen.", "Hij heeft een nieuwe auto gekocht.", "Zij gaat een nieuwe auto kopen."], "*ġādi yəšri*: hij gaat kopen."),
    lu(TK, "ما غاديش نتعشاو ف الدار", "Wat hoor je?", ["We gaan niet thuis eten.", "We gaan thuis eten.", "Ze gaan niet thuis eten."], "*ma ġādīš nətʿəššāw*."),
    iv(TK, "العام الجاي مراتي غادي ___ الدارجة.", "Volgend jaar gaat mijn vrouw Darija leren.", ["تتعلم", "كاتتعلم", "يتعلم"], "Zij: *t-*, zonder *ka-*.", x="نتعلم"),
    vh(TK, "Zet «شرب» (drinken) in de toekomst:", "shreb", "ana nti huma", "*ġādi nəšrəb, tšərbi, yšərbu*.", tijd="toekomst"),
    od(TK, "Straks gaan we een film kijken.", "من دابا شوية غادي نتفرجو ف فيلم.", "«من دابا شوية» vooraan.", ["غادي نتفرجو ف فيلم من دابا شوية."]),
    an(TK, "شنو غادي دير ف الويكاند؟", "šnu ġādi ddīr f l-wikānd?", ["wat {ga je/ga jij/gaat ze/gaat zij} {in het weekend/dit weekend} doen?", "wat {ga je/ga jij/gaat ze/gaat zij} doen {in het weekend/dit weekend}?", "wat doe {je/jij} {in het weekend/dit weekend}?"], "*t + d* smelt samen: *ddīr*.", x="الويكاند"),
    na(TK, "Ik ga brood kopen.", "{/أنا }{غادي/غا} نشري {الخبز/خبز}", "*ġādi nəšri l-xubz*.", x="غادي"),
    na(TK, "Volgende week ga ik naar Fes.", ["السيمانة الجاية {/أنا }{غادي/غا} نمشي {لفاس/ل فاس}", "{/أنا }{غادي/غا} نمشي {لفاس/ل فاس} السيمانة الجاية"], "*s-sīmāna j-jāyya ġādi nəmši l-Fās*.", x="السيمانة الجاية"),
]
les(1, 3, "L33", "Plannen", "Vertellen wat je gaat doen", ["vertellen wat ik ga doen.", "de toekomst maken met *ġādi*.", "zeggen wat ik niet ga doen."], wd, gr, oef, toets)

# ───────────────────────────── L34 ─────────────────────────────
wd = woorden(1, 3, "L34", """
نقدر | nəqdər | ik kan | werkwoord | *Kunnen* staat meestal zonder *ka-*: «نقدر نجي» (*ik kan komen*).
تقدر | təqdər | jij kunt (tegen een man);zij kan | werkwoord | Tegen een vrouw: «تقدري» (*tqədri*).
ما نقدرش | ma nəqdərš | ik kan niet | werkwoord | | مانقدرش
خاصو | xəṣṣu | hij moet;hij heeft nodig | werkwoord
خاصها | xəṣṣha | zij moet;zij heeft nodig | werkwoord
خاصنا | xəṣṣna | wij moeten;wij hebben nodig | werkwoord
ما خاصنيش | ma xəṣṣnīš | ik moet niet, ik hoef niet | werkwoord | | ماخاصنيش
ضروري | ḍarūri | noodzakelijk, echt nodig | bijvoeglijk naamwoord
ممكن | mumkin | mogelijk;mag ik? | bijvoeglijk naamwoord | «ممكن ندخل؟» (*mumkin nədxəl?*): mag ik binnenkomen?
باش | bāš | om te, zodat | voegwoord
نعاونك | nʿāwnək | (dat) ik je help | werkwoord
نجي | nji | (dat) ik kom | werkwoord
نمشي | nəmši | (dat) ik ga | werkwoord
ناكل | nākul | (dat) ik eet | werkwoord
نشوف | nšūf | (dat) ik zie | werkwoord
نسوق | nsūq | (dat) ik autorijd | werkwoord
كانتمنى | kantmənna | ik hoop, ik wens | werkwoord
حلم | ḥəlm | droom | zelfstandig naamwoord | | حلمة
فرصة | furṣa | kans | zelfstandig naamwoord
رخصة | rəxṣa | rijbewijs, vergunning | zelfstandig naamwoord | Je hoort ook «پيرمي» (*pīrmi*). | بيرمي;پيرمي
""")
gr = [
    gram("Willen + werkwoord",
        vb("""بغيت نشوف الدار. | bġīt nšūf d-dār. | Ik wil het huis zien.
واش بغيتي تاكلي معانا؟ | wāš bġīti tākli mʿāna? | Wil je met ons eten? (tegen een vrouw)
خويا بغا يشري بيسكليت. | xūya bġa yəšri bisklīt. | Mijn broer wil een fiets kopen."""),
        tekst("Wil je iets **doen**, dan komt er een tweede werkwoord achter, **zonder ka-**. Dat tweede werkwoord krijgt ook een persoon:"),
        tabel(["Nederlands", "Willen", "+ gaan"], [
            ["ik wil gaan", "بغيت|bġīt", "نمشي|nəmši"], ["jij wilt gaan", "بغيتي|bġīti", "تمشي|təmši"], ["hij wil gaan", "بغا|bġa", "يمشي|yəmši"], ["zij wil gaan", "بغات|bġāt", "تمشي|təmši"], ["wij willen gaan", "بغينا|bġīna", "نمشيو|nəmšiw"], ["zij willen gaan", "بغاو|bġāw", "يمشيو|yəmšiw"]], [1, 2]),
        waarom("Het Nederlands heeft een heel werkwoord dat niet verandert: *ik wil gaan, hij wil gaan*. Zo'n vorm bestaat in het Darija niet. Je zegt letterlijk *ik wil ik-ga, hij wil hij-gaat*. *Ka-* valt weg omdat het gaan nog niet gebeurt: het is pas een wens."),
        letop("Zo kun je ook iets van een **ander** willen: «بغيتك تجي» (*bġītək tji*), *ik wil dat je komt*. Alleen de persoon van het tweede werkwoord verandert.")),
    gram("Kunnen en moeten",
        vb("""ما نقدرش نجي غدا. | ma nəqdərš nji ġədda. | Ik kan morgen niet komen.
واش تقدر تعاوني؟ | wāš təqdər tʿāwənni? | Kun je me helpen?
خاصها تخدم بزاف. | xəṣṣha təxdəm bəzzāf. | Zij moet veel werken."""),
        tabel(["Wie", "Kunnen", "Moeten"], [
            ["ik", "نقدر|nəqdər", "خاصني|xəṣṣni"], ["jij (man)", "تقدر|təqdər", "خاصك|xəṣṣək"], ["jij (vrouw)", "تقدري|tqədri", "خاصك|xəṣṣək"], ["hij", "يقدر|yəqdər", "خاصو|xəṣṣu"], ["zij", "تقدر|təqdər", "خاصها|xəṣṣha"], ["wij", "نقدرو|nqədru", "خاصنا|xəṣṣna"], ["jullie", "تقدرو|tqədru", "خاصكم|xəṣṣkum"], ["zij (groep)", "يقدرو|yqədru", "خاصهم|xəṣṣhum"]], [1, 2]),
        waarom("Drie hulpwerkwoorden, drie manieren om de persoon te tonen. *Willen* achteraan (*bġī-t*), *kunnen* vooraan (*n-qdər*), *moeten* met de bezitsuitgang (*xəṣṣ-ni*). Maar wat erna komt, is altijd hetzelfde: het kale werkwoord."),
        letop("«ما خاصنيش» kan *ik hoef niet* en *ik moet niet* zijn. Bij *jij* klinkt het vaak als een verbod: «ما خاصكش تكمي» (*je mag niet roken*).")),
    gram("Mag ik? en om te",
        vb("""ممكن نسولك؟ | mumkin nsəwwlək? | Mag ik je iets vragen?
كانتعلم الدارجة باش نهضر مع العائلة. | kantʿəlləm d-dārija bāš nəhḍər mʿa l-ʿāʾila. | Ik leer Darija om met de familie te praten."""),
        tekst("«ممكن» (*mogelijk*) is de beleefdste manier om iets te vragen. «باش» is *om te* of *zodat*. Na allebei: het kale werkwoord."),
        waarom("Alles wat nog moet gebeuren, mag, kan of bedoeld is, krijgt het kale werkwoord. Zie het als de vorm voor **nog niet echt**. *Ka-* is de vorm voor **echt nu**.")),
    gram("Gesprek: helpen met verhuizen",
        vb("""سلام! واش تقدر تجي غدا؟ خاصني نبدل الدار. | slām! wāš təqdər tji ġədda? xəṣṣni nbəddəl d-dār. | Hoi! Kun je morgen komen? Ik moet verhuizen.
غدا ما نقدرش، خاصني نخدم. ولكن نقدر نجي السبت. | ġədda ma nəqdərš, xəṣṣni nəxdəm. walākin nəqdər nji s-səbt. | Morgen kan ik niet, ik moet werken. Maar ik kan zaterdag komen.
مزيان! خاصنا طوموبيل كبيرة. | məzyān! xəṣṣna ṭumubīl kbīra. | Mooi! We hebben een grote auto nodig.
خويا عندو وحدة. بغيتي نعيط ليه؟ | xūya ʿəndu wəḥda. bġīti nʿəyyəṭ līh? | Mijn broer heeft er een. Wil je dat ik hem bel?
إييه، عافاك. ومن بعد غادي نطيب ليكم الكسكسو! | iyyəh, ʿāfāk. u mən bəʿd ġādi nṭəyyəb līkum l-ksəksu! | Ja, graag. En daarna ga ik couscous voor jullie koken!"""),
        letop("«نبدل الدار» is letterlijk *ik wissel van huis*: verhuizen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "نقدر | ik kan\nخاصنا | wij moeten\nممكن | mogelijk\nضروري | noodzakelijk\nباش | om te"),
        ko(V, "حلم | droom\nفرصة | kans\nرخصة | rijbewijs\nنسوق | (dat) ik autorijd\nنشوف | (dat) ik zie"),
        lu(V, "ما نقدرش", "Wat hoor je?", ["ik kan niet", "ik wil niet", "ik weet niet"], "Je hoorde *ma nəqdərš*."),
        mk(V, "Je wilt beleefd iets vragen. Hoe begin je?", ["ممكن", "ضروري", "باش"], "*Mag ik …?*", x="ممكن"),
    ]),
    ("Zonder ka-", [
        vh(KA, "Vul aan na «بغيت، بغا…»: het kale werkwoord «شرب» (drinken)", "shreb", "ana nta nti huwa", "Alleen de persoonsletter en de stam.", tijd="kaal"),
        iv(KA, "بغيت ___ معاك.", "Ik wil met je praten.", ["نهضر", "كانهضر", "هضرت"], "Na «بغيت» geen *ka-*.", x="بغيت"),
        iv(KA, "ختي بغات ___ طبيبة.", "Mijn zus wil dokter worden.", ["تكون", "كاتكون", "يكون"], "Zij: *t-*. *Worden* of *zijn* is hier «تكون» (*tkūn*).", x="حلم"),
        mk(KA, "Hoe zeg je \"Hij wil slapen\"?", ["بغا ينعس", "بغا كاينعس", "بغا ينعسو"], "*Hij wil hij-slaapt.*", x="كاننعس"),
        mk(KA, "Waarom valt *ka-* weg na «بغيت»?", ["omdat het nog niet gebeurt", "omdat *bġīt* verleden tijd is", "omdat het een vraag is"], "*Ka-* is alleen voor wat echt gebeurt."),
    ]),
    ("Kunnen en moeten", [
        vh(KA, "Geef de vorm van \"kunnen\" (zonder ka-):", "qder", "ana nti huwa hna", "*nəqdər, tqədri, yəqdər, nqədru*.", tijd="kaal"),
        iv(KA, "كريم ___ يمشي عند الطبيب.", "Karim moet naar de dokter.", ["خاصو", "خاصها", "يقدر"], "Hij moet: *xəṣṣu*.", x="خاصو"),
        iv(KA, "كانخدم ___ نشري الدار.", "Ik werk om een huis te kopen.", ["باش", "حيت", "ملي"], "*Om te*: «باش».", x="باش"),
        od(KA, "Kun je me morgen helpen?", "واش تقدر تعاوني غدا؟", "«تقدر» + kaal werkwoord.", ["غدا؟ واش تقدر تعاوني"]),
        od(KA, "We moeten vroeg opstaan om de trein te nemen.", "خاصنا ننوضو بكري باش ناخدو التران.", "Twee keer het kale werkwoord."),
        lu(KA, "ما خاصكش تسوق", "Wat hoor je?", ["Je moet niet rijden.", "Je moet rijden.", "Je kunt niet rijden."], "*ma xəṣṣəkš*: je moet niet."),
    ]),
    ("Vertalen", [
        an(KA, "ممكن ندخل؟", "mumkin nədxəl?", ["mag ik {binnenkomen/naar binnen/binnen komen/binnen}?", "kan ik {binnenkomen/naar binnen}?"], "*nədxəl*: ik kom binnen.", x="ممكن"),
        an(KA, "كانتمنى نشوفك مرة أخرى.", "kantmənna nšūfək mərra xra.", ["ik hoop {je/jou} {nog een keer/nog eens/weer/een andere keer} te zien", "ik hoop dat ik {je/jou} {nog een keer/nog eens/weer} zie"], "Na hopen: het kale werkwoord.", x="كانتمنى"),
        na(KA, "Ik wil eten.", "{/أنا }بغيت ناكل", "*bġīt nākul*.", x="ناكل"),
        na(KA, "Ik kan niet komen.", "{/أنا }{ما نقدرش/مانقدرش} نجي", "*ma nəqdərš nji*.", x="ما نقدرش"),
        na(KA, "Wij moeten gaan.", "{/حنا }خاصنا نمشيو", "*xəṣṣna nəmšiw*.", x="خاصنا"),
    ]),
    ("Zelf spreken", [spreek(KA, "Vertel hardop drie dingen die je wilt, drie die je kunt en drie die je moet doen. Vraag daarna beleefd om hulp bij iets.",
        """بغيت نتعلم نسوق. نقدر نطيب، ولكن ما نقدرش نشطح! | bġīt nətʿəlləm nsūq. nəqdər nṭəyyəb, walākin ma nəqdərš nəšṭəḥ! | Ik wil leren autorijden. Ik kan koken, maar ik kan niet dansen!
خاصني نمشي للسوق. ممكن تعاوني، عافاك؟ | xəṣṣni nəmši l-s-sūq. mumkin tʿāwənni, ʿāfāk? | Ik moet naar de markt. Kun je me misschien helpen, alsjeblieft?""",
        ["Ik gebruikte *bġīt*, *nəqdər* en *xəṣṣni* elk minstens twee keer.", "Het tweede werkwoord had geen *ka-*.", "Ik zei ook iets over een ander (*bġa y…*, *xəṣṣha t…*).", "Ik gebruikte *mumkin* of *wāš təqdər*."],
        "Een vaardigheid die je hebt geleerd, zeg je vaak met «كانعرف»: *kanʿrəf nsūq* (ik kan autorijden).")]),
]
toets = [
    ko(V, "تقدر | jij kunt\nخاصها | zij moet\nنعاونك | (dat) ik je help\nنجي | (dat) ik kom"),
    mk(V, "Wat betekent «فرصة»?", ["kans", "droom", "rijbewijs"], "*furṣa*.", x="فرصة"),
    mk(KA, "Welke zin is goed?", ["بغيت نشرب القهوة", "بغيت كانشرب القهوة", "بغيت شربت القهوة"], "Na «بغيت» het kale werkwoord.", x="بغيت"),
    mk(KA, "Hoe zeg je \"Zij wil komen\"?", ["بغات تجي", "بغا يجي", "بغات يجي"], "Beide werkwoorden in de *zij*-vorm.", x="نجي"),
    mk(KA, "Wat betekent «ما خاصنيش نخدم غدا»?", ["Ik hoef morgen niet te werken.", "Ik kan morgen niet werken.", "Ik wil morgen niet werken."], "*xəṣṣ* is *moeten*.", x="ما خاصنيش"),
    lu(KA, "خاصنا نشريو الخبز", "Wat hoor je?", ["We moeten brood kopen.", "We willen brood kopen.", "We gaan brood kopen."], "*xəṣṣna*: wij moeten."),
    lu(KA, "واش بغيتي تشوف الفيلم؟", "Wat hoor je?", ["Wil je de film zien?", "Kun je de film zien?", "Heb je de film gezien?"], "*bġīti tšūf*."),
    iv(KA, "الولاد بغاو ___ الكورة.", "De kinderen willen voetballen.", ["يلعبو", "كايلعبو", "يلعب"], "Zij: *y-…-u*, zonder *ka-*.", x="كورة"),
    vh(KA, "Geef het kale werkwoord van «مشا» (gaan):", "msha", "ana huwa hna", "*nəmši, yəmši, nəmšiw*.", tijd="kaal"),
    od(KA, "Mijn moeder leert Nederlands om te werken.", "مي كاتتعلم الهولندية باش تخدم.", "«باش» + kaal werkwoord."),
    an(KA, "خاصو يرتاح، ما يقدرش يخدم.", "xəṣṣu yərtāḥ, ma yəqdərš yəxdəm.", ["hij moet {uitrusten/rusten}{,/} hij kan niet werken"], "*xəṣṣu*: hij moet.", x="خاصو"),
    na(KA, "Ik wil het huis zien.", "{/أنا }بغيت نشوف الدار", "*bġīt nšūf d-dār*.", x="نشوف"),
    na(KA, "Kun je komen? (tegen een man)", "{واش /}{تقدر/كاتقدر} تجي", "*wāš təqdər tji?*", x="تقدر"),
]
les(1, 3, "L34", "Willen, kunnen, moeten", "Een wens en een verplichting uitdrukken", ["zeggen wat ik wil, kan en moet doen.", "het werkwoord zonder *ka-* gebruiken na een hulpwerkwoord.", "beleefd iets vragen met *mumkin*."], wd, gr, oef, toets)

# ───────────────────────────── L35 ─────────────────────────────
wd = woorden(1, 3, "L35", """
سير | sīr | ga! | werkwoord | Tegen een vrouw «سيري» (*sīri*), tegen een groep «سيرو» (*sīru*).
أجي | āji | kom! | werkwoord | Tegen een groep: «أجيو» (*ājiw*). | اجي
شوف | šūf | kijk! | werkwoord
جيب معاك | jīb mʿāk | neem mee! | werkwoord
خود | xūd | pak!, neem! | werkwoord | | خد
كول | kūl | eet! | werkwoord
شرب | šrəb | drink! | werkwoord
گلس | gləs | ga zitten! | werkwoord | | جلس
وقف | wqəf | stop!, sta op! | werkwoord
سمع | sməʿ | luister! | werkwoord
قول | qūl | zeg! | werkwoord
دخل | dxəl | kom binnen! | werkwoord
حل | ḥəll | doe open! | werkwoord
سد | sədd | doe dicht! | werkwoord
شعل | šʿəl | doe aan!, steek aan! | werkwoord | Voor licht, televisie en vuur.
طفي | ṭfi | doe uit! | werkwoord
تسنى | tsənna | wacht! | werkwoord
يالاه | yāḷḷāh | kom op!, laten we gaan | tussenwerpsel | | يلاه;يالله
ما تمشيش | ma təmšīš | ga niet! | werkwoord
ما تنساش | ma tənsāš | vergeet niet! | werkwoord
بالاك | bālāk | pas op!, aan de kant! | tussenwerpsel | Dat hoor je de hele dag in de medina.
ممنوع | məmnūʿ | verboden | bijvoeglijk naamwoord | Op bordjes: «ممنوع التدخين», verboden te roken.
""")
def _geb(ids): return [[n] + ["|".join(vorm(w, p, "gebiedend")) for p in ("nta", "nti", "ntuma")] for n, w in ids]
gr = [
    gram("Een opdracht: het werkwoord zonder alles",
        vb("""شوف هاد التصويرة! | šūf had t-təṣwīra! | Kijk eens naar deze foto!
سدي الباب، عافاك. | səddi l-bāb, ʿāfāk. | Doe de deur dicht, alsjeblieft. (tegen een vrouw)
گلسو هنا. | gəlsu hna. | Ga hier zitten. (tegen een groep)"""),
        tekst("Haal bij *jij* de *ka-* én de *t-* weg en je hebt een opdracht: *kat-šūf → šūf*. Voor een vrouw komt er **-i** bij, voor een groep **-u**:"),
        tabel(["Nederlands", "Man", "Vrouw", "Groep"], _geb([("kijken", "shaf"), ("schrijven", "kteb"), ("zitten", "gles"), ("dichtdoen", "sedd"), ("wachten", "tsenna")]), [1, 2, 3]),
        waarom("Een opdracht is de kortst mogelijke vorm, net als in het Nederlands: *kijk! wacht!* De persoonsletter is overbodig, want je praat altijd tegen *jij*. Alleen *-i* en *-u* blijven, omdat je anders niet hoort wie je bedoelt."),
        letop("Een opdracht is in het Darija niet onbeleefd, maar «عافاك» of «الله يخليك» maakt hem vriendelijk.")),
    gram("Vier buitenbeentjes: ga, kom, eet, neem",
        vb("""أجي لهنا! | āji l-hna! | Kom hier!
سير عند مك. | sīr ʿənd mmək. | Ga naar je moeder.
كول شوية! | kūl šwiyya! | Eet wat!"""),
        tabel(["Nederlands", "Man", "Vrouw", "Groep"], _geb([("gaan", "msha"), ("komen", "ja"), ("eten", "kla"), ("nemen", "khda")]), [1, 2, 3]),
        waarom("De meest gebruikte woorden zijn in elke taal het onregelmatigst: ze slijten niet, ze worden uit het hoofd geleerd. «سير» en «أجي» komen van heel andere werkwoorden dan *mša* en *ja*. Vergelijk ons *ben, is, was*."),
        letop("*Eten* en *nemen* verliezen hun lange ā: *kat-ākul → kūl*, *kat-āxud → xūd*.")),
    gram("Een verbod: ma t…š",
        vb("""ما تمشيش! | ma təmšīš! | Ga niet!
ما تنسايش السوارت. | ma tənsāyš s-swārət. | Vergeet de sleutels niet. (tegen een vrouw)
ما تهضروش ف القسم. | ma thəḍrūš f l-qism. | Praat niet in de klas. (tegen een groep)"""),
        tabel(["Doe het", "Doe het niet", "Nederlands"], [
            ["سير|sīr", "ما تمشيش|ma təmšīš", "gaan"], ["كول|kūl", "ما تاكلش|ma tākulš", "eten"], ["شرب|šrəb", "ما تشربش|ma təšrəbš", "drinken"], ["وقف|wqəf", "ما توقفش|ma təwqəfš", "stoppen"], ["قول|qūl", "ما تقولش|ma tqūlš", "zeggen"]], [0, 1]),
        tekst("Voor een verbod gebruik je het **kale werkwoord met t-** in de bekende sandwich."),
        waarom("Een verbod is geen omgekeerde opdracht. Je zegt letterlijk *jij gaat niet!* Daarom komt de *t-* van *jij* terug en verdwijnen de buitenbeentjes: *sīr*, maar gewoon *ma təmšīš*."),
        letop("Verwar het niet met het heden. «ما كاتمشيش» is *je gaat niet* (een mededeling), «ما تمشيش» is *ga niet!*")),
    gram("Gesprek: oma heeft het druk",
        vb("""أجي أ ولدي، عاوني. | āji a wəldi, ʿāwənni. | Kom, mijn jongen, help me eens.
شنو ندير، أ جداتي؟ | šnu ndīr, a jəddāti? | Wat moet ik doen, oma?
خود الفلوس وسير للحانوت. جيب ليا الحليب. | xūd l-flūs u sīr l-l-ḥānūt. jīb liya l-ḥlīb. | Pak het geld en ga naar de winkel. Breng me melk.
واخا. شي حاجة أخرى؟ | wāxxa. ši ḥāja xra? | Oké. Nog iets?
إييه، الخبز. ما تنساش! وما تعطلش. | iyyəh, l-xubz. ma tənsāš! u ma tʿəṭṭəlš. | Ja, brood. Niet vergeten! En kom niet te laat.
وسد الباب! | u sədd l-bāb! | En doe de deur dicht!"""),
        letop("«أ» (*a*) voor een naam is de aanspreekvorm: *a wəldi*, *a xūya*, *a lalla*. Het klinkt warm.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "سير | ga!\nأجي | kom!\nگلس | ga zitten!\nسمع | luister!\nتسنى | wacht!"),
        ko(V, "حل | doe open!\nسد | doe dicht!\nشعل | doe aan!\nطفي | doe uit!\nممنوع | verboden"),
        lu(GB, "بالاك!", "Wat hoor je?", ["Pas op!", "Kom op!", "Kom binnen!"], "Je hoorde *bālāk*."),
        mk(GB, "Iemand klopt aan. Wat roep je?", ["دخل!", "سير!", "وقف!"], "*Kom binnen!*", x="دخل"),
    ]),
    ("Doe het!", [
        vh(GB, "Geef de opdracht van «شاف» (kijken):", "shaf", "nta nti ntuma", "*šūf, šūfi, šūfu*.", tijd="gebiedend"),
        vh(GB, "Geef de opdracht van «كلا» (eten):", "kla", "nta nti ntuma", "*kūl, kūli, kūlu*.", tijd="gebiedend"),
        iv(GB, "___ الضو، عافاك.", "Doe het licht aan, alsjeblieft. (tegen een man)", ["شعل", "كاتشعل", "شعلت"], "Geen *ka-*, geen *t-*.", x="شعل"),
        mk(GB, "Je zegt tegen je zus dat ze moet komen. Welke vorm past?", ["أجي", "كاتجي", "سيري"], "«أجي» is voor man en vrouw gelijk.", x="أجي"),
        mk(GB, "Je zegt tegen de kinderen dat ze moeten gaan zitten. Wat zeg je?", ["گلسو", "گلس", "گلسي"], "Groep: *-u*.", x="گلس"),
    ]),
    ("Doe het niet!", [
        vh(GB, "Maak een verbod van «شرب» (drinken):", "shreb", "nta nti ntuma", "«ما» + *t-* + stam + «ش».", tijd="kaal", niet=True),
        iv(GB, "___ التيليفون ف الدار!", "Vergeet je telefoon thuis niet! (tegen een man)", ["ما تنساش", "ما نسيتش", "ما كاتنساش"], "Verbod: *ma tənsāš*.", x="ما تنساش"),
        mk(GB, "Wat is het verbod bij «سير»?", ["ما تمشيش", "ما سيرش", "ما كاتمشيش"], "Terug naar het gewone werkwoord *mša*.", x="ما تمشيش"),
        od(GB, "Doe het raam niet open, het is koud.", "ما تحلش السرجم، حيت الجو بارد.", "Verbod, dan de reden."),
        lu(GB, "ما تهضرش ف التيليفون", "Wat hoor je?", ["Praat niet aan de telefoon.", "Je praat niet aan de telefoon.", "Praat aan de telefoon."], "Zonder *ka-* is het een verbod."),
    ]),
    ("Vertalen", [
        an(GB, "تسناي شوية، أنا جاية.", "tsənnāy šwiyya, āna jāyya.", ["wacht {even/een beetje/eventjes/een momentje}{,/} ik kom{/ eraan}"], "*tsənnāy*: tegen een vrouw.", x="تسنى"),
        an(GB, "جيب معاك الجاكيطة، الجو بارد.", "jīb mʿāk j-jākīṭa, j-jəww bārəd.", ["neem {je/de/een} jas mee{,/} het {/weer }is koud"], "*jīb mʿāk*: breng met je.", x="جيب معاك"),
        na(GB, "Doe de deur dicht! (tegen een man)", "سد الباب", "*sədd l-bāb*.", x="سد"),
        na(GB, "Kom hier!", "{أجي/اجي} {/ل}هنا", "*āji hna*.", x="أجي"),
        na(GB, "Ga niet! (tegen een man)", "{ما تمشيش/ماتمشيش}", "*ma təmšīš*.", x="ما تمشيش"),
    ]),
    ("Zelf spreken", [spreek(GB, "Geef hardop tien opdrachten aan iemand in huis: zeven dingen die moeten en drie die niet mogen. Zeg ze eerst tegen een man, dan tegen een vrouw.",
        """أجي، گلس، سمع! خود الكاس وشرب الما. | āji, gləs, sməʿ! xūd l-kās u šrəb l-ma. | Kom, ga zitten, luister! Pak het glas en drink het water.
أجي، گلسي، سمعي! ما تنسايش الدوا وما تخرجيش. | āji, gəlsi, səmʿi! ma tənsāyš d-dwa u ma txərjīš. | Kom, ga zitten, luister! Vergeet je medicijn niet en ga niet naar buiten.""",
        ["Ik gaf zeven opdrachten zonder *ka-* en *t-*.", "Ik gaf drie verboden met *ma t…š*.", "Ik gebruikte *-i* tegen een vrouw.", "Ik maakte het vriendelijk met *ʿāfāk*."],
        "Speel het met iemand: jij geeft een opdracht en de ander voert hem uit. Daarna wisselen.")]),
]
toets = [
    ko(V, "خود | pak!\nقول | zeg!\nوقف | stop!\nشرب | drink!\nيالاه | kom op!"),
    mk(V, "Wat staat er op een bordje met «ممنوع»?", ["dat iets verboden is", "dat iets open is", "dat iets gratis is"], "*məmnūʿ*: verboden.", x="ممنوع"),
    mk(GB, "Hoe maak je een opdracht?", ["*ka-* en *t-* weghalen", "*ma … š* eromheen", "*ġādi* ervoor"], "*kat-šūf → šūf*."),
    mk(GB, "Je zegt tegen een vrouw: ga! Welke vorm past?", ["سيري", "سير", "سيرو"], "*-i* voor een vrouw.", x="سير"),
    mk(GB, "Wat is het verschil tussen «ما تاكلش» en «ما كاتاكلش»?", ["*eet niet!* en *je eet niet*", "*je eet niet* en *eet niet!*", "Er is geen verschil."], "Met *ka-* is het een mededeling.", x="كول"),
    lu(GB, "حلو الباب", "Tegen wie zegt deze persoon dit?", ["een groep", "een man", "een vrouw"], "*ḥəllu*: *-u* voor een groep."),
    lu(GB, "ما تنساش الخبز", "Wat hoor je?", ["Vergeet het brood niet.", "Ik ben het brood vergeten.", "Eet het brood niet."], "*ma tənsāš*."),
    iv(GB, "كريم، ___ التلفازة، بغيت ننعس.", "Karim, doe de televisie uit, ik wil slapen.", ["طفي", "شعل", "حل"], "*Uitdoen*: «طفي».", x="طفي"),
    vh(GB, "Geef de opdracht van «كتب» (schrijven):", "kteb", "nta nti ntuma", "*ktəb, kətbi, kətbu*.", tijd="gebiedend"),
    od(GB, "Pak je tas en ga naar school!", "خود الصاك ديالك وسير للمدرسة!", "Twee opdrachten met «و».", ["سير للمدرسة! خود الصاك ديالك و"]),
    an(GB, "دخلي، گلسي، ما تخافيش.", "dəxli, gəlsi, ma txāfīš.", ["kom binnen{,/} ga zitten{,/} {wees niet bang/niet bang zijn}"], "Drie vormen voor een vrouw.", x="دخل"),
    na(GB, "Wacht even! (tegen een man)", "تسنى {شوية/شي شوية/واحد الدقيقة/دقيقة}", "*tsənna šwiyya*.", x="تسنى"),
    na(GB, "Drink de koffie niet! (tegen een man)", "{ما تشربش/ماتشربش} القهوة", "*ma təšrəbš l-qəhwa*.", x="شرب"),
]
les(1, 3, "L35", "Doe dit, doe dat niet", "Opdrachten en verboden", ["een opdracht geven aan een man, een vrouw of een groep.", "iets verbieden met *ma t…š*.", "bordjes en waarschuwingen begrijpen."], wd, gr, oef, toets)

# ───────────────────────────── L36 ─────────────────────────────
wd = woorden(1, 3, "L36", """
طاكسي | ṭāksi | taxi | zelfstandig naamwoord | | تاكسي
طاكسي صغير | ṭāksi ṣġīr | kleine taxi (binnen de stad) | zelfstandig naamwoord | Hooguit drie passagiers. Elke stad heeft een eigen kleur. | تاكسي صغير
طاكسي كبير | ṭāksi kbīr | grote taxi (tussen steden) | zelfstandig naamwoord | Je deelt hem en betaalt per plaats. | تاكسي كبير
شيفور | šīfūr | chauffeur | zelfstandig naamwoord | Uit het Frans.
كونتور | kuntūr | taxameter | zelfstandig naamwoord
دور | dūr | sla af!, draai om! | werkwoord
سير نيشان | sīr nīšān | ga rechtdoor | uitdrukking | | نيشان
على ليمن | ʿla līmən | naar rechts, rechtsaf | uitdrukking | | عليمن
على ليسر | ʿla līsər | naar links, linksaf | uitdrukking | | عليسر
كمل | kəmməl | ga door!, maak af! | werkwoord
حبس | ḥbəs | stop! | werkwoord | Tegen een chauffeur; ook: ophouden met iets.
نزلني | nəzzəlni | zet me af | werkwoord | | هبطني
وصلني | wəṣṣəlni | breng me (weg) | werkwoord
تلفت | tləft | ik ben verdwaald | werkwoord
شارع | šāriʿ | straat, laan | zelfstandig naamwoord | Een brede straat; «زنقة» is smal.
الفيروج | l-firūj | het stoplicht | zelfstandig naamwoord | Uit het Frans (*feu rouge*). | الضو الحمر
رومبوان | rumpwān | rotonde | zelfstandig naamwoord | Uit het Frans (*rond-point*). | رونبوان
قنطرة | qənṭra | brug | zelfstandig naamwoord
خريطة | xarīṭa | kaart, plattegrond | zelfstandig naamwoord
كيلومتر | kilumitr | kilometer | zelfstandig naamwoord | | كيلوميتر
على رجليك | ʿla rəjlīk | te voet | uitdrukking | Letterlijk: *op je benen*. Over jezelf: «على رجليا» (*ʿla rəjliyya*).
المدينة القديمة | l-mdīna l-qdīma | de medina, de oude stad | uitdrukking
""")
gr = [
    gram("De weg vragen",
        vb("""سمح ليا، فين جات المحطة؟ | sməḥ liya, fīn jāt l-məḥəṭṭa? | Sorry, waar is het station?
كيفاش نمشي للمدينة القديمة؟ | kīfāš nəmši l-l-mdīna l-qdīma? | Hoe kom ik in de medina?
واش بعيدة على رجليا؟ | wāš bʿīda ʿla rəjliyya? | Is het ver te voet?"""),
        tekst("*Waar is* bij een gebouw is vaak «فين جا» of «فين جات»: letterlijk *waar kwam het terecht?* «فين كاين» uit les 15 is ook goed. *Hoe kom ik …* is «كيفاش نمشي ل…»."),
        waarom("«كيفاش نمشي» heeft het kale werkwoord, want je gaat nog niet: je vraagt hoe het **zou** moeten. Zo zie je dat de regel uit les 34 overal opduikt, ook na een vraagwoord."),
        letop("Mensen in Marokko helpen graag, ook als ze het niet zeker weten. Vraag het dus gerust twee keer.")),
    gram("De weg uitleggen",
        vb("""سير نيشان ومن بعد دور على ليسر. | sīr nīšān u mən bəʿd dūr ʿla līsər. | Ga rechtdoor en sla daarna linksaf.
ف الرومبوان، خود الشارع الكبير. | f r-rumpwān, xūd š-šāriʿ l-kbīr. | Neem op de rotonde de grote laan.
غادي تلقاه قدامك. | ġādi təlqāh qəddāmək. | Je vindt het recht voor je."""),
        tabel(["Man", "Vrouw", "Nederlands"], [
            ["سير نيشان|sīr nīšān", "سيري نيشان|sīri nīšān", "ga rechtdoor"], ["دور على ليمن|dūr ʿla līmən", "دوري على ليمن|dūri ʿla līmən", "sla rechtsaf"], ["كمل حتى ل…|kəmməl ḥtta l-", "كملي حتى ل…|kəmmli ḥtta l-", "ga door tot…"], ["دوز القنطرة|dūz l-qənṭra", "دوزي القنطرة|dūzi l-qənṭra", "ga over de brug"]], [0, 1]),
        waarom("Een route is een rij opdrachten, precies zoals bij ons. Je hebt genoeg aan vier werkwoorden: *sīr, dūr, kəmməl, dūz*. De rest zijn herkenningspunten: het stoplicht, de moskee, het postkantoor. Straatnamen gebruikt bijna niemand."),
        letop("«غادي تلقاه» is *je zult het vinden*. Zo eindigt bijna elke uitleg.")),
    gram("In de taxi",
        vb("""وصلني للمطار، عافاك. | wəṣṣəlni l-l-maṭār, ʿāfāk. | Breng me naar het vliegveld, alsjeblieft.
شعل الكونتور، الله يخليك. | šʿəl l-kuntūr, ḷḷāh yxəllīk. | Zet de meter aan, alstublieft.
نزلني هنا. | nəzzəlni hna. | Zet me hier af."""),
        tekst("«وصلني» en «نزلني» zijn opdrachten met *-ni* (mij) erachter, net als «عطيني»."),
        waarom("Een kleine taxi rijdt op de meter, een grote heeft een vaste prijs per plaats. Vraag je dus om de meter, dan hoor je bij wie de regels kent. In een grote taxi vraag je vooraf «بشحال البلاصة؟» (*hoeveel kost een plaats?*).")),
    gram("Gesprek: met de taxi naar de medina",
        vb("""السلام عليكم. واش غادي للمدينة القديمة؟ | s-salāmu ʿlīkum. wāš ġādi l-l-mdīna l-qdīma? | Goedendag. Gaat u naar de medina?
إييه، طلع. | iyyəh, ṭləʿ. | Ja, stap in.
شعل الكونتور، عافاك. | šʿəl l-kuntūr, ʿāfāk. | Zet de meter aan, alsjeblieft.
واخا. فين بغيتي تنزل؟ | wāxxa. fīn bġīti tənzəl? | Oké. Waar wil je uitstappen?
حدا الجامع الكبير. كمل نيشان ومن بعد دور على ليمن. | ḥda j-jāmʿ l-kbīr. kəmməl nīšān u mən bəʿd dūr ʿla līmən. | Naast de grote moskee. Rijd rechtdoor en sla daarna rechtsaf.
كاين الزحام. نقدر نحبس هنا؟ | kāyn z-zḥām. nəqdər nəḥbəs hna? | Er is file. Kan ik hier stoppen?
ماشي مشكل، نكمل على رجليا. شحال؟ | māši muškil, nkəmməl ʿla rəjliyya. šḥāl? | Geen probleem, ik ga te voet verder. Hoeveel is het?
خمسطاش درهم. الله يعاونك! | xəmsṭāš dərhəm. ḷḷāh yʿāwnək! | Vijftien dirham. Succes!"""),
        letop("«طلع» (*ṭləʿ*) is *stap in, ga omhoog*, «نزل» (*nzəl*) *stap uit, ga omlaag*. «الله يعاونك» zeg je tegen iemand die aan het werk is of verder moet.")),
]
oef = [
    ("Woorden herkennen", [
        ko(WG, "شارع | laan\nقنطرة | brug\nالفيروج | het stoplicht\nرومبوان | rotonde\nخريطة | kaart"),
        ko(WG, "شيفور | chauffeur\nكونتور | taxameter\nنزلني | zet me af\nوصلني | breng me\nتلفت | ik ben verdwaald"),
        lu(WG, "على ليسر", "Wat hoor je?", ["naar links", "naar rechts", "rechtdoor"], "Je hoorde *ʿla līsər*."),
        mk(WG, "Welke taxi neem je van Rabat naar Fes?", ["طاكسي كبير", "طاكسي صغير", "بيسكليت"], "Tussen steden: de grote taxi.", x="طاكسي كبير"),
    ]),
    ("Luister naar de weg", [
        lu(WG, "سير نيشان ودور على ليمن", "Wat moet je doen?", ["rechtdoor en dan rechts", "rechtdoor en dan links", "rechts en dan links"], "*sīr nīšān … ʿla līmən*."),
        lu(WG, "كمل حتى للفيروج ومن بعد دور على ليسر", "Waar sla je links af?", ["bij het stoplicht", "bij de rotonde", "bij de brug"], "*ḥtta l-l-firūj*: tot het stoplicht."),
        lu(WG, "الفرماسيان مورا الجامع، قدام البنكة", "Waar is de apotheek?", ["achter de moskee", "voor de moskee", "achter de bank"], "*mūra*: achter; *qəddām*: voor."),
        lu(WG, "بعيدة، خود الطاكسي", "Wat is het advies?", ["neem een taxi", "ga te voet", "neem de bus"], "Het is ver: *bʿīda*."),
    ]),
    ("De weg vragen en uitleggen", [
        iv(WG, "كيفاش ___ للمحطة؟", "Hoe kom ik bij het station?", ["نمشي", "كانمشي", "سير"], "Kale vorm: *nəmši*.", x="محطة"),
        iv(WG, "دوز القنطرة و___ على ليمن.", "Ga over de brug en sla rechtsaf.", ["دور", "كاتدور", "ندور"], "Opdracht: de kale stam.", x="دور"),
        vv(WG, "Geef de opdracht tegen een vrouw:", [("ga rechtdoor", "سيري نيشان", "sīri nīšān"), ("sla af", "دوري", "dūri"), ("stop", "حبسي", "ḥəbsi")], "*-i* erachter."),
        od(WG, "Ga rechtdoor tot de rotonde.", "سير نيشان حتى للرومبوان.", "*Tot*: «حتى ل»."),
        od(WG, "Zet me af naast het postkantoor, alsjeblieft.", "نزلني حدا البوسطة، عافاك.", "«عافاك» maakt het beleefd.", ["عافاك. نزلني حدا البوسطة،"]),
        mk(WG, "Je bent de weg kwijt. Wat zeg je?", ["سمح ليا، تلفت", "سمح ليا، تعطلت", "سمح ليا، وصلت"], "*tləft*: ik ben verdwaald.", x="تلفت"),
    ]),
    ("Vertalen", [
        an(WG, "شعل الكونتور، الله يخليك.", "šʿəl l-kuntūr, ḷḷāh yxəllīk.", ["{zet/doe} de {meter/taxameter} aan{,/} {alstublieft/alsjeblieft}"], "«شعل» ken je van het licht.", x="كونتور"),
        an(WG, "المدينة القديمة قريبة، تقدر تمشي على رجليك.", "l-mdīna l-qdīma qrība, təqdər təmši ʿla rəjlīk.", ["de {medina/oude stad} is {dichtbij/vlakbij}{,/} {je/jij} kunt {te voet gaan/lopen/gaan lopen/te voet/er te voet heen}"], "«على رجليك»: te voet.", x="المدينة القديمة"),
        na(WG, "Ga rechtdoor! (tegen een man)", "سير نيشان", "*sīr nīšān*.", x="سير نيشان"),
        na(WG, "Sla linksaf! (tegen een man)", "دور {على ليسر/عليسر/على اليسر/ليسر}", "*dūr ʿla līsər*.", x="على ليسر"),
        na(WG, "Breng me naar het vliegveld.", "{وصلني/ديني} {للمطار/ل المطار}", "*wəṣṣəlni l-l-maṭār*.", x="وصلني"),
    ]),
    ("Zelf spreken", [spreek(WG, "Leg hardop de weg uit van je huis naar drie plekken (winkel, station, school). Speel daarna een rit met de taxi: instappen, bestemming, de meter, de prijs en uitstappen.",
        """خرج من الدار ودور على ليمن. كمل حتى للفيروج، الحانوت على ليسر. | xrəj mən d-dār u dūr ʿla līmən. kəmməl ḥtta l-l-firūj, l-ḥānūt ʿla līsər. | Ga het huis uit en sla rechtsaf. Ga door tot het stoplicht, de winkel is links.
سلام خويا، وصلني للمحطة. شعل الكونتور، عافاك. نزلني هنا. | slām xūya, wəṣṣəlni l-l-məḥəṭṭa. šʿəl l-kuntūr, ʿāfāk. nəzzəlni hna. | Hallo, breng me naar het station. Zet de meter aan, alsjeblieft. Zet me hier af.""",
        ["Ik gebruikte *sīr, dūr* en *kəmməl*.", "Ik zei *ʿla līmən* en *ʿla līsər*.", "Ik noemde drie herkenningspunten.", "Ik vroeg de chauffeur om de meter en noemde de prijs."],
        "Zeg de volgende keer dat je ergens heen loopt, hardop elke bocht in het Darija.")]),
]
toets = [
    ko(WG, "طاكسي | taxi\nكمل | ga door!\nحبس | stop!\nكيلومتر | kilometer\nعلى رجليك | te voet"),
    mk(WG, "Wat betekent «سير نيشان»?", ["ga rechtdoor", "sla linksaf", "stop hier"], "*nīšān*: recht.", x="سير نيشان"),
    mk(WG, "Wat is het tegenovergestelde van «على ليمن»?", ["على ليسر", "نيشان", "على رجليك"], "Rechts en links.", x="على ليمن"),
    mk(WG, "Wat zeg je als je wilt uitstappen?", ["نزلني هنا", "وصلني هنا", "كمل نيشان"], "*Zet me hier af.*", x="نزلني"),
    mk(WG, "Hoe vraag je de weg naar het ziekenhuis?", ["كيفاش نمشي للسبيطار؟", "كيفاش كانمشي للسبيطار؟", "علاش نمشي للسبيطار؟"], "«كيفاش» + kale vorm.", x="سبيطار"),
    lu(WG, "دوز القنطرة وسير نيشان", "Wat moet je eerst doen?", ["over de brug gaan", "rechtdoor gaan", "rechtsaf slaan"], "*dūz l-qənṭra*: ga over de brug."),
    lu(WG, "وصلني للأوطيل، عافاك", "Waar wil deze persoon heen?", ["naar het hotel", "naar het station", "naar het vliegveld"], "*l-l-uṭīl*."),
    iv(WG, "كمل ___ للرومبوان.", "Ga door tot de rotonde.", ["حتى", "من", "بلا"], "*Tot*: «حتى ل».", x="رومبوان"),
    vv(WG, "Geef de opdracht tegen een man:", [("sla af", "دور", "dūr"), ("ga door", "كمل", "kəmməl"), ("stop", "حبس", "ḥbəs")], "De kale stam."),
    od(WG, "Sla bij het stoplicht rechtsaf.", "ف الفيروج دور على ليمن.", "Eerst het herkenningspunt.", ["دور على ليمن ف الفيروج."]),
    an(WG, "سمح ليا، تلفت. فين جات البوسطة؟", "sməḥ liya, tləft. fīn jāt l-būsṭa?", ["sorry{,/} ik ben {verdwaald/de weg kwijt}. waar is het postkantoor?"], "«فين جات»: waar is, bij een gebouw.", x="تلفت"),
    na(WG, "Zet me hier af, alsjeblieft.", "{نزلني/هبطني/حبس ليا} هنا {عافاك/الله يخليك}", "*nəzzəlni hna, ʿāfāk*.", x="نزلني"),
    na(WG, "Waar is de brug?", "فين {/كاينة /جات }{القنطرة/قنطرة}", "*fīn l-qənṭra?*", x="قنطرة"),
]
les(1, 3, "L36", "De weg en de taxi", "De weg vragen en uitleggen", ["de weg vragen en de uitleg begrijpen.", "zelf de weg uitleggen.", "met een taxi reizen."], wd, gr, oef, toets)

# ───────────────────────────── H09 ─────────────────────────────
gr = [
    gram("Overzicht: één werkwoord, alle vormen",
        tabel(["Wanneer?", "Wel", "Niet"], [
            ["nu, altijd", "كانمشي|kanmši", "ما كانمشيش|ma kanmšīš"], ["voorbij", "مشيت|mšīt", "ما مشيتش|ma mšītš"], ["vroeger altijd", "كنت كانمشي|kunt kanmši", "ما كنتش كانمشي|ma kuntš kanmši"], ["straks", "غادي نمشي|ġādi nəmši", "ما غاديش نمشي|ma ġādīš nəmši"], ["wens", "بغيت نمشي|bġīt nəmši", "ما بغيتش نمشي|ma bġītš nəmši"], ["opdracht", "سير|sīr", "ما تمشيش|ma təmšīš"]], [1, 2]),
        waarom("Kijk naar de rechterkolom. De sandwich pakt telkens het **eerste** woord in: *kanmši, mšīt, kunt, ġādi, bġīt*. Onthoud die ene regel en je kunt in elke tijd *niet* zeggen. Met deze tabel kun je alles vertellen: wat was, is en komt.")),
    gram("Wel of geen ka-?",
        tabel(["Situatie", "Vorm", "Voorbeeld"], [
            ["het gebeurt echt", "met ka-", "كايخدم|kayxdəm"], ["na ġādi", "zonder", "غادي يخدم|ġādi yəxdəm"], ["na willen, kunnen, moeten", "zonder", "خاصو يخدم|xəṣṣu yəxdəm"], ["na bāš", "zonder", "باش يخدم|bāš yəxdəm"], ["na kān (gewoonte)", "met ka-", "كان كايخدم|kān kayxdəm"]], [2]),
        waarom("De vraag is steeds: gebeurt het (of gebeurde het) **echt**? Dan *ka-*. Is het een plan, wens of doel? Dan niet.")),
    gram("Een volledig gesprek",
        vb("""إوا، كيفاش كانت العطلة؟ | iwa, kīfāš kānət l-ʿuṭla? | En, hoe was de vakantie?
زوينة! مشينا لطنجة وشفنا العائلة. | zwīna! mšīna l-ṭanja u šəfna l-ʿāʾila. | Mooi! We zijn naar Tanger gegaan en hebben de familie gezien.
واش عمتو ف البحر؟ | wāš ʿəmtu f l-bḥər? | Hebben jullie in zee gezwommen?
الولاد إييه. أنا ما قدرتش، كان كايضرني ضهري. | l-wlād iyyəh. āna ma qdərtš, kān kayḍərrni ḍəhri. | De kinderen wel. Ik kon niet, ik had pijn in mijn rug.
مسكين! خاصك ترتاح. | məskīn! xəṣṣək tərtāḥ. | Arme jij! Je moet rust nemen.
السيمانة الجاية غادي نمشي عند الطبيب، إن شاء الله. | s-sīmāna j-jāyya ġādi nəmši ʿənd ṭ-ṭbīb, n šāʾ ḷḷāh. | Volgende week ga ik naar de dokter, hopelijk.
سير غدا، ما تتسناش! | sīr ġədda, ma tətsənnāš! | Ga morgen, wacht niet!"""),
        letop("«مسكين» (*məskīn*), voor een vrouw «مسكينة», is *arme jij, arme stakker*. Het klinkt meelevend.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "رخصة | rijbewijs\nمشروع | plan\nممنوع | verboden\nقنطرة | brug\nفرصة | kans"),
        ko(TD, "أول البارح | eergisteren\nهاد الصباح | vanochtend\nبعد غدا | overmorgen\nالعام الجاي | volgend jaar\nزمان | vroeger"),
        lu(WG, "دور على ليمن وحبس", "Wat hoor je?", ["Sla rechtsaf en stop.", "Sla linksaf en stop.", "Ga rechtdoor en stop."], "*ʿla līmən … ḥbəs*."),
        lu(KA, "خاصني نشري الدوا", "Wat hoor je?", ["Ik moet medicijnen kopen.", "Ik wil medicijnen kopen.", "Ik heb medicijnen gekocht."], "*xəṣṣni*: ik moet."),
    ]),
    ("Alle tijden", [
        vv(VT, "Zet «كانشرب» (ik drink) in de andere tijden:", [("verleden", "شربت", "šrəbt"), ("toekomst", "غادي نشرب", "ġādi nəšrəb"), ("na «بغيت»", "نشرب", "nəšrəb")], "Alleen het heden heeft *ka-*."),
        vv(ZW, "Zet «كايشوف» (hij ziet) in de andere tijden:", [("verleden", "شاف", "šāf"), ("toekomst", "غادي يشوف", "ġādi yšūf"), ("na «خاصو»", "يشوف", "yšūf")], "Hij: *y-* vooraan of niets."),
        iv(TK, "غدا ___ الدار.", "Morgen gaan we het huis schoonmaken.", ["غادي نغسلو", "غسلنا", "كانغسلو"], "Morgen: «غادي».", x="غادي"),
        iv(VR, "ملي كانت صغيرة، ختي ___ كاتخاف من الكلاب.", "Toen mijn zus klein was, was ze bang voor honden.", ["كانت", "غادي", "بغات"], "Gewoonte van vroeger: *kānət kat-*.", x="ملي"),
        mk(NV, "Welke ontkenning is goed?", ["ما غاديش نمشي", "غادي ما نمشيش", "ما غادي نمشيش"], "De sandwich om het eerste woord.", x="ما غاديش"),
    ]),
    ("Opdrachten en gesprekken", [
        vh(GB, "Geef de opdracht van «مشا» (gaan):", "msha", "nta nti ntuma", "*sīr, sīri, sīru*.", tijd="gebiedend"),
        mk(GB, "Iemand steekt een sigaret op bij een bordje «ممنوع». Wat zeg je?", ["ما تكميش هنا", "كمي هنا", "ما كاتكميش هنا"], "Verbod: *ma təkmīš*.", x="ممنوع"),
        od(KA, "Ik kan niet komen, ik moet naar het ziekenhuis.", "ما نقدرش نجي، خاصني نمشي للسبيطار.", "Twee keer het kale werkwoord."),
        od(VE, "Gisteren verdwaalde ik en vroeg ik het de politie.", "البارح تلفت وسولت البوليس.", "Twee keer *-t*."),
    ]),
    ("Vertalen", [
        an(TK, "ما غاديش نتعطل، ما تخافش.", "ma ġādīš nətʿəṭṭəl, ma txāfš.", ["ik {zal/ga} niet te laat komen{,/} {wees niet bang/maak je geen zorgen}", "ik kom niet te laat{,/} {wees niet bang/maak je geen zorgen}"], "Toekomst en verbod.", x="ما غاديش"),
        an(VE, "بغينا نشريو التيكي، ولكن الگيشي كان مسدود.", "bġīna nəšriw t-tiki, walākin l-gīši kān məsdūd.", ["{we/wij} wilden {het kaartje/een kaartje/het ticket/een ticket} kopen{,/} maar het loket was {dicht/gesloten}"], "«الگيشي» (*l-gīši*) is *het loket*.", x="تيكي"),
        na(KA, "Ik wil Darija leren.", "{/أنا }بغيت نتعلم {الدارجة/دارجة}", "*bġīt nətʿəlləm d-dārija*.", x="نتعلم"),
        na(ZW, "Heb je de brug gezien?", "{واش /}شفتي {القنطرة/قنطرة}", "*wāš šəfti l-qənṭra?*", x="قنطرة"),
        na(GB, "Vergeet niet! (tegen een man)", "{ما تنساش/ماتنساش}", "*ma tənsāš*.", x="ما تنساش"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel hardop in drie delen over jezelf: hoe het vroeger was, wat je nu doet en wat je gaat doen. Minstens vijf zinnen per deel.",
        """ملي كنت صغيرة، كنت ساكنة ف قرية. مشيت للمدرسة على رجليا. | məlli kunt ṣġīra, kunt sākna f qərya. mšīt l-l-mədrāsa ʿla rəjliyya. | Toen ik klein was, woonde ik in een dorp. Ik ging te voet naar school.
دابا كانخدم ف بنكة. العام الجاي غادي نسافر، حيت بغيت نشوف المغرب كامل. | dāba kanxdəm f bənka. l-ʿām j-jāy ġādi nsāfər, ḥīt bġīt nšūf l-məġrib kāməl. | Nu werk ik bij een bank. Volgend jaar ga ik reizen, want ik wil heel Marokko zien.""",
        ["Deel 1: ik gebruikte *kunt* en de verleden tijd.", "Deel 2: ik gebruikte *ka-*.", "Deel 3: ik gebruikte *ġādi* en *bġīt* zonder *ka-*.", "Ik ontkende minstens drie keer.", "Ik praatte drie minuten zonder te stoppen."],
        "Dit is het verhaal dat je in Marokko het vaakst zult vertellen. Leer het zo goed dat je het kunt dromen.")]),
]
toets = [
    ko(V, "ضروري | noodzakelijk\nعرضة | uitnodiging\nشارع | laan\nبالاك | pas op!\nخبار | nieuws"),
    mk(VT, "Welke vorm is \"zij (één vrouw) begon\"?", ["بدات", "بديت", "كاتبدا"], "*bdāt*.", x="بديت"),
    mk(TK, "Welke vorm is \"zij gaat beginnen\"?", ["غادي تبدا", "غادي كاتبدا", "غادي بدات"], "Kale vorm na «غادي».", x="نبدا"),
    mk(GB, "Je zegt tegen een groep dat ze moeten wachten. Wat zeg je?", ["تسناو", "تسنى", "تسناي"], "*-w*: groep.", x="تسنى"),
    mk(VR, "Hoe zeg je \"Ik had geen rijbewijs\"?", ["ما كانش عندي الرخصة", "ما عنديش كان الرخصة", "ما كنتش الرخصة"], "«كان» krijgt de sandwich.", x="رخصة"),
    lu(TK, "السيمانة الجاية غادي نتلاقاو", "Wat hoor je?", ["Volgende week zien we elkaar.", "Vorige week zagen we elkaar.", "Volgende week zien ze elkaar."], "*j-jāyya … nətlāqāw*."),
    lu(LI, "ما قدرتش ننعس، كانت كاتضرني ودني", "Waarom kon deze persoon niet slapen?", ["oorpijn", "hoofdpijn", "buikpijn"], "*wədni*: mijn oor."),
    iv(KA, "جيت ___ نعاونك.", "Ik ben gekomen om je te helpen.", ["باش", "ملي", "حيت"], "*Om te*: «باش».", x="باش"),
    iv(ZW, "البارح مي ___ ليا الدوا.", "Gisteren bracht mijn moeder mij medicijnen.", ["جابت", "كاتجيب", "جبت"], "Zij: *jābət*.", x="جبت"),
    vt(VT, "Zet «خدم» (werken) in de verleden tijd:", "khdem", "ana hiya huma", "*xdəmt, xədmat, xədmu*."),
    vh(TK, "Zet «جا» (komen) in de toekomst:", "ja", "ana huwa hna", "*ġādi nji, yji, njiw*.", tijd="toekomst"),
    od(WG, "Ga rechtdoor en vergeet niet rechtsaf te slaan.", "سير نيشان وما تنساش تدور على ليمن.", "Na «ما تنساش» volgt het kale werkwoord."),
    an(VE, "مشينا للسبيطار حيت ولدي طاح.", "mšīna l-s-sbīṭār ḥīt wəldi ṭāḥ.", ["{we/wij} {gingen naar het ziekenhuis/zijn naar het ziekenhuis gegaan} {omdat mijn zoon viel/omdat mijn zoon gevallen is/omdat mijn zoon is gevallen/want mijn zoon viel/want mijn zoon is gevallen/omdat mijn zoon was gevallen/omdat mijn zoon gevallen was}"], "*mšīna* wij gingen, *ṭāḥ* hij viel.", x="سبيطار"),
    na(KA, "Ik kan vandaag niet werken.", ["{/أنا }{ما نقدرش/مانقدرش} نخدم اليوم", "اليوم {/أنا }{ما نقدرش/مانقدرش} نخدم"], "*ma nəqdərš nəxdəm l-yūm*.", x="ما نقدرش"),
]
les(1, 3, "H09", "Herhaling periode 3", "Verleden, toekomst en opdrachten", ["vertellen wat was, wat is en wat komt.", "in elke tijd *niet* zeggen.", "een opdracht geven, iets verbieden en de weg uitleggen."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 33 tot en met 36 in je flashcards. De oefeningen gebruiken alles van periode 3.")

# ───────────────────────────── PT3 ─────────────────────────────
toets = [
    ko(V, "طوبيس | bus\nمطعم | restaurant\nبحر | zee\nدوار | dorp\nطيارة | vliegtuig"),
    ko(LI, "راس | hoofd\nكرش | buik\nودن | oor\nركبة | knie\nضهر | rug"),
    ko(V, "ممنوع | verboden\nممكن | mogelijk\nمسدود | gesloten\nخاسر | kapot\nغريب | vreemd"),
    mk(TD, "Wat betekent «هادي يومين»?", ["twee dagen geleden", "over twee dagen", "twee dagen lang"], "«هادي» + tijd: geleden.", x="هادي يومين"),
    mk(V, "Wat betekent «ف اللخر»?", ["uiteindelijk", "helaas", "op een dag"], "*f l-ləxxər*.", x="ف اللخر"),
    # Verleden
    vt(VT, "Zet «كتب» (schrijven) in de verleden tijd:", "kteb", "ana nta huwa hiya", "*-t, -ti, niets, -at*."),
    vt(VT, "Zet «رجع» (terugkomen) in de verleden tijd:", "rjee", "hna ntuma huma", "*-na, -tu, -u*."),
    vt(ZW, "Zet «مشا» (gaan) in de verleden tijd:", "msha", "ana huwa hna", "*mšīt, mša, mšīna*."),
    vt(ZW, "Zet «شاف» (zien) in de verleden tijd:", "shaf", "nta huwa hiya", "*šəfti, šāf, šāfət*."),
    iv(VT, "البارح ___ مع صحابنا.", "Gisteren hebben we met onze vrienden gegeten.", ["كلينا", "كاناكلو", "كلاو"], "Wij, voorbij: *klīna*.", x="كليت"),
    mk(VT, "Wie bedoel je met «خرجتي»?", ["jij (man of vrouw)", "alleen een vrouw", "zij"], "*-ti* is altijd *jij*.", x="خرجت"),
    lu(VE, "شرات الباليزة وسافرات", "Wat hoor je?", ["Zij kocht de koffer en ging op reis.", "Hij kocht de koffer en ging op reis.", "Ik kocht de koffer en ging op reis."], "Twee keer *zij*."),
    od(VE, "Op een dag verdwaalde mijn broer in de bergen.", "واحد النهار خويا تلف ف الجبل.", "*tləf*: hij verdwaalde.", ["واحد النهار تلف خويا ف الجبل."]),
    an(VE, "سولتو، ولكن ما قال ليا والو.", "səwwəltu, walākin ma qāl liya wālu.", ["ik {vroeg het hem/heb het hem gevraagd/heb hem gevraagd/vroeg hem}{,/} maar hij {zei niets tegen mij/zei me niets/heeft niets tegen mij gezegd/zei niets/heeft me niets gezegd}"], "Bij «والو» geen «ش».", x="سولت"),
    na(ZW, "Wat heb je gedaan?", "{شنو/آشنو} درتي", "*šnu dərti?*", x="درت"),
    # Ontkennen
    vt(NV, "Maak ontkennend: «فهم» (begrijpen)", "fhem", "ana huwa hna", "«ش» na de uitgang.", niet=True),
    mk(NV, "Welke zin is goed?", ["ما لقيت حتى واحد", "ما لقيتش حتى واحد", "لقيت حتى واحد"], "Bij *niemand* geen «ش».", x="لقيت"),
    na(NV, "Ik heb niet geslapen.", "{/أنا }{ما /ما}نعستش", "*ma nʿəstš*.", x="نعست"),
    # Vroeger
    vt(VR, "Geef de vorm van \"was / waren\":", "kan", "ana hiya huma", "*kunt, kānət, kānu*."),
    iv(VR, "زمان ___ عندنا حمار.", "Vroeger hadden we een ezel.", ["كان", "كنا", "كاين"], "*Er was bij ons*: «كان عندنا».", x="حمار"),
    mk(VR, "Hoe zeg je \"Ik speelde altijd op straat\"?", ["كنت كانلعب ف الزنقة", "لعبت ف الزنقة", "غادي نلعب ف الزنقة"], "Gewoonte: *kunt* + *kan-*.", x="كنت"),
    # Lichaam en dokter
    iv(LI, "___ يدي.", "Mijn hand doet pijn.", ["كاتضرني", "كايضرني", "كايعجبني"], "«يد» is vrouwelijk.", x="كاتضرني"),
    lu(DO, "فيا الكحة والسخانة", "Welke klachten hoor je?", ["hoest en koorts", "hoest en hoofdpijn", "koorts en duizeligheid"], "*l-kəḥḥa … s-sxāna*."),
    mk(DO, "Welk advies geeft een dokter?", ["خاصك ترتاح", "خاصك تتعطل", "خاصك تطيح"], "*Je moet uitrusten.*", x="خاصك"),
    na(LI, "Mijn hoofd doet pijn.", ["كايضرني راسي", "راسي كايضرني", "فيا حريق الراس"], "*kayḍərrni rāsi*.", x="راس"),
    od(DO, "Neem dit medicijn na het eten.", "خود هاد الدوا بعد الماكلة.", "Opdracht: *xūd*."),
    # Toekomst en kaal werkwoord
    vh(TK, "Zet «مشا» (gaan) in de toekomst:", "msha", "ana huwa hna", "*ġādi nəmši, yəmši, nəmšiw*.", tijd="toekomst"),
    iv(TK, "بنتي ___ تجي غدا.", "Mijn dochter komt morgen niet.", ["ما غاديش", "ماشي غادي", "ما كاينش"], "De sandwich om «غادي».", x="ما غاديش"),
    an(TK, "العام الجاي غادي نشريو دار جديدة.", "l-ʿām j-jāy ġādi nəšriw dār jdīda.", ["volgend jaar {gaan/zullen} {we/wij} een nieuw huis kopen", "volgend jaar kopen {we/wij} een nieuw huis", "{we/wij} gaan volgend jaar een nieuw huis kopen"], "*nəšriw*: wij kopen.", x="العام الجاي"),
    mk(KA, "Welke zin is goed?", ["بغيت نسافر", "بغيت كانسافر", "بغيت سافرت"], "Na «بغيت» het kale werkwoord.", x="نسافر"),
    vv(KA, "Geef de vorm van \"moeten\":", [("ik", "خاصني", "xəṣṣni"), ("hij", "خاصو", "xəṣṣu"), ("wij", "خاصنا", "xəṣṣna")], "*xəṣṣ* + *-ni, -u, -na*."),
    od(KA, "Ik kan niet rijden, ik heb geen rijbewijs.", "ما نقدرش نسوق، ما عنديش الرخصة.", "Twee sandwiches.", ["ما عنديش الرخصة. ما نقدرش نسوق،"]),
    na(KA, "Mag ik binnenkomen?", "{واش /}{ممكن/نقدر} ندخل", "*mumkin nədxəl?*", x="ممكن"),
    # Gebiedende wijs, de weg
    vh(GB, "Geef de opdracht van «گلس» (zitten):", "gles", "nta nti ntuma", "*gləs, gəlsi, gəlsu*.", tijd="gebiedend"),
    mk(GB, "Hoe zeg je \"Ga niet!\" tegen een man?", ["ما تمشيش", "ما سيرش", "ما كاتمشيش"], "Verbod met *t-*.", x="ما تمشيش"),
    lu(GB, "سدي السرجم، عافاك", "Tegen wie praat deze persoon?", ["een vrouw", "een man", "een groep"], "*səddi*: *-i*."),
    lu(WG, "سير نيشان حتى للقنطرة", "Wat moet je doen?", ["rechtdoor tot de brug", "rechtsaf bij de brug", "over de brug en dan links"], "*ḥtta l-l-qənṭra*."),
    iv(WG, "ف الرومبوان ___ على ليسر.", "Sla op de rotonde linksaf.", ["دور", "سير", "جيب"], "*Afslaan*: «دور».", x="دور"),
    na(WG, "Waar is het station?", "فين {/كاينة /جات }{المحطة/لاگار}", "*fīn l-məḥəṭṭa?*", x="محطة"),
    an(WG, "نزلني حدا الفيروج، الله يخليك.", "nəzzəlni ḥda l-firūj, ḷḷāh yxəllīk.", ["zet {me/mij} {naast/bij/vlak bij} het {stoplicht/verkeerslicht} af{,/} {alstublieft/alsjeblieft}", "zet {me/mij} af {naast/bij/vlak bij} het {stoplicht/verkeerslicht}{,/} {alstublieft/alsjeblieft}"], "*nəzzəlni*: zet me af.", x="نزلني"),
]
assert len(toets) == 40, len(toets)
les(1, 3, "PT3", "Periodetoets 3", "Alle leerdoelen van periode 3 (les 25 tot en met 36)", ["**Getoetst:** de verleden tijd, met en zonder ontkenning (L25–L27, L29, L30).", "**Getoetst:** vroeger: *was* en *had* (L28).", "**Getoetst:** het lichaam en de dokter (L31, L32).", "**Getoetst:** toekomst, willen, kunnen en moeten (L33, L34).", "**Getoetst:** opdrachten en de weg (L35, L36).", "Geslaagd vanaf 70%. Maak eerst H09 en herhaal je flashcards."], [], [], [], toets, typ="periodetoets")
