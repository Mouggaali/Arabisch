"""Darija, jaar 1 periode 2 blok 6: L21 t/m L24, H06, PT2 en NE1.  Gebruik: py tools/darija/p2_blok6.py (na werkwoorden_p2.py)"""
from dlib import *
tags(da_willen="Willen en lekker vinden", da_bestellen="Bestellen en beleefd vragen", da_tijd="Klok, dagen en dagdelen", da_lezen="Een korte tekst begrijpen")
V, G, D, P, N, H, Z, F, M, L_, B, W, Q = "da-woorden", "da-groeten", "da-gesprek", "da-voornaamwoorden", "da-naam", "da-herkomst", "da-zijn", "da-geslacht", "da-meervoud", "da-lidwoord", "da-bijvoeglijk", "da-aanwijzen", "da-vragen"
T, E, K, O, S, Y, KN, PL, C = "da-getallen", "da-hebben", "da-familie", "da-ontkenning", "da-gevoel", "da-dyal", "da-kayn", "da-plaats", "da-kleuren"
PR, HD, NH, DG, WI, BE, TD, LE = "da-prijzen", "da-heden", "da-niet-heden", "da-dagelijks", "da-willen", "da-bestellen", "da-tijd", "da-lezen"

# ───────────────────────────── L21 ─────────────────────────────
wd = woorden(1, 2, "L21", """
بغيت | bġīt | ik wil | werkwoord
كايعجبني | kayʿjəbni | ik vind het lekker, leuk of mooi (mannelijk ding) | werkwoord
كاتعجبني | katʿjəbni | ik vind het lekker, leuk of mooi (vrouwelijk ding) | werkwoord
طاجين | ṭājīn | tajine (stoofpot) | zelfstandig naamwoord | | طجين
كسكسو | ksəksu | couscous | zelfstandig naamwoord | Traditioneel op vrijdag. Je hoort ook *səksu*. | سكسو;الكسكس
حريرة | ḥrīra | harira (soep) | zelfstandig naamwoord
دجاج | djāj | kip | zelfstandig naamwoord
بطاطا | bṭāṭa | aardappelen | zelfstandig naamwoord
مطيشة | maṭīša | tomaten | zelfstandig naamwoord | | ماطيشة
بصلة | bəṣla | ui, uien | zelfstandig naamwoord
خيزو | xizzu | wortels | zelfstandig naamwoord
زيتون | zītūn | olijven | zelfstandig naamwoord
زيت | zīt | olie | zelfstandig naamwoord | «زيت العود» (*zīt l-ʿūd*) is olijfolie.
ملحة | məlḥa | zout | zelfstandig naamwoord
عسل | ʿsəl | honing | zelfstandig naamwoord
زبدة | zəbda | boter | zelfstandig naamwoord
بيضة | bīḍa | ei | zelfstandig naamwoord | Meer eieren: «بيض» (*bīḍ*). Klinkt net als *wit* voor een vrouwelijk woord.
تفاح | təffāḥ | appels | zelfstandig naamwoord
بنان | bānān | bananen | zelfstandig naamwoord | | بانان
دلاح | dəllāḥ | watermeloen | zelfstandig naamwoord
عصير | ʿaṣīr | sap | zelfstandig naamwoord
بنين | bnīn | lekker | bijvoeglijk naamwoord | Alleen voor eten en drinken.
حلو | ḥlu | zoet | bijvoeglijk naamwoord | Vrouwelijk: «حلوة» (*ḥluwwa*).
حار | ḥārr | pittig, scherp | bijvoeglijk naamwoord
شبعان | šəbʿān | vol, verzadigd | bijvoeglijk naamwoord | Vrouw: «شبعانة». Zeg het als je echt genoeg hebt.
""")
gr = [
    gram("Ik wil: bġīt",
        vb("""بغيت الما، عافاك. | bġīt l-ma, ʿāfāk. | Ik wil water, alsjeblieft.
شنو بغيتي؟ | šnu bġīti? | Wat wil je?
سلمى بغات الطاجين. | Salma bġāt ṭ-ṭājīn. | Salma wil tajine."""),
        tekst("*Willen* is een buitenbeentje: het heeft geen *ka-*, en de persoon staat **achteraan**."),
        tabel(["Wie", "Willen", "Niet willen"], [
            ["ik", "بغيت|bġīt", "ما بغيتش|ma bġītš"], ["jij (man en vrouw)", "بغيتي|bġīti", "ما بغيتيش|ma bġītīš"], ["hij", "بغا|bġa", "ما بغاش|ma bġāš"], ["zij", "بغات|bġāt", "ما بغاتش|ma bġātš"],
            ["wij", "بغينا|bġīna", "ما بغيناش|ma bġīnāš"], ["jullie", "بغيتو|bġītu", "ما بغيتوش|ma bġītūš"], ["zij (groep)", "بغاو|bġāw", "ما بغاوش|ma bġāwš"]], [1, 2]),
        waarom("«بغيت» is eigenlijk de **verleden tijd**: *ik kreeg zin in*. Als je zin gekregen hebt, wil je het nu. In les 25 leer je de verleden tijd, en dan herken je al deze uitgangen: *-t, -ti, -a, -āt, -na, -tu, -āw*. Je leert ze hier dus alvast."),
        letop("Met *ka-* verandert de betekenis: «كانبغي القهوة» is *ik houd van koffie* (altijd), «بغيت القهوة» is *ik wil koffie* (nu).")),
    gram("Lekker vinden: het bevalt mij",
        vb("""كايعجبني الكسكسو. | kayʿjəbni l-ksəksu. | Ik vind couscous lekker.
كاتعجبني الحريرة. | katʿjəbni l-ḥrīra. | Ik vind harira lekker.
واش كايعجبك أتاي؟ | wāš kayʿəjbək atāy? | Vind je thee lekker?"""),
        tekst("Letterlijk zeg je *de couscous bevalt mij*. Het **eten** is dus wie het doet: mannelijk *kay-*, vrouwelijk *kat-*. De persoon die het lekker vindt, plakt achteraan: **-ni** (mij), **-k** (jou), **-u** (hem), **-ha** (haar)."),
        waarom("Wij hebben ook zo'n omgekeerd werkwoord: *het smaakt mij, het spijt me*. Denk bij *kayʿjəbni* aan *het bevalt me*, dan klopt alles vanzelf."),
        letop("Alleen bij een werkwoord is *mij* **-ni** in plaats van *-i*. Ontkennen gaat met de sandwich: «ما كايعجبنيش الحوت» (*ik vind vis niet lekker*).")),
    gram("Gesprek: wat eten we vandaag?",
        vb("""شنو بغيتي تاكل اليوم؟ | šnu bġīti tākul l-yūm? | Wat wil je vandaag eten?
بغيت الطاجين بالدجاج والزيتون. | bġīt ṭ-ṭājīn b-d-djāj u z-zītūn. | Ik wil tajine met kip en olijven.
واش كايعجبك الحار؟ | wāš kayʿəjbək l-ḥārr? | Houd je van pittig?
لا، ما كايعجبنيش بزاف. | la, ma kayʿjəbnīš bəzzāf. | Nee, niet zo erg.
واخا. ومن بعد كاين الدلاح. | wāxxa. u mən bəʿd kāyn d-dəllāḥ. | Oké. En daarna is er watermeloen.
مم، بنين! | mmm, bnīn! | Mmm, lekker!"""),
        letop("Na «بغيتي» staat het tweede werkwoord zonder *ka-*: «بغيتي تاكل». Dat leer je helemaal in les 34; onthoud nu alleen deze zin.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "دجاج | kip\nبطاطا | aardappelen\nمطيشة | tomaten\nخيزو | wortels\nبيضة | ei"),
        ko(V, "زيت | olie\nملحة | zout\nعسل | honing\nزبدة | boter\nعصير | sap"),
        lu(V, "حلو", "Wat hoor je?", ["zoet", "pittig", "lekker"], "Je hoorde «حلو» (*ḥlu*)."),
        mk(V, "Je hebt genoeg gegeten. Wat zeg je?", ["أنا شبعان", "أنا بنين", "أنا حار"], "*šəbʿān*: vol. «بنين» zeg je alleen over eten.", x="شبعان"),
        mk(V, "Op welke dag eten veel families couscous?", ["vrijdag", "maandag", "zondag"], "Na het vrijdaggebed eet de familie samen.", x="كسكسو"),
    ]),
    ("Ik wil, jij wilt", [
        vv(WI, "Vervoeg \"willen\":", [("ik", "بغيت", "bġīt"), ("jij", "بغيتي", "bġīti"), ("hij", "بغا", "bġa"), ("zij (één vrouw)", "بغات", "bġāt"), ("wij", "بغينا", "bġīna")], "De persoon staat achteraan."),
        iv(WI, "كريم ___ البيض.", "Karim wil eieren.", ["بغا", "بغيت", "بغات"], "Hij: *bġa*.", x="بيضة"),
        iv(WI, "الولاد ___ العصير.", "De kinderen willen sap.", ["بغاو", "بغا", "بغينا"], "Zij (groep): *bġāw*.", x="عصير"),
        mk(WI, "Wat is het verschil tussen «بغيت أتاي» en «كانبغي أتاي»?", ["*ik wil thee* en *ik houd van thee*", "*ik houd van thee* en *ik wil thee*", "Er is geen verschil."], "Zonder *ka-* is het een wens van nu.", x="بغيت"),
        lu(WI, "ما بغيتش السكر", "Wat hoor je?", ["Ik wil geen suiker.", "Ik wil suiker.", "Jij wilt geen suiker."], "*ma bġītš*."),
    ]),
    ("Lekker of niet?", [
        iv(WI, "___ الحريرة.", "Ik vind harira lekker.", ["كاتعجبني", "كايعجبني", "كانعجبني"], "«حريرة» is vrouwelijk: *kat-*.", x="كاتعجبني"),
        iv(WI, "___ الدجاج.", "Ik vind kip lekker.", ["كايعجبني", "كاتعجبني", "بغا"], "«دجاج» is mannelijk: *kay-*.", x="كايعجبني"),
        od(WI, "Vind je tajine met olijven lekker?", "واش كايعجبك الطاجين بالزيتون؟", "*Bevalt jou de tajine met de olijven?*"),
        od(WI, "Ik vind vis niet lekker, ik wil kip.", "ما كايعجبنيش الحوت، بغيت الدجاج.", "Eerst de sandwich, dan de wens.", ["بغيت الدجاج. ما كايعجبنيش الحوت،"]),
    ]),
    ("Vertalen", [
        an(WI, "شنو بغيتو؟", "šnu bġītu?", ["wat willen jullie?"], "*-tu* is *jullie*.", x="بغيت"),
        an(V, "الماكلة بنينة ولكن حارة.", "l-mākla bnīna walākin ḥārra.", ["het eten is lekker{,/} maar {pittig/scherp/heet}"], "«ماكلة» is vrouwelijk.", x="بنين"),
        na(WI, "Ik wil een appel.", "بغيت {تفاحة/التفاح/تفاح/شي تفاحة}", "*bġīt təffāḥa*. Eén appel is «تفاحة».", x="تفاح"),
        na(WI, "Ik vind couscous lekker.", "كايعجبني {الكسكسو/السكسو/كسكسو/الكسكس}", "*kayʿjəbni l-ksəksu*.", x="كسكسو"),
        na(WI, "Wat wil je?", "{شنو/آشنو} بغيتي", "*šnu bġīti?*", x="بغيت"),
    ]),
    ("Zelf spreken", [spreek(WI, "Vertel hardop wat je lekker vindt en wat niet (elk drie dingen). Zeg daarna wat je vandaag wilt eten en drinken.",
        """كايعجبني الطاجين وكاتعجبني الحريرة. ما كايعجبنيش البيض. | kayʿjəbni ṭ-ṭājīn u katʿjəbni l-ḥrīra. ma kayʿjəbnīš l-bīḍ. | Ik vind tajine en harira lekker. Ik vind eieren niet lekker.
اليوم بغيت الكسكسو بالخضرة والعصير ديال الليمون. | l-yūm bġīt l-ksəksu b-l-xəḍra u l-ʿaṣīr dyāl l-līmūn. | Vandaag wil ik couscous met groente en sinaasappelsap.""",
        ["Ik noemde drie dingen die ik lekker vind.", "Ik noemde drie dingen die ik niet lekker vind.", "Ik koos *kay-* of *kat-* passend bij het eten.", "Ik zei wat ik wil met *bġīt*."],
        "Maak je boodschappenlijstje deze week in het Darija.")]),
]
toets = [
    ko(V, "بصلة | ui\nزيتون | olijven\nدلاح | watermeloen\nحار | pittig"),
    mk(V, "Wat zeg je over lekker eten?", ["بنين", "ظريف", "شبعان"], "*bnīn* is *lekker*.", x="بنين"),
    mk(WI, "Welke vorm is \"zij wil\"?", ["بغات", "بغا", "بغيتي"], "Eén vrouw: *bġāt*.", x="بغيت"),
    mk(WI, "Waarom is het «كاتعجبني القهوة» met *kat-*?", ["omdat *qəhwa* vrouwelijk is", "omdat een vrouw spreekt", "omdat het een vraag is"], "Het ding bepaalt de vorm.", x="كاتعجبني"),
    mk(WI, "Hoe zeg je \"Ik houd van muziek\" (altijd)?", ["كانبغي الموسيقى", "بغيت الموسيقى", "عندي الموسيقى"], "Met *ka-* gaat het over altijd.", x="كانبغي"),
    lu(WI, "بغينا الخبز والزبدة", "Wat hoor je?", ["Wij willen brood en boter.", "Zij willen brood en boter.", "Wij willen brood en honing."], "*bġīna* is *wij willen*."),
    lu(WI, "واش كايعجبك العسل؟", "Wat hoor je?", ["Vind je honing lekker?", "Wil je honing?", "Heb je honing?"], "*kayʿəjbək*: het bevalt jou."),
    iv(WI, "نتوما ___ أتاي ولا القهوة؟", "Willen jullie thee of koffie?", ["بغيتو", "بغيتي", "بغاو"], "Jullie: *-tu*. «ولا» (*wəlla*) is *of*.", x="قهوة"),
    vv(WI, "Vervoeg \"willen\":", [("jij", "بغيتي", "bġīti"), ("jullie", "بغيتو", "bġītu"), ("zij (groep)", "بغاو", "bġāw")], "*-ti, -tu, -āw*."),
    od(WI, "Mijn dochter wil geen groente.", "بنتي ما بغاتش الخضرة.", "Zij: *ma bġātš*."),
    an(WI, "ما كايعجبنيش الحليب.", "ma kayʿjəbnīš l-ḥlīb.", ["ik {vind melk niet lekker/houd niet van melk/hou niet van melk/lust geen melk}"], "*Melk bevalt mij niet.*", x="كايعجبني"),
    na(WI, "Ik wil water.", "بغيت {الما/الماء}", "*bġīt l-ma*.", x="بغيت"),
    na(WI, "Hij wil kip.", "{/هو }بغا {الدجاج/دجاج}", "*bġa d-djāj*.", x="دجاج"),
]
les(1, 2, "L21", "Eten en drinken", "Zeggen wat je wilt en lekker vindt", ["zeggen wat ik wil eten of drinken.", "zeggen wat ik wel en niet lekker vind.", "de namen van gewoon eten en drinken gebruiken."], wd, gr, oef, toets)

# ───────────────────────────── L22 ─────────────────────────────
wd = woorden(1, 2, "L22", """
عطيني | ʿṭīni | geef me | werkwoord
جيب ليا | jīb liya | breng me | werkwoord | Tegen een vrouw: «جيبي ليا» (*jībi liya*). | جيبليا
زيدني | zīdni | geef me nog wat | werkwoord
هاك | hāk | alsjeblieft (als je iets geeft) | uitdrukking | Letterlijk: *pak aan*. Tegen een vrouw ook «هاكي» (*hāki*).
الله يخليك | ḷḷāh yxəllīk | alstublieft, wees zo goed | uitdrukking | Letterlijk: *moge God je behouden*. Warmer dan «عافاك».
بصحتك | b-ṣəḥḥtək | eet smakelijk;geniet ervan | uitdrukking | Ook bij een nieuwe jas of een bezoek aan de kapper. | بالصحة;بالصحة والراحة
الله يعطيك الصحة | ḷḷāh yəʿṭīk ṣ-ṣəḥḥa | dank je, als iemand je smakelijk eten wenst | uitdrukking | Het vaste antwoord: *moge God je gezondheid geven*. Ook als compliment: *goed gedaan*.
واخا | wāxxa | oké, goed | tussenwerpsel | | وخا;واخة
صافي | ṣāfi | klaar;genoeg | tussenwerpsel
الحساب | l-ḥsāb | de rekening | zelfstandig naamwoord
كانخلص | kanxəlləṣ | ik betaal | werkwoord
سيرفور | sirfūr | ober | zelfstandig naamwoord | Uit het Frans (*serveur*). Je spreekt hem aan met «خويا» of «سمح ليا». | سربايس;گارسون
نص نص | nəṣṣ nəṣṣ | koffie met half melk | zelfstandig naamwoord | Letterlijk: *half half*.
نعناع | nəʿnāʿ | munt | zelfstandig naamwoord
أتاي بالنعناع | atāy b-n-nəʿnāʿ | muntthee | uitdrukking
قرعة | qərʿa | fles | zelfstandig naamwoord | «قرعة د الما» (*qərʿa d l-ma*), een fles water.
كرواصة | krwāṣa | croissant | zelfstandig naamwoord | | كرواسة;كرواصون
مسمن | msəmmən | msemen (gelaagd pannenkoekje) | zelfstandig naamwoord
حلوة | ḥəlwa | koekje, gebakje | zelfstandig naamwoord
طبسيل | ṭəbsīl | bord | zelfstandig naamwoord | | طبصيل
معلقة | mʿəlqa | lepel | zelfstandig naamwoord | | معلقا
مثلج | mtəlləj | ijskoud, met ijs | bijvoeglijk naamwoord | Familie van «تلاجة». | متلج
""")
gr = [
    gram("Bestellen: ʿṭīni, jīb liya, bġīt",
        vb("""عطيني قرعة د الما، عافاك. | ʿṭīni qərʿa d l-ma, ʿāfāk. | Geef me een fles water, alsjeblieft.
جيب ليا الحساب، الله يخليك. | jīb liya l-ḥsāb, ḷḷāh yxəllīk. | Breng me de rekening, alstublieft.
بغيت واحد النص نص. | bġīt wāḥəd n-nəṣṣ nəṣṣ. | Ik wil graag een koffie half-half."""),
        tekst("Je hebt drie manieren om te bestellen. «عطيني» is *geef me*, «جيب ليا» is *breng me* en «بغيت» is *ik wil graag*. Alle drie zijn gewoon beleefd zodra je er «عافاك» of «الله يخليك» bij zegt."),
        waarom("*Geef me een koffie* klinkt in het Nederlands bot. In het Darija zit de beleefdheid niet in het werkwoord, maar in het woord erachter: een kleine wens voor de ander. Laat die wens dus nooit weg."),
        letop("*-ni* is *mij* direct achter een werkwoord («عطيني»), «ليا» (*liya*) is *voor mij* («جيب ليا»). Je kent «ليا» uit «سمح ليا».")),
    gram("Een koffie: wāḥəd l-",
        vb("""عطيني واحد القهوة. | ʿṭīni wāḥəd l-qəhwa. | Geef me een koffie.
كاين واحد السيرفور ظريف. | kāyn wāḥəd s-sirfūr ḍrīf. | Er is een aardige ober.
جوج أتاي وكرواصة. | jūj atāy u krwāṣa. | Twee thee en een croissant."""),
        tekst("Wil je *een* echt zeggen, dan gebruik je «واحد» **met het lidwoord erachter**: «واحد القهوة», letterlijk *één de koffie*. Het blijft «واحد», ook bij vrouwelijke woorden."),
        waarom("«قهوة» alleen kan *koffie* in het algemeen zijn. Met «واحد ال» pak je er één uit de hele verzameling: *één van de koffies*. Zo begin je ook een verhaal: «واحد الراجل…», *er was eens een man*."),
        letop("Verwar het niet met «كتاب واحد» uit les 9. Staat «واحد» erachter, dan tel je: *één boek, geen twee*.")),
    gram("Vaste zinnen aan tafel",
        vb("""بصحتك! — الله يعطيك الصحة. | b-ṣəḥḥtək! — ḷḷāh yəʿṭīk ṣ-ṣəḥḥa. | Eet smakelijk! — Dank je.
هاك القهوة. — شكرا. | hāk l-qəhwa. — šukran. | Alsjeblieft, je koffie. — Dank je.
زيدني شوية د أتاي. — صافي، شبعان. | zīdni šwiyya d atāy. — ṣāfi, šəbʿān. | Geef me nog wat thee. — Genoeg, ik zit vol."""),
        tekst("Net als bij groeten horen er vaste paren bij het eten. Let op het verschil: **vraag** je iets, dan zeg je «عافاك». **Geef** je iets, dan zeg je «هاك»."),
        waarom("Het Nederlands gebruikt *alsjeblieft* voor allebei. In het Darija zijn het twee tegengestelde momenten: *ʿāfāk* is een wens als je iets nodig hebt, *hāk* is *pak aan*.")),
    gram("Gesprek: in het café",
        vb("""السلام عليكم. شنو بغيتو؟ | s-salāmu ʿlīkum. šnu bġītu? | Goedendag. Wat willen jullie?
أنا بغيت واحد النص نص، عافاك. | āna bġīt wāḥəd n-nəṣṣ nəṣṣ, ʿāfāk. | Ik wil graag een koffie half-half.
وأنا عطيني أتاي بالنعناع، بلا سكر. | u āna ʿṭīni atāy b-n-nəʿnāʿ, bla sukkər. | En voor mij muntthee, zonder suiker.
واش بغيتو المسمن؟ سخون دابا. | wāš bġītu l-msəmmən? sxūn dāba. | Willen jullie msemen? Hij is nu warm.
واخا، جيب لينا جوج. | wāxxa, jīb līna jūj. | Oké, breng ons er twee.
هاك. بصحتكم! | hāk. b-ṣəḥḥətkum! | Alsjeblieft. Eet smakelijk!
خويا، الحساب الله يخليك. | xūya, l-ḥsāb ḷḷāh yxəllīk. | Ober, de rekening alstublieft.
تلاتين درهم. | tlātīn dərhəm. | Dertig dirham.""")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "الحساب | de rekening\nقرعة | fles\nطبسيل | bord\nمعلقة | lepel\nنعناع | munt"),
        ko(V, "واخا | oké\nصافي | klaar, genoeg\nهاك | alsjeblieft (geven)\nعطيني | geef me\nزيدني | geef me nog wat"),
        mk(V, "Wat krijg je als je een «نص نص» bestelt?", ["koffie met half melk", "een half brood", "twee glazen thee"], "*Half half*: koffie en melk.", x="نص نص"),
        lu(V, "كرواصة", "Wat hoor je?", ["croissant", "fles", "koekje"], "Je hoorde «كرواصة» (*krwāṣa*)."),
    ]),
    ("Wat zeg je?", [
        mk(BE, "Je geeft iemand een glas water. Wat zeg je?", ["هاك", "عافاك", "بلا جميل"], "Bij geven: «هاك».", x="هاك"),
        mk(BE, "Iemand zegt «بصحتك!» Wat antwoord je?", ["الله يعطيك الصحة", "بصحتك", "الله يشافيك"], "Het vaste paar. «الله يشافيك» zeg je tegen een zieke.", x="الله يعطيك الصحة"),
        mk(BE, "Je hebt genoeg en wilt niet meer. Wat zeg je?", ["صافي، شبعان", "زيدني، عافاك", "واخا، جيب ليا"], "*Klaar, ik zit vol.*", x="صافي"),
        lu(BE, "جيب ليا الحساب", "Wat wil deze persoon?", ["de rekening", "nog een koffie", "een lepel"], "*l-ḥsāb* is de rekening."),
        lu(BE, "زيدني شوية د السكر", "Wat hoor je?", ["Geef me nog wat suiker.", "Ik wil geen suiker.", "Breng me de suiker."], "*zīdni*: geef me nog wat."),
    ]),
    ("Bestellen", [
        iv(BE, "عطيني واحد ___.", "Geef me een koffie.", ["القهوة", "قهوة", "القهاوي"], "Na «واحد» (*een*) komt het lidwoord.", x="عطيني"),
        iv(BE, "عافاك، جيب ___ معلقة.", "Breng me alsjeblieft een lepel.", ["ليا", "ني", "ديالي"], "*Voor mij* is «ليا».", x="جيب ليا"),
        od(BE, "Geef me een fles ijskoud water, alsjeblieft.", "عطيني قرعة د الما مثلج، عافاك.", "«عافاك» achteraan maakt het beleefd.", ["عافاك. عطيني قرعة د الما مثلج،"]),
        od(BE, "Ik wil muntthee en een koekje.", "بغيت أتاي بالنعناع وحلوة.", "*Met munt*: «بالنعناع».", ["بغيت وحلوة. أتاي بالنعناع"]),
        vv(BE, "Geef het Darija:", [("geef me", "عطيني", "ʿṭīni"), ("breng me", "جيب ليا", "jīb liya"), ("ik wil", "بغيت", "bġīt")], "De drie manieren om te bestellen."),
    ]),
    ("Vertalen", [
        an(BE, "شحال الحساب؟ خمسة وعشرين درهم.", "šḥāl l-ḥsāb? xəmsa u ʿəšrīn dərhəm.", ["{hoeveel/wat} is de rekening? {vijfentwintig/25} dirham"], "«الحساب» is *de rekening*.", x="الحساب"),
        an(BE, "اليوم أنا كانخلص!", "l-yūm āna kanxəlləṣ!", ["vandaag betaal ik!", "ik betaal vandaag!"], "Een zin om vrienden mee te maken. «أنا» geeft nadruk.", x="كانخلص"),
        na(BE, "Eet smakelijk!", "{بصحتك/بصحتكم/بالصحة/بالصحة والراحة}", "*b-ṣəḥḥtək!*", x="بصحتك"),
        na(BE, "De rekening, alsjeblieft.", "الحساب {عافاك/الله يخليك}", "*l-ḥsāb, ʿāfāk*.", x="الحساب"),
        na(BE, "Geef me een lepel.", "عطيني {معلقة/واحد المعلقة/شي معلقة}", "*ʿṭīni mʿəlqa*.", x="معلقة"),
    ]),
    ("Zelf spreken", [spreek(BE, "Speel hardop een bezoek aan een café: groeten, voor twee personen bestellen, iets extra's vragen, eet smakelijk wensen en betalen. Speel ook de ober.",
        """سلام خويا. عطيني واحد القهوة وواحد العصير، عافاك. | slām xūya. ʿṭīni wāḥəd l-qəhwa u wāḥəd l-ʿaṣīr, ʿāfāk. | Hoi. Geef me een koffie en een sap, alsjeblieft.
هاك، بصحتك! — الله يعطيك الصحة. شحال الحساب؟ | hāk, b-ṣəḥḥtək! — ḷḷāh yəʿṭīk ṣ-ṣəḥḥa. šḥāl l-ḥsāb? | Alsjeblieft, eet smakelijk! — Dank je. Hoeveel is de rekening?""",
        ["Ik bestelde op twee verschillende manieren.", "Ik gebruikte *ʿāfāk* of *ḷḷāh yxəllīk*.", "Ik gebruikte *hāk* bij het geven.", "Ik gebruikte *b-ṣəḥḥtək* met het antwoord.", "Ik vroeg de rekening en noemde een bedrag."],
        "Is er een Marokkaanse bakker of een theehuis in de buurt? Bestel daar deze week echt iets.")]),
]
toets = [
    ko(V, "سيرفور | ober\nحلوة | koekje\nمثلج | ijskoud\nكانخلص | ik betaal"),
    mk(V, "Wat betekent «واخا»?", ["oké", "genoeg", "alsjeblieft"], "*wāxxa* is *oké*.", x="واخا"),
    mk(BE, "Wat is het verschil tussen «عافاك» en «هاك»?", ["vragen en geven", "geven en vragen", "man en vrouw"], "*ʿāfāk* als je vraagt, *hāk* als je geeft.", x="هاك"),
    mk(BE, "Hoe zeg je \"een fles\" als je er één bestelt?", ["واحد القرعة", "وحدة قرعة ال", "القرعة د واحد"], "«واحد» + lidwoord, ook bij vrouwelijke woorden.", x="قرعة"),
    mk(BE, "Welke zin is het beleefdst?", ["عطيني الما، الله يخليك", "عطيني الما", "الما دابا"], "De wens erachter maakt het beleefd.", x="الله يخليك"),
    lu(BE, "بغيت أتاي بلا سكر", "Wat hoor je?", ["Ik wil thee zonder suiker.", "Ik wil thee met suiker.", "Ik wil koffie zonder suiker."], "*bla* is *zonder*."),
    lu(BE, "هاك الحساب", "Wat gebeurt er?", ["Iemand geeft de rekening.", "Iemand vraagt de rekening.", "Iemand betaalt niet."], "*hāk*: pak aan."),
    iv(BE, "___ ليا الطبسيل، عافاك.", "Breng me het bord, alsjeblieft.", ["جيب", "هاك", "كانجيب"], "*Breng me*: «جيب ليا».", x="جيب ليا"),
    vv(BE, "Geef het Darija:", [("geef me", "عطيني", "ʿṭīni"), ("geef me nog wat", "زيدني", "zīdni"), ("oké", "واخا", "wāxxa")], "Onmisbaar aan tafel."),
    od(BE, "Breng ons twee koffie en een croissant.", "جيب لينا جوج قهوة وكرواصة.", "*Voor ons* is «لينا».", ["جيب لينا وكرواصة. جوج قهوة"]),
    an(BE, "عطيني واحد النص نص، الله يخليك.", "ʿṭīni wāḥəd n-nəṣṣ nəṣṣ, ḷḷāh yxəllīk.", ["geef me {een/één} {koffie half-half/koffie half half/half-half/half half/koffie met half melk/koffie met melk/koffie verkeerd}{,/} {alstublieft/alsjeblieft}"], "«الله يخليك» is extra beleefd.", x="نص نص"),
    na(BE, "Geef me water, alsjeblieft.", "عطيني {الما/الماء/شوية د الما} {عافاك/الله يخليك}", "*ʿṭīni l-ma, ʿāfāk*.", x="عطيني"),
    na(BE, "Ik betaal.", "{/أنا }كانخلص", "*kanxəlləṣ*.", x="كانخلص"),
]
les(1, 2, "L22", "In het café", "Bestellen en beleefd vragen", ["iets bestellen in een café.", "beleefd om iets vragen en iets aanreiken.", "de vaste zinnen aan tafel gebruiken."], wd, gr, oef, toets)

# ───────────────────────────── L23 ─────────────────────────────
wd = woorden(1, 2, "L23", """
شحال هادي ف الساعة؟ | šḥāl hādi f s-sāʿa? | hoe laat is het? | uitdrukking | | شحال الساعة;شحال ف الساعة
ساعة | sāʿa | uur;klok | zelfstandig naamwoord | | ساعا
دقيقة | dqīqa | minuut | zelfstandig naamwoord | Meer minuten: «دقايق» (*dqāyəq*).
ونص | u nəṣṣ | half (… en een half) | uitdrukking
وربع | u rbəʿ | kwart over | uitdrukking | | وروبع
قل ربع | qəll rbəʿ | kwart voor | uitdrukking | Letterlijk: *min een kwart*. | قل روبع;لاروب
الاتنين | l-tnīn | maandag | zelfstandig naamwoord | | التنين;الإثنين
التلات | t-tlāt | dinsdag | zelfstandig naamwoord | | الثلاثاء;التلاتة
الاربع | l-arbəʿ | woensdag | zelfstandig naamwoord | | الأربعاء;لاربع
الخميس | l-xmīs | donderdag | zelfstandig naamwoord
الجمعة | j-jəmʿa | vrijdag | zelfstandig naamwoord
السبت | s-səbt | zaterdag | zelfstandig naamwoord
الحد | l-ḥədd | zondag | zelfstandig naamwoord | | الأحد
غدا | ġədda | morgen | bijwoord | Niet verwarren met «الغدا» (*l-ġda*), het middageten. | غدّا
البارح | l-bārəḥ | gisteren | bijwoord
الضهر | ḍ-ḍhər | twaalf uur 's middags, het middaguur | zelfstandig naamwoord | | الظهر
نهار | nhār | dag | zelfstandig naamwoord | «نهار الجمعة» (*nhār j-jəmʿa*), (op) vrijdag.
الويكاند | l-wikānd | het weekend | zelfstandig naamwoord | | الويكند
عطلة | ʿuṭla | vakantie, vrije dag | zelfstandig naamwoord
قبل | qbəl | voor (tijd), eerder | voorzetsel | *Voor* + tijd of ding: «قبل من» (*qbəl mən*) hoor je ook.
حتى ل | ḥtta l | tot | voorzetsel | | حتال
نيشان | nīšān | precies;rechtdoor | bijwoord
تقريبا | təqrībən | ongeveer | bijwoord
نتلاقاو | nətlāqāw | we zien elkaar, laten we afspreken | werkwoord
""")
gr = [
    gram("Hoe laat is het?",
        vb("""شحال هادي ف الساعة؟ | šḥāl hādi f s-sāʿa? | Hoe laat is het?
هادي التلاتة. | hādi t-tlāta. | Het is drie uur.
هادي الجوج نيشان. | hādi j-jūj nīšān. | Het is precies twee uur."""),
        tekst("Je zegt «هادي» (*dit is*) en dan het getal **met lidwoord**. Eén uur is «الوحدة» (*l-wəḥda*), twee uur «الجوج» (*j-jūj*), twaalf uur «الطناش» (*ṭ-ṭnāš*). In snelle spraak hoor je ook «هادي جوج», zonder lidwoord."),
        waarom("Waarom «هادي» en niet «هادا»? Omdat «ساعة» (*uur*) vrouwelijk is, ook als je het woord niet uitspreekt. Daarom is één uur ook «الوحدة» en niet «الواحد»."),
        letop("«شحال هادي» zonder *f s-sāʿa* betekent iets anders: *hoe lang geleden?*")),
    gram("Half drie is twee en een half",
        vb("""هادي الجوج ونص. | hādi j-jūj u nəṣṣ. | Het is half drie.
هادي الربعة وربع. | hādi r-rəbʿa u rbəʿ. | Het is kwart over vier.
هادي الخمسة قل ربع. | hādi l-xəmsa qəll rbəʿ. | Het is kwart voor vijf."""),
        tabel(["Klok", "Darija", "Letterlijk"], [
            ["2.00", "الجوج|j-jūj", "de twee"], ["2.15", "الجوج وربع|j-jūj u rbəʿ", "twee en een kwart"], ["2.30", "الجوج ونص|j-jūj u nəṣṣ", "twee en een half"], ["2.45", "التلاتة قل ربع|t-tlāta qəll rbəʿ", "drie min een kwart"], ["2.10", "الجوج وعشرة|j-jūj u ʿəšra", "twee en tien"]], [1]),
        waarom("Hier gaat het bij Nederlanders vaak mis! Wij kijken bij *half drie* vooruit naar drie. Het Darija telt op vanaf het uur dat al geslagen heeft: *twee en een half*. Bij *kwart voor* tellen beide talen terug."),
        letop("Hoor je «التلاتة ونص», dan is het dus **half vier**. Kom je op half drie, dan ben je een uur te vroeg.")),
    gram("Dagen en afspraken",
        vb("""نتلاقاو نهار الخميس مع الستة. | nətlāqāw nhār l-xmīs mʿa s-sətta. | We zien elkaar donderdag om zes uur.
كانخدم من الاتنين حتى للجمعة. | kanxdəm mən l-tnīn ḥtta l-j-jəmʿa. | Ik werk van maandag tot en met vrijdag.
غدا عندي عطلة. | ġədda ʿəndi ʿuṭla. | Morgen heb ik vrij."""),
        tekst("*Om* + tijd is «مع» (*mʿa*, met) of «ف». Een dag zet je er gewoon bij, vaak met «نهار» ervoor. *Van … tot* is «من … حتى ل»."),
        waarom("De week telt vanaf zondag, *de eerste*: in *l-tnīn* (maandag) hoor je *twee*, in *t-tlāt* drie, in *l-arbəʿ* vier en in *l-xmīs* vijf. Vrijdag is de dag van *jəmʿ*, het samenkomen in de moskee. Dezelfde klanken zitten in «مجموعين», samen."),
        letop("«غدا» (*ġədda*, morgen) en «الغدا» (*l-ġda*, het middageten) schrijf je bijna gelijk. Het lidwoord maakt het verschil.")),
    gram("Gesprek: een afspraak maken",
        vb("""واش عندك الوقت نهار السبت؟ | wāš ʿəndək l-wəqt nhār s-səbt? | Heb je zaterdag tijd?
السبت كانخدم حتى للجوج. | s-səbt kanxdəm ḥtta l-j-jūj. | Zaterdag werk ik tot twee uur.
واخا، نتلاقاو مع التلاتة ونص؟ | wāxxa, nətlāqāw mʿa t-tlāta u nəṣṣ? | Oké, zullen we om half vier afspreken?
مزيان. فين؟ | məzyān. fīn? | Goed. Waar?
ف القهوة، حدا المحطة. | f l-qəhwa, ḥda l-məḥəṭṭa. | In het café, naast het station.
واخا، التلاتة ونص نيشان! | wāxxa, t-tlāta u nəṣṣ nīšān! | Oké, precies half vier!""")),
]
oef = [
    ("Woorden herkennen", [
        ko(TD, "الاتنين | maandag\nالتلات | dinsdag\nالاربع | woensdag\nالخميس | donderdag\nالجمعة | vrijdag"),
        ko(TD, "السبت | zaterdag\nالحد | zondag\nغدا | morgen\nالبارح | gisteren\nعطلة | vakantie"),
        lu(V, "نيشان", "Wat hoor je?", ["precies", "ongeveer", "tot"], "Je hoorde «نيشان» (*nīšān*)."),
        mk(TD, "Vandaag is het «الجمعة». Welke dag is het «غدا»?", ["السبت", "الخميس", "الحد"], "Na vrijdag komt zaterdag.", x="السبت"),
    ]),
    ("Klokkijken", [
        mk(TD, "Hoe laat is het: «هادي الجوج ونص»?", ["half drie", "half twee", "twee uur"], "*Twee en een half* is half drie.", x="ونص"),
        mk(TD, "Het is half acht. Wat zeg je?", ["السبعة ونص", "التمنية ونص", "التمنية قل ربع"], "*Zeven en een half*.", x="ونص"),
        lu(TD, "هادي التسعود وربع", "Hoe laat is het?", ["kwart over negen", "kwart voor negen", "half negen"], "*u rbəʿ*: en een kwart."),
        lu(TD, "هادي العشرة قل ربع", "Hoe laat is het?", ["kwart voor tien", "kwart over tien", "half tien"], "*qəll rbəʿ*: min een kwart."),
        iv(TD, "هادي الخمسة ___.", "Het is half zes.", ["ونص", "وربع", "قل ربع"], "*Vijf en een half* is half zes.", x="ونص"),
        vv(TD, "Schrijf de tijd (zonder «هادي»):", [("1.00", "الوحدة", "l-wəḥda"), ("4.30", "الربعة ونص", "r-rəbʿa u nəṣṣ"), ("6.15", "الستة وربع", "s-sətta u rbəʿ")], "Uur met lidwoord, dan het deel."),
    ]),
    ("Afspreken", [
        iv(TD, "نتلاقاو ___ التمنية.", "We spreken om acht uur af.", ["مع", "من", "تحت"], "*Om* een tijd: «مع».", x="نتلاقاو"),
        iv(TD, "كانخدم من التسعود ___ الخمسة.", "Ik werk van negen tot vijf.", ["حتى ل", "مع", "قبل"], "*Tot* is «حتى ل».", x="حتى ل"),
        od(TD, "Donderdag heb ik een afspraak om tien uur.", "نهار الخميس عندي موعد مع العشرة.", "Dag, wat, tijd.", ["عندي موعد نهار الخميس مع العشرة.", "عندي موعد مع العشرة. نهار الخميس"]),
        od(TD, "Hoe laat is het, alsjeblieft?", "شحال هادي ف الساعة، عافاك؟", "De vaste vraag, met «عافاك»."),
    ]),
    ("Vertalen", [
        an(TD, "الحانوت كايحل مع التسعود.", "l-ḥānūt kayḥəll mʿa t-təsʿūd.", ["{het winkeltje/de winkel} {opent/gaat open/gaat} om {negen/9} uur{/ open}"], "«كايحل» is *opent*; het werkwoord staat in de trainer.", x="ساعة"),
        an(TD, "ف الويكاند كاننوض معطل.", "f l-wikānd kannūḍ mʿəṭṭəl.", ["in het weekend sta ik laat op", "ik sta in het weekend laat op"], "«ف الويكاند»: in het weekend.", x="الويكاند"),
        na(TD, "Hoe laat is het?", ["شحال {هادي ف الساعة/الساعة/هادي فالساعة/ف الساعة}"], "*šḥāl hādi f s-sāʿa?*", x="شحال هادي ف الساعة؟"),
        na(TD, "Het is drie uur.", "{/هادي }{التلاتة/تلاتة}", "*hādi t-tlāta*.", x="تلاتة"),
        na(TD, "Morgen heb ik vrij.", "غدا عندي {عطلة/العطلة}", "*ġədda ʿəndi ʿuṭla*.", x="عطلة"),
    ]),
    ("Zelf spreken", [spreek(TD, "Vertel hardop hoe je week eruitziet: wat je op vijf verschillende dagen doet, met minstens drie kloktijden. Stel daarna een afspraak voor.",
        """من الاتنين حتى للخميس كانخدم. كانخرج مع التمنية وكانرجع مع الستة ونص. | mən l-tnīn ḥtta l-l-xmīs kanxdəm. kanxrəj mʿa t-tmənya u kanrjəʿ mʿa s-sətta u nəṣṣ. | Van maandag tot en met donderdag werk ik. Ik ga om acht uur weg en kom om half zeven terug.
نهار الحد كاناكلو مع العائلة. واش نتلاقاو نهار السبت مع الجوج؟ | nhār l-ḥədd kanāklu mʿa l-ʿāʾila. wāš nətlāqāw nhār s-səbt mʿa j-jūj? | Zondag eten we met de familie. Zullen we zaterdag om twee uur afspreken?""",
        ["Ik noemde vijf dagen.", "Ik noemde drie kloktijden, waarvan één met *u nəṣṣ*.", "Ik gebruikte *mən … ḥtta l*.", "Ik stelde een dag en tijd voor met *nətlāqāw*."],
        "Zeg een week lang elke keer dat je op de klok kijkt de tijd in het Darija.")]),
]
toets = [
    ko(TD, "التلات | dinsdag\nالحد | zondag\nدقيقة | minuut\nقبل | voor (tijd)\nالضهر | het middaguur"),
    mk(V, "Wat betekent «تقريبا»?", ["ongeveer", "precies", "gisteren"], "*təqrībən* is *ongeveer*.", x="تقريبا"),
    mk(TD, "Hoe laat is het: «الستة ونص»?", ["half zeven", "half zes", "kwart over zes"], "*Zes en een half*.", x="ونص"),
    mk(TD, "Het is kwart voor twaalf. Wat zeg je?", ["الطناش قل ربع", "الحضاش وربع", "الطناش وربع"], "*Twaalf min een kwart*.", x="قل ربع"),
    mk(TD, "Welke dag komt na «الاربع»?", ["الخميس", "التلات", "الجمعة"], "Woensdag, donderdag.", x="الخميس"),
    lu(TD, "نتلاقاو نهار الاتنين مع الربعة", "Wat is de afspraak?", ["maandag om vier uur", "maandag om half vier", "dinsdag om vier uur"], "*l-tnīn … r-rəbʿa*."),
    lu(TD, "البارح", "Wat hoor je?", ["gisteren", "morgen", "vandaag"], "Je hoorde «البارح» (*l-bārəḥ*)."),
    iv(TD, "كانفطر مع السبعة ___.", "Ik ontbijt om kwart over zeven.", ["وربع", "ونص", "قل ربع"], "*Zeven en een kwart*.", x="وربع"),
    vv(TD, "Schrijf de tijd (zonder «هادي»):", [("3.00", "التلاتة", "t-tlāta"), ("8.30", "التمنية ونص", "t-tmənya u nəṣṣ"), ("9.45", "العشرة قل ربع", "l-ʿəšra qəll rbəʿ")], "Uur met lidwoord."),
    od(TD, "Vrijdag eten we couscous bij mijn oma.", "نهار الجمعة كاناكلو الكسكسو عند جداتي.", "Dag vooraan; het werkwoord schuift niet.", ["كاناكلو الكسكسو نهار الجمعة عند جداتي.", "كاناكلو الكسكسو عند جداتي. نهار الجمعة"]),
    an(TD, "المدرسة من التمنية حتى للطناش.", "l-mədrāsa mən t-tmənya ḥtta l-ṭ-ṭnāš.", ["{de school/school} {is/duurt} van {acht/8}{/ uur} tot {twaalf/12}{/ uur}"], "«من … حتى ل»: van … tot.", x="حتى ل"),
    na(TD, "Het is half drie.", "{/هادي }{الجوج/جوج} ونص", "*hādi j-jūj u nəṣṣ*.", x="ونص"),
    na(TD, "We zien elkaar morgen.", "{نتلاقاو غدا/غدا نتلاقاو}", "*nətlāqāw ġədda*.", x="نتلاقاو"),
]
les(1, 2, "L23", "Hoe laat is het?", "Klok, dagen en afspraken", ["vragen en zeggen hoe laat het is.", "de dagen van de week gebruiken.", "een tijd en een plek afspreken."], wd, gr, oef, toets)

# ───────────────────────────── L24 ─────────────────────────────
wd = woorden(1, 2, "L24", """
فوقاش | fuqāš | wanneer | vraagwoord | Je hoort ook «إمتى» (*imta*). | إمتى;وقتاش;فوقاس
علاش | ʿlāš | waarom | vraagwoord
كيفاش | kīfāš | hoe | vraagwoord | | كفاش;كي
شمن | šmən | welke, wat voor | vraagwoord | | أشمن;آشمن
شنو قلتي؟ | šnu qəlti? | wat zei je? | uitdrukking
عاود | ʿāwəd | herhaal, zeg nog eens | werkwoord | Beleefd: «عاود عافاك».
بشوية | b-šwiyya | langzaam, rustig | bijwoord | | بشوية عليك
ما فهمتش | ma fhəmtš | ik begreep het niet;ik begrijp het niet | uitdrukking | | مافهمتش;ما فهمت
ما عرفتش | ma ʿrəftš | ik weet het niet, geen idee | uitdrukking | | ماعرفتش
جواب | jwāb | antwoord | zelfstandig naamwoord
ياك؟ | yāk? | toch?, hè? | tussenwerpsel | Vraagt om bevestiging, aan het begin of het eind.
يعني | yəʿni | dus, ik bedoel | tussenwerpsel
زعما | zəʿma | zogenaamd;dat wil zeggen | tussenwerpsel
إوا | iwa | nou, en? | tussenwerpsel | | ايوا;إيوا
طبعا | ṭəbʿan | natuurlijk | bijwoord
يمكن | yəmkən | misschien;het kan | bijwoord
مثلا | mətalan | bijvoorbeeld | bijwoord | | متلا
والله | wəḷḷāh | echt waar, ik zweer het | uitdrukking
كيف كيف | kīf kīf | hetzelfde;maakt niet uit | uitdrukking | Ook in het Frans en in Nederlandse straattaal te horen.
علاش لا | ʿlāš la | waarom niet | uitdrukking
""")
gr = [
    gram("Alle vraagwoorden bij elkaar",
        vb("""فوقاش كاتخدم؟ | fuqāš katxdəm? | Wanneer werk je?
علاش ما كاتاكلش اللحم؟ | ʿlāš ma katākulš l-lḥəm? | Waarom eet je geen vlees?
كيفاش كاتطيبي الحريرة؟ | kīfāš kaṭṭəyybi l-ḥrīra? | Hoe maak je harira?"""),
        tabel(["Vraagwoord", "Nederlands", "Je krijgt als antwoord"], [
            ["شنو|šnu", "wat", "een ding"], ["شكون|škūn", "wie", "een persoon"], ["فين|fīn", "waar", "een plek"], ["منين|mnīn", "waarvandaan", "een herkomst"], ["فوقاش|fuqāš", "wanneer", "een dag of tijd"],
            ["شحال|šḥāl", "hoeveel", "een getal"], ["علاش|ʿlāš", "waarom", "een reden"], ["كيفاش|kīfāš", "hoe", "een manier"], ["شمن|šmən", "welke", "een keuze"], ["ديالمن|dyālmən", "van wie", "een bezitter"]], [0]),
        tekst("Het vraagwoord staat vooraan en de rest van de zin blijft gewoon staan. Je draait dus niets om."),
        waarom("Kijk naar het eind van *ʿlāš*, *kīfāš* en *fuqāš*: overal *-āš*, een oud woord voor *wat*. *ʿla + āš* is *waar-om*, *kīf + āš* *op wat voor manier*, *f-uq(t)-āš* *op welke tijd*. Eén bouwsteen, drie vraagwoorden."),
        letop("«شمن» (*welke*) krijgt het ding zonder lidwoord achter zich: «شمن لون؟» (*welke kleur?*), «شمن نهار؟» (*welke dag?*).")),
    gram("Redding als je het niet begrijpt",
        vb("""سمح ليا، ما فهمتش. | sməḥ liya, ma fhəmtš. | Sorry, ik begrijp het niet.
عاود، عافاك. | ʿāwəd, ʿāfāk. | Zeg het nog eens, alsjeblieft.
بشوية، عافاك. كانتعلم الدارجة. | b-šwiyya, ʿāfāk. kantʿəlləm d-dārija. | Langzaam, alsjeblieft. Ik leer Darija."""),
        tekst("Met deze drie zinnen houd je elk gesprek op gang. Leer ze zo goed dat ze er vanzelf uitkomen."),
        waarom("«ما فهمتش» is verleden tijd: *ik begreep niet* (wat je net zei). Dat is logisch, want het praten is al gebeurd. «ما كانفهمش» gebruik je voor *ik begrijp nooit iets van…*"),
        letop("Schakelt iemand over op Frans of Engels? Zeg vriendelijk: «بالدارجة، عافاك».")),
    gram("Vulwoorden: klink als een Marokkaan",
        vb("""نتا من هولندا، ياك؟ | nta mən hulanda, yāk? | Jij komt uit Nederland, toch?
إوا، شنو كادير؟ | iwa, šnu kaddīr? | Nou, wat doe je?
يعني، ما بغيتيش؟ | yəʿni, ma bġītīš? | Dus je wilt niet?"""),
        tekst("Kleine woorden als «إوا», «يعني», «زعما» en «ياك؟» hebben weinig betekenis, maar ze geven je **bedenktijd** en maken je spraak natuurlijk."),
        waarom("Wij doen precies hetzelfde met *nou, dus, zeg maar, toch?* Wie ze weglaat, klinkt als een lesboek. Wie ze gebruikt, klinkt als iemand die meedoet.")),
    gram("Gesprek: in de trein",
        vb("""سمحي ليا، شمن محطة هادي؟ | səmḥi liya, šmən məḥəṭṭa hādi? | Sorry, welk station is dit?
هادي الرباط. فين غادي؟ | hādi r-rbāṭ. fīn ġādi? | Dit is Rabat. Waar ga je heen?
سمحي ليا، ما فهمتش. عاودي بشوية، عافاك. | səmḥi liya, ma fhəmtš. ʿāwdi b-šwiyya, ʿāfāk. | Sorry, ik begreep het niet. Nog eens, langzaam alsjeblieft.
فين كاتمشي؟ | fīn katmši? | Waar ga je naartoe?
آه! لطنجة. فوقاش كايخرج التران؟ | āh! l-ṭanja. fuqāš kayxrəj t-trān? | O! Naar Tanger. Wanneer vertrekt de trein?
مع الجوج ونص. نتا كاتهضر الدارجة مزيان! | mʿa j-jūj u nəṣṣ. nta kathḍər d-dārija məzyān! | Om half drie. Je spreekt goed Darija!
شكرا! كانتعلم شوية شوية. | šukran! kantʿəlləm šwiyya šwiyya. | Dank je! Ik leer beetje bij beetje."""),
        letop("«غادي» (*ġādi*) is *gaande*: *waar ga je heen?* Je komt het in les 33 tegen bij de toekomst.")),
]
oef = [
    ("Woorden herkennen", [
        ko(Q, "فوقاش | wanneer\nعلاش | waarom\nكيفاش | hoe\nشمن | welke\nشكون | wie"),
        ko(V, "طبعا | natuurlijk\nيمكن | misschien\nمثلا | bijvoorbeeld\nجواب | antwoord\nكيف كيف | hetzelfde"),
        lu(V, "بشوية", "Wat hoor je?", ["langzaam", "misschien", "natuurlijk"], "Je hoorde «بشوية» (*b-šwiyya*)."),
        lu(Q, "علاش لا؟", "Wat hoor je?", ["Waarom niet?", "Waarom?", "Hoe niet?"], "Je hoorde *ʿlāš la*."),
    ]),
    ("Het juiste vraagwoord", [
        iv(Q, "___ كاترجعي للدار؟ مع الستة.", "Wanneer kom je thuis? Om zes uur.", ["فوقاش", "فين", "شحال"], "Het antwoord is een tijd.", x="فوقاش"),
        iv(Q, "___ ما كاتشربش القهوة؟ حيت ما كاتعجبنيش.", "Waarom drink je geen koffie? Omdat ik het niet lekker vind.", ["علاش", "كيفاش", "شكون"], "Het antwoord begint met *omdat* (*ḥīt*).", x="علاش"),
        iv(Q, "___ كاتمشي للخدمة؟ بالبيسكليت.", "Hoe ga je naar je werk? Met de fiets.", ["كيفاش", "فوقاش", "شمن"], "Het antwoord is een manier.", x="كيفاش"),
        iv(Q, "___ لون بغيتي؟ الحمر.", "Welke kleur wil je? De rode.", ["شمن", "شنو", "ديالمن"], "*Welke* + ding zonder lidwoord.", x="شمن"),
        mk(Q, "Iemand antwoordt: «من بلجيكا». Wat was de vraag?", ["منين نتا؟", "فين نتا؟", "شكون نتا؟"], "*Waarvandaan?*", x="منين"),
        mk(Q, "Iemand antwoordt: «ديال ختي». Wat was de vraag?", ["ديالمن هادا؟", "شكون هادا؟", "شحال هادا؟"], "*Van wie?*", x="ديالمن؟"),
    ]),
    ("Het gesprek redden", [
        mk(D, "Iemand praat te snel. Wat zeg je?", ["بشوية، عافاك", "دغيا، عافاك", "كيف كيف"], "*Langzaam, alsjeblieft.* «دغيا» is juist *snel*.", x="بشوية"),
        mk(D, "Je hebt iets niet verstaan. Wat zeg je?", ["عاود، عافاك", "علاش لا", "والله"], "*Zeg het nog eens.*", x="عاود"),
        od(D, "Sorry, ik begreep het niet. Wat zei je?", "سمح ليا، ما فهمتش. شنو قلتي؟", "Drie korte zinnetjes achter elkaar.", ["ما فهمتش. سمح ليا، شنو قلتي؟"]),
        od(Q, "Jij woont in Rabat, toch?", "نتا ساكن ف الرباط، ياك؟", "«ياك؟» vraagt om bevestiging."),
    ]),
    ("Vertalen", [
        an(Q, "فوقاش كاتنعس؟", "fuqāš katnʿəs?", ["wanneer {slaap/ga} {je/jij}{/ slapen}?", "hoe laat ga {je/jij} {slapen/naar bed}?", "wanneer {slaapt/gaat} {ze/zij}{/ slapen}?"], "*kat-* kan *jij* of *zij* zijn.", x="فوقاش"),
        an(D, "يمكن، ما عرفتش.", "yəmkən, ma ʿrəftš.", ["misschien{,/} {ik weet het niet/geen idee/weet ik niet}"], "«ما عرفتش» is ook *geen idee*.", x="ما عرفتش"),
        na(D, "Ik begrijp het niet.", ["{ما فهمتش/مافهمتش}", "{ما كانفهمش/ماكانفهمش}"], "*ma fhəmtš*.", x="ما فهمتش"),
        na(Q, "Waarom?", "علاش", "*ʿlāš?*", x="علاش"),
        na(Q, "Hoe gaat het met je moeder? (letterlijk: hoe is je moeder)", ["{كيفاش/كي} {دايرة /}{مك/يماك}", "كي دايرة {مك/يماك}"], "*kīfāš dāyra mmək?* Ook goed: *ki dāyra mmək?*", x="كيفاش"),
    ]),
    ("Zelf spreken", [spreek(Q, "Interview hardop iemand (echt of verzonnen). Stel tien vragen met minstens acht verschillende vraagwoorden, en geef er korte antwoorden bij.",
        """شنو سميتك؟ منين نتي؟ فين ساكنة؟ مع من؟ | šnu smiytək? mnīn nti? fīn sākna? mʿa mən? | Hoe heet je? Waar kom je vandaan? Waar woon je? Met wie?
فوقاش كاتنوضي؟ كيفاش كاتمشي للخدمة؟ علاش كاتعلمي الدارجة؟ | fuqāš katnūḍi? kīfāš katmši l-l-xədma? ʿlāš kattʿəllmi d-dārija? | Wanneer sta je op? Hoe ga je naar je werk? Waarom leer je Darija?""",
        ["Ik stelde tien vragen.", "Ik gebruikte acht verschillende vraagwoorden.", "Ik gebruikte *b-šwiyya*, *ʿāwəd* of *ma fhəmtš*.", "Ik gebruikte minstens twee vulwoorden (*iwa, yəʿni, yāk*)."],
        "Doe dit interview ook echt, met een buur, collega of familielid. Tien minuten is genoeg.")]),
]
toets = [
    ko(Q, "كيفاش | hoe\nفوقاش | wanneer\nفين | waar\nشحال | hoeveel\nشنو | wat"),
    mk(V, "Wat betekent «ياك؟»", ["toch?", "waarom?", "oké"], "Het vraagt om bevestiging.", x="ياك؟"),
    mk(Q, "Iemand antwoordt: «حيت أنا عيان». Wat was de vraag?", ["علاش؟", "كيفاش؟", "شكون؟"], "*Omdat ik moe ben* hoort bij *waarom*.", x="علاش"),
    mk(Q, "Iemand antwoordt: «نهار الجمعة». Wat was de vraag?", ["فوقاش؟", "فين؟", "منين؟"], "Een dag hoort bij *wanneer*.", x="فوقاش"),
    mk(D, "Welke zin helpt als iemand te snel praat?", ["بشوية، عافاك", "صافي، شكرا", "كيف كيف"], "*Langzaam, alsjeblieft.*", x="بشوية"),
    lu(Q, "كيفاش كاتكتب هاد الكلمة؟", "Wat hoor je?", ["Hoe schrijf je dit woord?", "Waarom schrijf je dit woord?", "Waar schrijf je dit woord?"], "*kīfāš* is *hoe*."),
    lu(D, "طبعا", "Wat hoor je?", ["natuurlijk", "misschien", "bijvoorbeeld"], "Je hoorde *ṭəbʿan*."),
    iv(Q, "___ نهار عندك عطلة؟", "Welke dag heb je vrij?", ["شمن", "شكون", "علاش"], "*Welke* + ding.", x="شمن"),
    vv(Q, "Geef het vraagwoord:", [("waarom", "علاش", "ʿlāš"), ("hoe", "كيفاش", "kīfāš"), ("wie", "شكون", "škūn")], "Uit de tabel van les 24."),
    od(Q, "Waarom wil je niet eten? Ik zit vol.", "علاش ما بغيتيش تاكل؟ شبعان.", "Vraagwoord vooraan, dan de ontkenning."),
    an(D, "عاود بشوية، ما فهمتش.", "ʿāwəd b-šwiyya, ma fhəmtš.", ["{herhaal/zeg} {het /}{langzaam/nog eens langzaam/langzaam nog eens/nog een keer langzaam}{,/} ik {begrijp/begreep/snap/snapte} het niet"], "Een zin om altijd bij je te hebben.", x="عاود"),
    na(Q, "Waar woon je? (tegen een man)", "فين ساكن", "*fīn sākən?*", x="فين"),
    na(D, "Waarom niet?", "علاش لا", "*ʿlāš la?*", x="علاش لا"),
]
les(1, 2, "L24", "Vragen stellen", "Een gesprek op gang houden", ["met alle vraagwoorden vragen stellen.", "iemand vragen iets te herhalen of langzamer te praten.", "vulwoorden gebruiken om natuurlijk te klinken."], wd, gr, oef, toets)

# ───────────────────────────── H06 ─────────────────────────────
gr = [
    gram("Overzicht: wat je na twee periodes kunt",
        tabel(["Je wilt…", "Darija", "Les"], [
            ["jezelf voorstellen", "سميتي … من …|smiyti … mən …", "L02–L03"], ["zeggen wat je hebt", "عندي / ما عنديش|ʿəndi / ma ʿəndīš", "L10, L12"], ["zeggen van wie iets is", "ديالي|dyāli", "L13"], ["zeggen wat er is", "كاين / ما كاينش|kāyn / ma kāynš", "L14"],
            ["vertellen wat je doet", "كانخدم / ما كانخدمش|kanxdəm / ma kanxdəmš", "L18–L20"], ["zeggen wat je wilt", "بغيت|bġīt", "L21"], ["een tijd afspreken", "مع التلاتة ونص|mʿa t-tlāta u nəṣṣ", "L23"], ["doorvragen", "علاش؟ كيفاش؟|ʿlāš? kīfāš?", "L24"]], [1]),
        waarom("Kijk hoeveel je doet met weinig regels: zeven bezitsuitgangen, één bouwpakket voor het heden en één sandwich voor *niet*. De rest is woordenschat, en die groeit vanzelf als je ermee praat.")),
    gram("Een volledig gesprek",
        vb("""سلام! فين كاتمشي؟ | slām! fīn katmši? | Hoi! Waar ga je heen?
كانمشي للسوق. بغيت الخضرة والدجاج. | kanmši l-s-sūq. bġīt l-xəḍra u d-djāj. | Ik ga naar de markt. Ik wil groente en kip.
شنو كاتطيبي اليوم؟ | šnu kaṭṭəyybi l-yūm? | Wat kook je vandaag?
الكسكسو! نهار الجمعة ديما كاناكلوه مجموعين. | l-ksəksu! nhār j-jəmʿa dīma kanāklūh məjmūʿīn. | Couscous! Op vrijdag eten we dat altijd samen.
مزيان! أنا ما كانعرفش نطيبو. | məzyān! āna ma kanʿrəfš nṭəyybu. | Lekker! Ik kan het niet maken.
أجي عندنا! مع الوحدة ونص. | āji ʿəndna! mʿa l-wəḥda u nəṣṣ. | Kom bij ons! Om half twee.
واخا! فين ساكنين؟ | wāxxa! fīn sāknīn? | Oké! Waar wonen jullie?
حدا البوسطة، الدار البيضة. | ḥda l-būsṭa, d-dār l-bīḍa. | Naast het postkantoor, het witte huis."""),
        letop("«أجي» (*āji*) is *kom!* Na «كانعرف» staat het tweede werkwoord zonder *ka-*: «ما كانعرفش نطيبو», *ik weet niet hoe ik het moet koken*.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "دجاج | kip\nالحساب | de rekening\nغدا | morgen\nطبعا | natuurlijk\nبنين | lekker"),
        ko(V, "تلاجة | koelkast\nفرماسيان | apotheek\nسوارت | sleutels\nمعطل | laat\nزرق | blauw"),
        lu(TD, "هادي السبعة ونص", "Hoe laat is het?", ["half acht", "half zeven", "kwart over zeven"], "*Zeven en een half*."),
        lu(PR, "بخمسة وسبعين درهم", "Welke prijs hoor je?", ["75 dirham", "57 dirham", "70 dirham"], "*Vijf-en-zeventig*."),
    ]),
    ("De juiste vorm", [
        vh(HD, "Vervoeg «مشا» (gaan):", "msha", "ana huwa hna huma", "Na de *-i* klinkt *-u* als *-w*."),
        vv(WI, "Vervoeg \"willen\":", [("ik", "بغيت", "bġīt"), ("zij (één vrouw)", "بغات", "bġāt"), ("jullie", "بغيتو", "bġītu")], "De persoon staat achteraan."),
        iv(KN, "ف الجردة ___ شجرة كبيرة.", "In de tuin staat een grote boom.", ["كاينة", "كاين", "كاينين"], "«شجرة» is vrouwelijk.", x="شجرة"),
        iv(NH, "الجيران ___ الدارجة.", "De buren spreken geen Darija.", ["ما كايهضروش", "ما كايهضرش", "ماشي"], "Zij (groep): *ma kay…ūš*.", x="جيران"),
        mk(WI, "Hoe zeg je \"Vind je de soep lekker?\"", ["واش كاتعجبك الحريرة؟", "واش كاتعجبني الحريرة؟", "واش بغيت الحريرة؟"], "*Bevalt jou*: *-k*.", x="حريرة"),
    ]),
    ("In gesprek", [
        mk(Q, "Iemand antwoordt: «مع التمنية». Wat was de vraag?", ["فوقاش كاتخرج؟", "فين كاتخرج؟", "علاش كاتخرج؟"], "Een tijd hoort bij *wanneer*.", x="فوقاش"),
        mk(BE, "Je wilt de rekening. Wat zeg je?", ["الحساب، عافاك", "هاك الحساب", "بصحتك"], "Vragen: «عافاك».", x="الحساب"),
        od(TD, "We spreken zaterdag om vijf uur af in het café.", "نتلاقاو نهار السبت مع الخمسة ف القهوة.", "Dag, tijd, plek.", ["نتلاقاو ف القهوة. نهار السبت مع الخمسة"]),
        od(PL, "Mijn huis is naast de school, links.", "الدار ديالي حدا المدرسة، على ليسر.", "Bezit, plek, richting."),
    ]),
    ("Vertalen", [
        an(NH, "علاش ما كاتاكل والو؟", "ʿlāš ma katākul wālu?", ["waarom eet {je/jij} niets?", "waarom eet {ze/zij} niets?"], "Bij «والو» geen «ش».", x="علاش"),
        an(Y, "الجاكيطة الحمرة ديال صاحبتي.", "j-jākīṭa l-ḥəmra dyāl ṣāḥəbti.", ["de rode jas is van mijn vriendin"], "Kleur, dan bezit.", x="جاكيطة"),
        na(BE, "Geef me een koffie zonder suiker, alsjeblieft.", "عطيني {/واحد }{قهوة/القهوة} بلا {سكر/السكر} {عافاك/الله يخليك}", "*ʿṭīni wāḥəd l-qəhwa bla sukkər, ʿāfāk*.", x="عطيني"),
        na(TD, "Het is kwart over vier.", "{/هادي }{الربعة/ربعة} {وربع/و ربع/وروبع}", "*hādi r-rəbʿa u rbəʿ*.", x="وربع"),
        na(HD, "Wij werken elke dag.", "{/حنا }كانخدمو كل نهار", "*kanxədmu kul nhār*.", x="كل نهار"),
    ]),
    ("Zelf spreken", [spreek(D, "Voer hardop een gesprek van minstens twaalf zinnen: je komt een bekende tegen, vraagt wat diegene doet, spreekt iets af om te eten en zegt wat je wel en niet lekker vindt.",
        """إوا كريم، كي داير؟ شنو كادير هنا؟ | iwa Karīm, ki dāyr? šnu kaddīr hna? | Zo Karim, hoe gaat het? Wat doe je hier?
كانشري الخبز. واش بغيتي نتلاقاو غدا؟ | kanšri l-xubz. wāš bġīti nətlāqāw ġədda? | Ik koop brood. Wil je morgen afspreken?
علاش لا! ولكن ما كاناكلش الحوت. كايعجبني الطاجين. | ʿlāš la! walākin ma kanākulš l-ḥūt. kayʿjəbni ṭ-ṭājīn. | Waarom niet! Maar ik eet geen vis. Ik vind tajine lekker.""",
        ["Ik groette en nam afscheid.", "Ik gebruikte vijf werkwoorden in het heden.", "Ik sprak een dag, tijd en plek af.", "Ik zei wat ik wel en niet lekker vind.", "Ik gebruikte minstens drie vraagwoorden."],
        "Neem het op en vergelijk met je opname van periode 1. Je zult het verschil horen.")]),
]
toets = [
    ko(V, "واخا | oké\nمراية | spiegel\nسبور | sport\nخضرة | groente"),
    mk(Y, "Hoe zeg je \"onze keuken\"?", ["الكوزينة ديالنا", "كوزينة ديالي", "الكوزينة ديالهم"], "*-na* is *ons*.", x="ديالنا"),
    mk(PL, "Wat betekent «بين الدار والمحطة»?", ["tussen het huis en het station", "achter het huis en het station", "van het huis naar het station"], "*bīn* is *tussen*.", x="بين"),
    mk(HD, "Welke vorm is \"zij (groep) drinken\"?", ["كايشربو", "كاتشربو", "كانشربو"], "*kay…u*.", x="كانشرب"),
    mk(TD, "Hoe laat is het: «العشرة ونص»?", ["half elf", "half tien", "kwart over tien"], "*Tien en een half*.", x="ونص"),
    lu(WI, "ما بغاتش القهوة، بغات أتاي", "Wat hoor je?", ["Zij wil geen koffie, zij wil thee.", "Hij wil geen koffie, hij wil thee.", "Zij wil koffie, geen thee."], "*bġāt* is *zij wil*."),
    lu(DG, "كايخرج مع التمنية وكايرجع مع الستة", "Hoe laat komt hij terug?", ["om zes uur", "om acht uur", "om zeven uur"], "*kayrjəʿ mʿa s-sətta*."),
    iv(Q, "___ كاتمشيو للمدرسة؟ بالطوبيس.", "Hoe gaan jullie naar school? Met de bus.", ["كيفاش", "فوقاش", "فين"], "Een manier: *hoe*.", x="كيفاش"),
    iv(C, "بغيت الوردة ___.", "Ik wil de witte bloem.", ["البيضة", "بيضة", "البيض"], "*De witte*: lidwoord en vrouwelijk.", x="بيض"),
    vh(NH, "Maak ontkennend: «كلا» (eten)", "kla", "ana hiya hna", "«ما» … «ش».", niet=True),
    od(DG, "Mijn ouders eten altijd vroeg.", "الواليدين ديما كاياكلو بكري.", "«ديما» vóór of na de persoon.", ["ديما الواليدين كاياكلو بكري.", "ديما كاياكلو بكري. الواليدين"]),
    an(D, "سمح ليا، شنو قلتي؟ ما فهمتش.", "sməḥ liya, šnu qəlti? ma fhəmtš.", ["sorry{,/} wat zei {je/jij}? ik {begreep/begrijp/snap/snapte} het niet"], "Twee reddingszinnen.", x="شنو قلتي؟"),
    na(KN, "Er is geen melk.", "{ما كاينش/ماكاينش} {الحليب/حليب}", "*ma kāynš l-ḥlīb*.", x="ما كاينش"),
    na(WI, "Wij willen de rekening.", "{/حنا }بغينا الحساب", "*bġīna l-ḥsāb*.", x="الحساب"),
]
les(1, 2, "H06", "Herhaling periode 2", "Alle stof van periode 1 en 2", ["een gesprek voeren over mijn dag, eten en afspraken.", "de tegenwoordige tijd met en zonder ontkenning gebruiken.", "vragen stellen, bestellen en een tijd afspreken."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 21 tot en met 24 in je flashcards. De oefeningen gebruiken alles van periode 1 en 2.")

# ───────────────────────────── PT2 ─────────────────────────────
toets = [
    ko(V, "صالون | woonkamer\nدروج | trap\nمخدة | kussen\nسطح | dakterras\nجردة | tuin"),
    ko(V, "بطاطا | aardappelen\nبيضة | ei\nحوت | vis\nعسل | honing\nتفاح | appels"),
    ko(TD, "الاتنين | maandag\nالاربع | woensdag\nالسبت | zaterdag\nغدا | morgen\nالبارح | gisteren"),
    mk(V, "Wat is het tegenovergestelde van «داخل»?", ["برا", "تحت", "بعيد"], "*dāxəl* binnen, *bərra* buiten.", x="برا"),
    mk(V, "Wat betekent «ديما»?", ["altijd", "nooit", "af en toe"], "*dīma*.", x="ديما"),
    # Bezit, er is, plaats, kleur
    mk(Y, "Hoe zeg je \"haar telefoon\"?", ["التيليفون ديالها", "تيليفون ديالو", "التيليفون ديالهم"], "*-ha* is *haar*.", x="ديالها"),
    iv(Y, "هاد السوارت ___ الجيران.", "Deze sleutels zijn van de buren.", ["ديال", "ديالهم", "عند"], "Vóór een persoon: «ديال».", x="سوارت"),
    na(Y, "Van wie is dit?", "{ديالمن/ديال من/ديال شكون} {هادا/هدا/هادي}", "*dyālmən hāda?*", x="ديالمن؟"),
    iv(KN, "___ تلاجة ف الكوزينة.", "Er is een koelkast in de keuken.", ["كاينة", "كاين", "كاينين"], "«تلاجة» is vrouwelijk.", x="تلاجة"),
    mk(KN, "Hoe zeg je \"Er is geen water\"?", ["ما كاينش الما", "ماشي الما", "ما عنديش الما"], "*Er is geen*: *ma kāynš*.", x="ما كاينش"),
    lu(PL, "المحطة حدا البنكة", "Wat hoor je?", ["Het station is naast de bank.", "Het station is achter de bank.", "Het station is ver van de bank."], "*ḥda* is *naast*."),
    od(PL, "De bril ligt onder het boek.", "النضاضر تحت الكتاب.", "Ding + voorzetsel + plaats."),
    vv(C, "Geef de vrouwelijke vorm:", [("حمر", "حمرة", "ḥəmra"), ("كحل", "كحلة", "kəḥla"), ("بيض", "بيضة", "bīḍa")], "De ə springt; *wit* krijgt een lange ī."),
    an(C, "الباب الزرق ديال دارنا.", "l-bāb z-zrəq dyāl dārna.", ["de blauwe deur {is van/van} ons huis"], "Twee keer het lidwoord: *de blauwe deur*.", x="زرق"),
    # Getallen en prijzen
    lu(T, "تمنية وربعين", "Welk getal hoor je?", ["48", "84", "40"], "*Acht-en-veertig*."),
    vv(T, "Schrijf voluit:", [("11", "حضاش", "ḥḍāš"), ("20", "عشرين", "ʿəšrīn"), ("70", "سبعين", "səbʿīn")], "Uit les 17."),
    mk(T, "Hoe zeg je 32?", ["تنين وتلاتين", "جوج وتلاتين", "تلاتة وعشرين"], "In samenstellingen is twee *tnīn*.", x="تلاتين"),
    na(PR, "Hoeveel kost dit?", "{بشحال/شحال} {هادا/هادي/هدا}", "*bəšḥāl hāda?*", x="بشحال؟"),
    # Heden
    vh(HD, "Vervoeg «كتب» (schrijven):", "kteb", "ana nti huwa", "*kanktəb, katkətbi, kayktəb*."),
    vh(HD, "Vervoeg «خرج» (de deur uitgaan):", "khrej", "hna ntuma huma", "*-u* voor een groep."),
    iv(HD, "با ___ الجورنال كل نهار.", "Mijn vader leest elke dag de krant.", ["كايقرا", "كاتقرا", "كانقرا"], "Hij: *kay-*.", x="كانقرا"),
    mk(HD, "Wat betekent «كانشريو»?", ["wij kopen", "ik koop", "zij kopen"], "*kan…w* is *wij*.", x="كانشريو"),
    od(DG, "'s Ochtends drink ik koffie en daarna ga ik naar mijn werk.", "ف الصباح كانشرب القهوة ومن بعد كانمشي للخدمة.", "Dagdeel, werkwoord, *mən bəʿd*, werkwoord."),
    an(DG, "مرة مرة كانعاونو جدي ف الجردة.", "mərra mərra kanʿāwnu jəddi f j-jərda.", ["af en toe helpen {we/wij} {mijn /}opa in de tuin", "{we/wij} helpen {mijn /}opa af en toe in de tuin", "{we/wij} helpen af en toe {mijn /}opa in de tuin"], "*kan…u*: wij.", x="كانعاونو"),
    # Ontkennen
    iv(NH, "ختي ___ اللحم.", "Mijn zus eet geen vlees.", ["ما كاتاكلش", "ما كاياكلش", "ماشي كاتاكل"], "Zij: *ma kat…š*.", x="لحم"),
    mk(NH, "Welke zin is goed?", ["ما كانشوف حتى واحد", "ما كانشوفش حتى واحد", "كانشوف حتى واحد"], "Bij *niemand* geen «ش», maar wel «ما».", x="حتى واحد"),
    na(NH, "Ik begrijp het niet.", ["{ما فهمتش/مافهمتش}", "{ما كانفهمش/ماكانفهمش}"], "*ma fhəmtš* of *ma kanfhəmš*.", x="كانفهم"),
    lu(NH, "عمري ما كانشرب الحليب", "Wat hoor je?", ["Ik drink nooit melk.", "Ik drink altijd melk.", "Ik drink vandaag geen melk."], "*ʿəmmri ma* is *nooit*."),
    # Willen, bestellen
    vv(WI, "Vervoeg \"willen\":", [("jij", "بغيتي", "bġīti"), ("hij", "بغا", "bġa"), ("wij", "بغينا", "bġīna")], "*-ti, -a, -na*."),
    iv(WI, "___ القهوة بزاف.", "Ik vind koffie heel lekker.", ["كاتعجبني", "كايعجبني", "كانعجب"], "«قهوة» is vrouwelijk.", x="كاتعجبني"),
    mk(BE, "Je geeft iemand zijn thee. Wat zeg je?", ["هاك", "عافاك", "الحساب"], "Bij geven: «هاك».", x="هاك"),
    mk(BE, "Wat antwoord je op «بصحتك»?", ["الله يعطيك الصحة", "بلا جميل", "تصبح على خير"], "Het vaste paar aan tafel.", x="الله يعطيك الصحة"),
    na(BE, "Geef me de rekening, alsjeblieft.", ["{عطيني/جيب ليا} الحساب {عافاك/الله يخليك}"], "*ʿṭīni l-ḥsāb, ʿāfāk*.", x="الحساب"),
    # Tijd
    mk(TD, "Hoe laat is het: «التلاتة ونص»?", ["half vier", "half drie", "kwart over drie"], "*Drie en een half*.", x="ونص"),
    lu(TD, "عندي موعد نهار التلات مع الحضاش", "Wanneer is de afspraak?", ["dinsdag om elf uur", "donderdag om elf uur", "dinsdag om twaalf uur"], "*t-tlāt … l-ḥḍāš*."),
    na(TD, "Hoe laat is het?", ["شحال {هادي ف الساعة/الساعة/هادي فالساعة/ف الساعة}"], "*šḥāl hādi f s-sāʿa?*", x="شحال هادي ف الساعة؟"),
    # Vragen
    iv(Q, "___ كاتعلم الدارجة؟ حيت مراتي مغربية.", "Waarom leer je Darija? Omdat mijn vrouw Marokkaanse is.", ["علاش", "فوقاش", "كيفاش"], "*Omdat* hoort bij *waarom*.", x="علاش"),
    mk(Q, "Iemand antwoordt: «ف طنجة». Wat was de vraag?", ["فين ساكن؟", "منين نتا؟", "فوقاش؟"], "«ف» hoort bij *waar*, «من» bij *waarvandaan*.", x="فين"),
    od(Q, "Wanneer eten jullie op zondag?", "فوقاش كاتاكلو نهار الحد؟", "Vraagwoord vooraan, geen omkering."),
    an(D, "بشوية عافاك، كانتعلم الدارجة.", "b-šwiyya ʿāfāk, kantʿəlləm d-dārija.", ["langzaam{,/} {alsjeblieft/alstublieft}{,/} ik leer darija", "rustig aan{,/} alsjeblieft{,/} ik leer darija"], "Je redt er elk gesprek mee.", x="بشوية"),
]
assert len(toets) == 40, len(toets)
les(1, 2, "PT2", "Periodetoets 2", "Alle leerdoelen van periode 2 (les 13 tot en met 24)", ["**Getoetst:** bezit, het huis, plaats en kleur (L13–L16).", "**Getoetst:** getallen tot honderd en prijzen (L17).", "**Getoetst:** de tegenwoordige tijd en de ontkenning (L18–L20).", "**Getoetst:** eten, bestellen, tijd en vragen (L21–L24).", "Geslaagd vanaf 70%. Maak eerst H06 en herhaal je flashcards."], [], [], [], toets, typ="periodetoets")

# ───────────────────────────── NE1 ─────────────────────────────
T1 = "سميتي مريم. أنا من فاس، ولكن ساكنة ف بلجيكا. عندي جوج ولاد. كانخدم ف مدرسة من الاتنين حتى للخميس."
T2 = "نهار الحد كاننوضو معطلين. كانفطرو مجموعين ومن بعد كانمشيو عند جدي. ديما كاناكلو تما الطاجين، ولكن ختي ما كاتاكلش اللحم."
T3 = "سلام كريم! واش نتلاقاو غدا مع الربعة ونص؟ القهوة الجديدة حدا البوسطة زوينة ورخيصة. جيب معاك الكتاب ديالي، عافاك."
toets = [
    # Lezen
    mk(LE, "Waar woont Maryam?", ["in België", "in Fes", "in Nederland"], "*sākna f bəljīka*; ze komt uit Fes.", ar=T1),
    mk(LE, "Hoeveel kinderen heeft Maryam?", ["twee", "drie", "geen"], "*ʿəndi jūj wlād*.", ar=T1),
    mk(LE, "Op welke dag werkt Maryam **niet**?", ["vrijdag", "woensdag", "maandag"], "Ze werkt van maandag tot en met donderdag.", ar=T1),
    mk(LE, "Wat doet de familie eerst op zondag?", ["samen ontbijten", "naar opa gaan", "tajine eten"], "*kanfəṭru məjmūʿīn u mən bəʿd…*", ar=T2),
    mk(LE, "Waar eet de familie tajine?", ["bij opa", "thuis", "in een café"], "*ʿənd jəddi … təmma*.", ar=T2),
    mk(LE, "Wat klopt over de zus?", ["Ze eet geen vlees.", "Ze eet geen groente.", "Ze gaat niet mee."], "*ma katākulš l-lḥəm*.", ar=T2),
    mk(LE, "Hoe laat is de afspraak?", ["half vijf", "half vier", "vier uur"], "*r-rəbʿa u nəṣṣ*: vier en een half.", ar=T3),
    mk(LE, "Wat moet Karim meenemen?", ["een boek", "een cadeau", "geld"], "*jīb mʿāk l-ktāb dyāli*.", ar=T3),
    mk(LE, "Wat wordt er over het café gezegd?", ["mooi en goedkoop", "mooi maar duur", "oud en klein"], "*zwīna u rxīṣa*.", ar=T3),
    # Luisteren
    lu("da-luisteren", "أنا سميتي نادية وخدامة ف بنكة", "Waar werkt Nadia?", ["bij een bank", "op een school", "in een apotheek"], "*f bənka*."),
    lu("da-luisteren", "نتلاقاو نهار الخميس مع السبعة", "Wanneer is de afspraak?", ["donderdag om zeven uur", "dinsdag om zeven uur", "donderdag om negen uur"], "*l-xmīs … s-səbʿa*."),
    lu("da-luisteren", "الجاكيطة بمية وعشرين درهم", "Hoeveel kost de jas?", ["120 dirham", "100 dirham", "20 dirham"], "*myya u ʿəšrīn*."),
    lu("da-luisteren", "فين السوارت؟ فوق التلاجة", "Waar liggen de sleutels?", ["op de koelkast", "in de koelkast", "naast de koelkast"], "*fūq* is *op*."),
    lu("da-luisteren", "ما عنديش الوقت اليوم، أنا مشغول", "Wat zegt deze persoon?", ["Hij heeft vandaag geen tijd.", "Hij heeft vandaag vrij.", "Hij is vandaag ziek."], "*ma ʿəndīš l-wəqt*."),
    lu("da-luisteren", "عطيني قهوة بلا سكر", "Wat bestelt deze persoon?", ["koffie zonder suiker", "koffie met melk", "thee zonder suiker"], "*bla sukkər*."),
    lu("da-luisteren", "النمرة: صفر، ستة، تلاتة، تسعود", "Welke cijfers hoor je?", ["0 6 3 9", "0 6 3 7", "0 5 3 9"], "*ṣifr, sətta, tlāta, təsʿūd*."),
    lu("da-luisteren", "خويا كايلعب الكورة كل نهار", "Wat doet zijn broer elke dag?", ["voetballen", "naar muziek luisteren", "werken"], "*kaylʿəb l-kūra*."),
    # Grammatica
    vv(E, "Geef de vorm van \"hebben\":", [("ik", "عندي", "ʿəndi"), ("zij (één vrouw)", "عندها", "ʿəndha"), ("wij", "عندنا", "ʿəndna")], "*-i, -ha, -na*."),
    vv(F, "Geef de vorm voor een vrouw:", [("مغربي", "مغربية", "məġribiyya"), ("عيان", "عيانة", "ʿəyyāna"), ("طويل", "طويلة", "ṭwīla")], "Met *-a*."),
    vh(HD, "Vervoeg «خدم» (werken):", "khdem", "ana nti huwa hna", "*ka* + persoonsletter + stam + uitgang."),
    vh(NH, "Maak ontkennend: «شرب» (drinken)", "shreb", "ana huwa huma", "«ما» … «ش».", niet=True),
    iv(Z, "هي ___ أستاذة، هي طبيبة.", "Zij is geen lerares, zij is dokter.", ["ماشي", "ما عندهاش", "ما كايناش"], "Zonder werkwoord: «ماشي».", x="ماشي"),
    iv(B, "الدار ___ زوينة.", "Het grote huis is mooi.", ["الكبيرة", "كبيرة", "الكبير"], "Twee keer het lidwoord, vrouwelijk.", x="كبير"),
    iv(W, "___ صحابي من هولندا.", "Dit zijn mijn vrienden uit Nederland.", ["هادو", "هادا", "هادي"], "Meer dan één.", x="هادو"),
    iv(KN, "___ جوج بيوت وحمام.", "Er zijn twee kamers en een badkamer.", ["كاينين", "كاين", "كاينة"], "Meer dan één.", x="كاينين"),
    mk(K, "Hoe zeg je \"jouw broer\"?", ["خوك", "خويا", "الخو ديال"], "Na de lange ū: *-k*.", x="خوك"),
    mk(Y, "Hoe zeg je \"mijn auto\"?", ["الطوموبيل ديالي", "طوموبيلها", "ديالي طوموبيل"], "Lidwoord + ding + *dyāli*.", x="ديالي"),
    od(Q, "Is dit de nieuwe telefoon van jouw zus?", "واش هادا التيليفون الجديد ديال ختك؟", "Eerst *de nieuwe telefoon*, dan de bezitter."),
    od(NH, "Ik eet geen kip, maar ik eet vis.", "ما كاناكلش الدجاج، ولكن كاناكل الحوت.", "Niet en wel."),
    # Woordenschat
    ko(V, "خالتي | mijn tante (kant van moeder)\nساروت | sleutel\nمحطة | station\nبارد | koud\nسيمانة | week"),
    ko(V, "شحال | hoeveel\nعلاش | waarom\nفوقاش | wanneer\nشكون | wie\nفين | waar"),
    mk(V, "Iemand is ziek. Wat zeg je?", ["الله يشافيك", "بصحتك", "متشرفين"], "*Beterschap.*", x="الله يشافيك"),
    mk(V, "Welk woord hoort bij *lekker eten*?", ["بنين", "ظريف", "نقي"], "*bnīn*.", x="بنين"),
    # Schrijven en vertalen
    an(D, "واش عندك خوت؟ إييه، عندي خت وحدة.", "wāš ʿəndək xūt? iyyəh, ʿəndi xt wəḥda.", ["heb {je/jij} {broers en zussen/broers of zussen/broers}? ja{,/} ik heb {een/één} {zus/zusje}"], "«وحدة» is *één* bij een vrouwelijk woord.", x="خوتي"),
    an(DG, "كانرجع للدار مع الستة وكانطيب العشا.", "kanrjəʿ l-d-dār mʿa s-sətta u kanṭəyyəb l-ʿša.", ["ik kom om {zes/6} uur {thuis/naar huis} en {ik /}{kook/maak} {het avondeten/avondeten}"], "*kan-*: ik.", x="كانرجع"),
    na(N, "Ik heet Tom.", "{/أنا }سميتي توم", "*smiyti Tom*.", x="سميتي"),
    na(H, "Ik kom uit Nederland.", "{/أنا }من هولندا", "*āna mən hulanda*.", x="هولندا"),
    na(E, "Ik heb een vraag.", "عندي سؤال", "*ʿəndi suʾāl*.", x="سؤال"),
    na(HD, "Wij spreken Darija.", "{/حنا }كانهضرو {الدارجة/بالدارجة/دارجة}", "*kanhəḍru d-dārija*.", x="كانهضرو"),
    na(WI, "Ik wil thee, alsjeblieft.", "بغيت أتاي {عافاك/الله يخليك}", "*bġīt atāy, ʿāfāk*.", x="أتاي"),
]
assert len(toets) == 40, len(toets)
tags(da_luisteren="Luisteren")
les(1, 2, "NE1", "Niveau-evaluatie A1", "Ben je klaar voor periode 3? Lezen, luisteren, grammatica en woordenschat van periode 1 en 2", ["**Lezen:** drie korte teksten over jezelf, familie en afspraken.", "**Luisteren:** korte zinnen, prijzen, tijden en nummers verstaan.", "**Grammatica:** uitgangen, de tegenwoordige tijd en de ontkenning.", "**Woordenschat en vertalen:** de thema's van periode 1 en 2.", "Advies: ga door naar periode 3 als je in totaal 70% haalt én geen onderdeel onder 60% scoort. Zie de uitslag per onderdeel."], [], [], [], toets, typ="evaluatie")
