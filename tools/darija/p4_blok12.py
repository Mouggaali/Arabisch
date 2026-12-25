"""Darija, jaar 1 periode 4 blok 12: L45 t/m L48, H12, PT4 en NE2.  Gebruik: py tools/darija/p4_blok12.py (na werkwoorden_p4.py)"""
from dlib import *
tags(da_chat="Chatspelling lezen", da_bellen="Bellen en afspreken", da_verbinden="Zinnen verbinden: om te, omdat, daarom", da_werk="Werk en studie", da_bezoek="Vaste wensen en antwoorden", da_verhaal="Mijn verhaal vertellen")
V, D, TD, LE, LU = "da-woorden", "da-gesprek", "da-tijd", "da-lezen", "da-luisteren"
CH, BE, VB, WK, BK, MVH = "da-chat", "da-bellen", "da-verbinden", "da-werk", "da-bezoek", "da-verhaal"
HH, AW, SK, VG, MV, AA, DT, BZ, WE = "da-hem-haar", "da-aan-wie", "da-souk", "da-vergelijken", "da-meervoudsvormen", "da-aantallen", "da-datum", "da-bezig", "da-weer"
VT, NV, VR, TK, KA, GB, HD, ZW = "da-verleden", "da-niet-verleden", "da-vroeger", "da-toekomst", "da-kaal", "da-gebiedend", "da-heden", "da-zwak"

# ───────────────────────────── L45 ─────────────────────────────
wd = woorden(1, 4, "L45", """
ألو | ʾalu | hallo (aan de telefoon) | tussenwerpsel | | الو
عيط ليا | ʿəyyəṭ liya | bel me | werkwoord | Tegen een vrouw: «عيطي ليا» (*ʿəyyṭi liya*).
شكون معايا؟ | škun mʿāya? | met wie spreek ik? | uitdrukking
كاتسمعني؟ | katsməʿni? | hoor je me? | uitdrukking
ما كانسمعكش | ma kansəmʿəkš | ik hoor je niet | uitdrukking | | ماكانسمعكش
على الخط | ʿla l-xəṭṭ | aan de lijn | uitdrukking
ريزو | rīzu | bereik, netwerk | zelfstandig naamwoord | Uit het Frans (*réseau*).
ميساج | misāj | bericht | zelfstandig naamwoord | Uit het Frans (*message*).
فوكال | vukāl | spraakbericht | zelfstandig naamwoord | Uit het Frans (*vocal*). | ڤوكال
واتساب | wāṭsāp | WhatsApp | zelfstandig naamwoord | | واتساپ
گروب | grūp | groep, appgroep | zelfstandig naamwoord | | جروب
أنترنيت | ʾanṭirnit | internet | zelfstandig naamwoord | | انترنيت;الانترنيت
كود | kud | code, wachtwoord | zelfstandig naamwoord
صيفط ليا | ṣīfəṭ liya | stuur me | werkwoord
جاوبني | jāwəbni | antwoord me | werkwoord
طافي | ṭāfi | uit, uitgezet | bijvoeglijk naamwoord | Familie van «طفي».
غلطتي ف النمرة | ġləṭṭi f n-nəmra | je hebt het verkeerde nummer | uitdrukking
مسالي | msāli | vrij, klaar met werk | bijvoeglijk naamwoord | | سالي
نأجلو | nʾəjjlu | (dat) wij uitstellen, verzetten | werkwoord
تافقنا | ttāfəqna | afgesproken | uitdrukking | Letterlijk: *we zijn het eens geworden*. | اتافقنا;تفاهمنا
خلي ليه ميساج | xəlli lih misāj | laat een bericht voor hem achter | uitdrukking
نعاود نعيط ليك | nʿāwəd nʿəyyəṭ līk | ik bel je terug | uitdrukking
""")
gr = [
    gram("Bellen: de vaste zinnen",
        vb("""ألو، شكون معايا؟ | ʾalu, škun mʿāya? | Hallo, met wie spreek ik?
معاك كريم. واش نادية كاينة؟ | mʿāk Karīm. wāš Nādya kāyna? | Je spreekt met Karim. Is Nadia er?
الريزو خايب، نعاود نعيط ليك. | r-rīzu xāyb, nʿāwəd nʿəyyəṭ līk. | Het bereik is slecht, ik bel je terug."""),
        tekst("Bellen doe je **naar** iemand: «عيط ل…». Dus *bel me* is «عيط ليا» en *ik heb haar gebeld* «عيطت ليها»."),
        tabel(["Situatie", "Darija", "Nederlands"], [
            ["opnemen", "ألو، شكون معايا؟|ʾalu, škun mʿāya?", "hallo, met wie?"], ["zeggen wie je bent", "معاك سلمى|mʿāk Salma", "je spreekt met Salma"], ["slecht bereik", "ما كانسمعكش|ma kansəmʿəkš", "ik hoor je niet"], ["afsluiten", "يالاه، بسلامة|yāḷḷāh, b-slāma", "nou, dag"]], [1]),
        waarom("«عيط» is eigenlijk *roepen*. Je roept náár iemand, dus er staat een *l-* voor, net als bij *zeggen tegen* uit les 38. De telefoon kreeg gewoon het oude woord."),
        letop("*Terugbellen* is «نعاود نعيط»: letterlijk *ik herhaal ik bel*. Zo maak je van elk werkwoord *opnieuw*: «عاود قول» (*zeg het nog eens*).")),
    gram("Chatspelling: 3, 7 en 9",
        tekst("In berichtjes schrijven veel Marokkanen Darija met Latijnse letters. Voor klanken die wij niet hebben, gebruiken ze **cijfers die op de Arabische letter lijken**:"),
        tabel(["Chat", "Letter", "Voorbeeld"], [
            ["3", "ع|ʿ", "3afak = ʿāfāk"], ["7", "ح|ḥ", "7it = ḥīt"], ["9", "ق|q", "9ahwa = qəhwa"], ["kh of 5", "خ|x", "khoya = xūya"], ["gh", "غ|ġ", "ghda = ġədda"], ["ch", "ش|š", "chno = šnu"], ["ou", "و|u, w", "mchghoul = məšġūl"]], [1]),
        waarom("Draai een **3** om en je ziet ع. Een **7** lijkt op de bovenkant van ح en een **9** op ق. Dit ontstond toen telefoons nog geen Arabisch toetsenbord hadden. Het bleef, want het is snel. *Ch* en *ou* komen uit het Frans."),
        letop("Er is geen vaste spelling. *Labas, la bas, lbas*: het is allemaal hetzelfde. Lees hardop, dan hoor je het woord.")),
    gram("Een afspraak maken en verzetten",
        vb("""واش نتي مسالية غدا؟ | wāš nti msālya ġədda? | Ben je morgen vrij? (tegen een vrouw)
ما نقدرش غدا. نأجلوها للسبت؟ | ma nəqdərš ġədda. nʾəjjlūha l-s-səbt? | Morgen kan ik niet. Verzetten we het naar zaterdag?
واخا، تافقنا! | wāxxa, ttāfəqna! | Goed, afgesproken!"""),
        tekst("Een voorstel doe je met de *wij*-vorm van het **kale werkwoord**: «نتلاقاو؟» (*zullen we afspreken?*), «نأجلوها؟» (*zullen we het verzetten?*)."),
        waarom("Het is een plan en nog geen feit, dus geen *ka-*. Je kent dit van les 34. Het Nederlands heeft er *zullen we* voor nodig, het Darija alleen een vragende toon.")),
    gram("Gesprek: eerst bellen, dan appen",
        vb("""ألو كريم؟ كاتسمعني؟ | ʾalu Karīm? katsməʿni? | Hallo Karim? Hoor je me?
شوية… أنا ف الطوبيس. شنو كاين؟ | šwiyya… āna f ṭ-ṭūbīs. šnu kāyn? | Een beetje… Ik zit in de bus. Wat is er?
واش غادي تجي العشية؟ | wāš ġādi tji l-ʿšiyya? | Kom je vanavond?
ما كانسمعكش! صيفطي ليا ميساج ف الواتساب. | ma kansəmʿəkš! ṣīfṭi liya misāj f l-wāṭsāp. | Ik hoor je niet! Stuur me een appje.
واخا، غادي ندير ليك فوكال. | wāxxa, ġādi ndīr līk vukāl. | Oké, ik stuur je een spraakbericht.
صافي، ملي نوصل نعاود نعيط ليك. | ṣāfi, məlli nəwṣəl nʿāwəd nʿəyyəṭ līk. | Goed, als ik er ben bel ik je terug."""),
        letop("Het appje dat volgt, zou er zo uit kunnen zien: *Salam khoya, wach ghadi tji l3chiya? Jawbni 3afak!*")),
]
CHAT1 = "سلام خويا! فين نتا؟ عيط ليا ملي تكون مسالي، عافاك."
oef = [
    ("Woorden herkennen", [
        ko(BE, "ريزو | bereik\nميساج | bericht\nفوكال | spraakbericht\nگروب | groep\nطافي | uitgezet"),
        ko(BE, "جاوبني | antwoord me\nصيفط ليا | stuur me\nعيط ليا | bel me\nمسالي | vrij\nتافقنا | afgesproken"),
        lu(BE, "شكون معايا؟", "Wat hoor je?", ["Met wie spreek ik?", "Wie komt er mee?", "Hoor je me?"], "Je hoorde *škun mʿāya?*"),
        mk(BE, "Je hoort alleen gekraak. Wat zeg je?", ["ما كانسمعكش", "تافقنا", "أنا مسالي"], "*Ik hoor je niet.*", x="ما كانسمعكش"),
    ]),
    ("Chatspelling", [
        mk(CH, "Je krijgt een appje: **3afak**. Welk woord is dat?", ["عافاك", "حافاك", "قافاك"], "De 3 is ع.", x="عافاك"),
        mk(CH, "Wat betekent **7it 3yan**?", ["omdat ik moe ben", "mijn huis is ver", "ik heb honger"], "*ḥīt ʿəyyān*: 7 is ح en 3 is ع."),
        mk(CH, "Je leest **9ahwa**. Wat wil deze persoon?", ["koffie", "brood", "hulp"], "De 9 is ق: *qəhwa*.", x="قهوة"),
        mk(CH, "Wat vraagt **chno katdir?**", ["Wat doe je?", "Waar ben je?", "Wanneer kom je?"], "*Ch* is ش: *šnu katdīr?*"),
        mk(CH, "Wat vraagt **fo9ach ghadi tji?**", ["Hoe laat of wanneer kom je?", "Waarom kom je niet?", "Met wie kom je?"], "*fuqāš ġādi tji?*: 9 is ق, gh is غ."),
        mk(CH, "Wat staat hier? **Khti mrida, ma n9drch nji.**", ["Mijn zus is ziek, ik kan niet komen.", "Mijn broer is ziek, hij kan niet komen.", "Mijn zus is ziek, kun jij komen?"], "*xti mrīḍa, ma nəqdərš nji*."),
    ]),
    ("Bellen en afspreken", [
        vh(BE, "Geef de opdracht van «عيط» (bellen):", "eeyyet", "nta nti ntuma", "*ʿəyyəṭ, ʿəyyṭi, ʿəyyṭu*.", tijd="gebiedend"),
        iv(BE, "عيطت ___ البارح ولكن ما جاوباتش.", "Ik heb haar gisteren gebeld, maar ze nam niet op.", ["ليها", "ليه", "معاها"], "Bellen *naar*: «عيط ل».", x="عيط ليا"),
        iv(BE, "التيليفون ديالو ___.", "Zijn telefoon staat uit.", ["طافي", "طافية", "مسالي"], "«تيليفون» is mannelijk.", x="طافي"),
        od(BE, "Zullen we de afspraak naar vrijdag verzetten?", "واش نأجلو الموعد للجمعة؟", "Kale vorm voor een voorstel."),
        lu(BE, "سمح ليا، غلطتي ف النمرة", "Wat zegt deze persoon?", ["dat je verkeerd verbonden bent", "dat je moet terugbellen", "dat de telefoon uit staat"], "*ġləṭṭi f n-nəmra*: je hebt je vergist in het nummer."),
        mk(BE, "Wat moet je doen?", ["bellen", "een foto sturen", "langskomen"], "*ʿəyyəṭ liya məlli tkūn msāli*: bel me als je vrij bent.", ar=CHAT1),
    ]),
    ("Vertalen", [
        an(BE, "ما كاينش الريزو ف الجبل.", "ma kāynš r-rīzu f j-jbəl.", ["er is geen {bereik/netwerk} in {de bergen/het gebergte/de berg}", "in de bergen is {er /}geen {bereik/netwerk}"], "«ما كاينش»: er is geen.", x="ريزو"),
        an(BE, "خلي ليه ميساج، دابا مشغول.", "xəlli lih misāj, dāba məšġūl.", ["laat {een bericht voor hem achter/hem een bericht achter/een bericht achter voor hem}{,/} hij is {nu /}{bezig/druk}{/ nu}"], "«ليه»: voor hem.", x="خلي ليه ميساج"),
        na(BE, "Bel me morgen. (tegen een man)", ["عيط ليا غدا", "غدا عيط ليا"], "*ʿəyyəṭ liya ġədda*.", x="عيط ليا"),
        na(BE, "Stuur me een bericht. (tegen een man)", "صيفط ليا {ميساج/شي ميساج/رسالة}", "*ṣīfəṭ liya misāj*.", x="صيفط ليا"),
        na(BE, "Ik hoor je niet.", "{/أنا }{ما /ما}كانسمعكش", "*ma kansəmʿəkš*.", x="ما كانسمعكش"),
    ]),
    ("Zelf spreken", [spreek(BE, "Speel hardop een telefoongesprek: neem op, vraag wie het is, maak een afspraak, ontdek dat je niet kunt en verzet hem. Spreek daarna een spraakbericht in van een halve minuut.",
        """ألو، معاك سارة. واش نتا مسالي غدا مع الخمسة؟ | ʾalu, mʿāk Sāra. wāš nta msāli ġədda mʿa l-xəmsa? | Hallo, je spreekt met Sara. Ben je morgen om vijf uur vrij?
آه، سمح ليا، عندي موعد. نأجلوها للسبت؟ — تافقنا! | āh, sməḥ liya, ʿəndi muʿid. nʾəjjlūha l-s-səbt? — ttāfəqna! | O, sorry, ik heb een afspraak. Verzetten we het naar zaterdag? — Afgesproken!""",
        ["Ik begon met *ʾalu* en zei wie ik was.", "Ik stelde iets voor met de kale *wij*-vorm.", "Ik verzette de afspraak.", "Mijn spraakbericht duurde dertig seconden."],
        "Stuur je oefenbericht echt naar iemand die Darija spreekt. Een spraakbericht mag je zo vaak opnieuw opnemen als je wilt.")]),
]
toets = [
    ko(BE, "ألو | hallo\nعلى الخط | aan de lijn\nكود | code\nأنترنيت | internet\nنأجلو | (dat) wij verzetten"),
    mk(CH, "Welke letter is de **7** in een appje?", ["ح", "ع", "ق"], "*7it* is «حيت»."),
    mk(CH, "Wat betekent **khoya 3ndo mochkil**?", ["Mijn broer heeft een probleem.", "Mijn broer heeft een auto.", "Mijn zus heeft een probleem."], "*xūya ʿəndu muškil*."),
    mk(CH, "Wat vraagt **wach nta f dar?**", ["Ben je thuis?", "Waar is je huis?", "Kom je naar huis?"], "*wāš nta f d-dār?*"),
    mk(BE, "Je spreekt af en alles is geregeld. Wat zeg je?", ["تافقنا", "غلطتي ف النمرة", "شكون معايا؟"], "*Afgesproken.*", x="تافقنا"),
    lu(BE, "صيفط ليا العنوان ف الواتساب", "Wat wil deze persoon?", ["het adres via WhatsApp", "een foto via WhatsApp", "een telefoontje"], "*l-ʿunwān*: het adres."),
    lu(BE, "دابا ما نقدرش نهضر، نعاود نعيط ليك", "Wat gaat deze persoon doen?", ["later terugbellen", "een bericht sturen", "meteen komen"], "*nʿāwəd nʿəyyəṭ līk*."),
    iv(BE, "مي، عيطي ___ ملي توصلي.", "Mama, bel me als je er bent.", ["ليا", "ليك", "معايا"], "Naar mij: «ليا».", x="عيط ليا"),
    vh(BE, "Zet «صيفط» (sturen) in de toekomst:", "sift", "ana huwa hna", "*ġādi nṣīfəṭ, yṣīfəṭ, nṣīfṭu*.", tijd="toekomst"),
    od(BE, "Je telefoon staat uit, ik heb je drie keer gebeld.", "التيليفون ديالك طافي، عيطت ليك تلاتة د المرات.", "*Bellen naar jou*: «ليك»."),
    an(BE, "واش كاتسمعني؟ الريزو خايب.", "wāš katsməʿni? r-rīzu xāyb.", ["{hoor/kun} {je/jij} {me/mij}{/ horen}? {het bereik/het netwerk} is slecht"], "*-ni*: mij.", x="كاتسمعني؟"),
    na(BE, "Ben je vrij? (tegen een man)", "{واش /}{نتا /}{مسالي/سالي}", "*wāš nta msāli?*", x="مسالي"),
    na(BE, "Met wie spreek ik?", "{شكون معايا/معامن كانهضر/مع من كانهضر}", "*škun mʿāya?*", x="شكون معايا؟"),
]
les(1, 4, "L45", "Bellen en appen", "Een afspraak maken en een bericht lezen", ["een telefoongesprek voeren.", "een appje in chatspelling lezen.", "een afspraak maken en verzetten."], wd, gr, oef, toets)

# ───────────────────────────── L46 ─────────────────────────────
wd = woorden(1, 4, "L46", """
شركة | šarika | bedrijf | zelfstandig naamwoord
معمل | məʿməl | fabriek | zelfstandig naamwoord
بيرو | biru | kantoor, bureau | zelfstandig naamwoord | Uit het Frans.
مدير | mudīr | directeur, baas | zelfstandig naamwoord
زميل | zamīl | collega (man) | zelfstandig naamwoord
زميلة | zamīla | collega (vrouw) | zelfstandig naamwoord
صالير | ṣalīr | salaris | zelfstandig naamwoord | Uit het Frans.
شوماج | šumāj | werkloosheid | zelfstandig naamwoord | «ف الشوماج» (*f š-šumāj*): werkloos.
كونطرا | kunṭra | contract | zelfstandig naamwoord
سطاج | sṭāj | stage | zelfstandig naamwoord | Uit het Frans.
ديپلوم | diplum | diploma | zelfstandig naamwoord | | ديبلوم
جامعة | jāmiʿa | universiteit | zelfstandig naamwoord
درس | dərs | les | zelfstandig naamwoord | Meervoud: «دروس» (*drūs*).
محامي | muḥāmi | advocaat | zelfstandig naamwoord | Vrouwelijk: «محامية» (*muḥāmiya*).
مهندس | muhəndis | ingenieur | zelfstandig naamwoord
نجار | nəjjār | timmerman | zelfstandig naamwoord
بناي | bənnāy | bouwvakker, metselaar | zelfstandig naamwoord
خباز | xəbbāz | bakker | zelfstandig naamwoord
طباخ | ṭəbbāx | kok | zelfstandig naamwoord | Vrouwelijk: «طباخة» (*ṭəbbāxa*).
حلاق | ḥəllāq | kapper | zelfstandig naamwoord | | حفاف
فلاح | fəllāḥ | boer | zelfstandig naamwoord
كانقلب على خدمة | kanqəlləb ʿla xədma | ik zoek werk | uitdrukking
كانقري | kanqərri | ik geef les | werkwoord | Verwar het niet met «كانقرا» (*ik leer, ik studeer*).
داكشي علاش | dākši ʿlāš | daarom | uitdrukking
""")
gr = [
    gram("Beroepen hebben een vorm",
        tabel(["Waar het om draait", "Beroep", "Nederlands"], [
            ["خبز|xubz", "خباز|xəbbāz", "brood – bakker"], ["كانطيب|kanṭəyyəb", "طباخ|ṭəbbāx", "koken – kok"], ["كانخدم|kanxdəm", "خدام|xəddām", "werken – werkend"], ["كانبيع|kanbīʿ", "بياع|bəyyāʿ", "verkopen – verkoper"]], [0, 1]),
        tekst("Het patroon: de **middelste letter dubbel** en dan een lange **ā**. Voor een vrouw komt er *-a* bij: *ṭəbbāxa*."),
        waarom("De dubbele letter klinkt als iets wat je steeds herhaalt. Een *xəbbāz* bakt niet één keer brood, maar elke dag. Het Nederlands doet iets vergelijkbaars met *-er*: *bakker, verkoper*."),
        letop("Je beroep noem je zonder *een* en zonder *is*: «أنا طباخ». Of zeg waar je werkt: «خدام ف شركة» (man), «خدامة ف شركة» (vrouw).")),
    gram("Zinnen verbinden: omdat, om te, daarom, maar",
        vb("""كانقرا الدارجة باش نخدم ف المغرب. | kanqra d-dārija bāš nəxdəm f l-məġrib. | Ik leer Darija om in Marokko te werken.
بدلت الخدمة حيت الصالير قليل. | bəddəlt l-xədma ḥīt ṣ-ṣalīr qlīl. | Ik ben van baan veranderd omdat het salaris laag is.
الصالير قليل، داكشي علاش بدلت الخدمة. | ṣ-ṣalīr qlīl, dākši ʿlāš bəddəlt l-xədma. | Het salaris is laag, daarom ben ik van baan veranderd."""),
        tabel(["Woord", "Betekenis", "Wat volgt"], [
            ["باش|bāš", "om te, zodat", "kaal werkwoord"], ["حيت|ḥīt", "omdat, want", "gewone zin"], ["داكشي علاش|dākši ʿlāš", "daarom", "gewone zin"], ["ولكن|walākin", "maar", "gewone zin"]], [0]),
        waarom("«حيت» kijkt **terug** naar de reden: die is echt, dus alle tijden kunnen. «باش» kijkt **vooruit** naar het doel: dat moet nog gebeuren, dus het kale werkwoord. *Waarom?* (*ʿlāš*) kan allebei bedoelen, en het antwoord verraadt welke van de twee."),
        letop("De woordvolgorde verandert nooit. In het Nederlands schuift het werkwoord naar achteren (*omdat het laag is*), in het Darija blijft alles staan.")),
    gram("Leren en lesgeven: kanqra, kanqərri",
        vb("""كنت كانقرا ف الجامعة. | kunt kanqra f j-jāmiʿa. | Ik studeerde aan de universiteit.
دابا كانقري الولاد. | dāba kanqərri l-wlād. | Nu geef ik les aan kinderen."""),
        tekst("Eén dubbele letter maakt van *leren* **laten leren**, dus *lesgeven*. Zo gaat het vaker: *kanxrəj* (ik ga naar buiten) – *kanxərrəj* (ik breng naar buiten)."),
        waarom("De verdubbeling maakt het werkwoord sterker: jij doet het niet zelf, je zorgt dat een ander het doet. Let dus goed op die ene letter.")),
    gram("Gesprek: wat doe je voor werk?",
        vb("""شنو كاتدير ف حياتك؟ | šnu katdīr f ḥyātək? | Wat doe je in het dagelijks leven?
أنا مهندسة، خدامة ف شركة هولندية. ونتا؟ | āna muhəndisa, xəddāma f šarika hulandiyya. u nta? | Ik ben ingenieur en werk bij een Nederlands bedrijf. En jij?
كنت خدام ف معمل، ولكن سد. دابا كانقلب على خدمة. | kunt xəddām f məʿməl, walākin sədd. dāba kanqəlləb ʿla xədma. | Ik werkte in een fabriek, maar die is gesloten. Nu zoek ik werk.
شنو قريتي؟ | šnu qrīti? | Wat heb je gestudeerd?
عندي ديپلوم د النجارة. بغيت ندير سطاج باش نتعلم كتر. | ʿəndi diplum d n-njāra. bġīt ndīr sṭāj bāš nətʿəlləm ktər. | Ik heb een diploma timmeren. Ik wil stage lopen om meer te leren.
خويا نجار! نعطيك النمرة ديالو. | xūya nəjjār! nəʿṭīk n-nəmra dyālu. | Mijn broer is timmerman! Ik geef je zijn nummer.
الله يعطيك الصحة! | ḷḷāh yəʿṭīk ṣ-ṣəḥḥa! | Heel erg bedankt!"""),
        letop("«كتر» (*ktər*) is *meer*: de vergelijkende vorm van *veel*. «كتر من» is *meer dan*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(WK, "خباز | bakker\nنجار | timmerman\nحلاق | kapper\nفلاح | boer\nمحامي | advocaat"),
        ko(WK, "شركة | bedrijf\nمعمل | fabriek\nزميل | collega\nسطاج | stage\nصالير | salaris"),
        lu(WK, "أنا ف الشوماج", "Wat hoor je?", ["Ik ben werkloos.", "Ik loop stage.", "Ik zit op kantoor."], "*f š-šumāj*: werkloos."),
        mk(WK, "Wie knipt je haar?", ["حلاق", "طباخ", "بناي"], "Een kapper.", x="حلاق"),
    ]),
    ("Omdat, om te, daarom", [
        iv(VB, "كانفيق بكري ___ نوصل نيشان.", "Ik word vroeg wakker om op tijd te komen.", ["باش", "حيت", "ولكن"], "Een doel, met kale vorm.", x="باش"),
        iv(VB, "ما مشيتش للخدمة ___ كنت مريض.", "Ik ging niet naar mijn werk omdat ik ziek was.", ["حيت", "باش", "داكشي علاش"], "Een reden.", x="حيت"),
        iv(VB, "كنت مريض، ___ ما مشيتش للخدمة.", "Ik was ziek, daarom ging ik niet naar mijn werk.", ["داكشي علاش", "حيت", "باش"], "Eerst de reden, dan het gevolg.", x="داكشي علاش"),
        iv(VB, "كانقلب على خدمة باش ___ دار.", "Ik zoek werk om een huis te kopen.", ["نشري", "كانشري", "شريت"], "Na «باش» het kale werkwoord.", x="كانقلب على خدمة"),
        mk(VB, "Welk woord kijkt vooruit naar een doel?", ["باش", "حيت", "داكشي علاش"], "*Om te*.", x="باش"),
        lu(VB, "الخدمة صعيبة ولكن الزملاء ظراف", "Wat hoor je?", ["Het werk is zwaar, maar de collega's zijn aardig.", "Het werk is zwaar en de collega's ook.", "Het werk is leuk, maar de collega's niet."], "*walākin*: maar."),
    ]),
    ("Werk en studie", [
        mk(WK, "Hij is leraar. Wat zegt hij?", ["كانقري", "كانقرا", "قريت"], "Lesgeven: dubbele *r*.", x="كانقري"),
        vv(WK, "Maak het beroep:", [("خبز", "خباز", "xəbbāz"), ("كانبيع", "بياع", "bəyyāʿ"), ("كانطيب", "طباخ", "ṭəbbāx")], "Middelste letter dubbel, dan *ā*."),
        od(WK, "Mijn collega werkt op kantoor van negen tot vijf.", "الزميلة ديالي خدامة ف البيرو من التسعود حتى للخمسة.", "Hier is de collega een vrouw."),
        od(VB, "Ik studeer aan de universiteit omdat ik advocaat wil worden.", "كانقرا ف الجامعة حيت بغيت نكون محامي.", "Na «بغيت» de kale vorm."),
    ]),
    ("Vertalen", [
        an(WK, "المدير عطاني كونطرا ديال عام.", "l-mudīr ʿṭāni kunṭra dyāl ʿām.", ["de {directeur/baas} {gaf mij/gaf me/heeft mij/heeft me} een {contract van een jaar/contract voor een jaar/jaarcontract}{/ gegeven}"], "*-ni*: mij.", x="كونطرا"),
        an(VB, "تعطلت حيت كان الزحام.", "tʿəṭṭəlt ḥīt kān z-zḥām.", ["ik {was te laat/kwam te laat/ben te laat gekomen/had vertraging} {omdat er file was/omdat er drukte was/omdat het druk was/want er was file/want het was druk}"], "«حيت»: de reden.", x="حيت"),
        na(WK, "Ik zoek werk.", "{/أنا }كانقلب على {خدمة/الخدمة/شي خدمة}", "*kanqəlləb ʿla xədma*.", x="كانقلب على خدمة"),
        na(WK, "Mijn vader is bakker.", "{با/بابا/الواليد} خباز", "*ba xəbbāz*.", x="خباز"),
        na(VB, "Ik ben moe, daarom slaap ik vroeg.", "{/أنا }{عيان/عيانة}{،/} داكشي علاش كاننعس بكري", "*ʿəyyān, dākši ʿlāš kannʿəs bəkri*.", x="داكشي علاش"),
    ]),
    ("Zelf spreken", [spreek(WK, "Vertel hardop wat je doet voor werk of studie: waar, sinds wanneer, met wie, wat je leuk vindt en wat niet, en wat je later wilt doen. Gebruik alle vier de verbindingswoorden.",
        """أنا خدامة ف مدرسة هادي خمس سنين. كايعجبني حيت الولاد ظراف. | āna xəddāma f mədrāsa hādi xəms snīn. kayʿjəbni ḥīt l-wlād ḍrāf. | Ik werk al vijf jaar op een school. Ik vind het leuk omdat de kinderen lief zijn.
الصالير ماشي مزيان، داكشي علاش كانقرا العشية باش نبدل الخدمة. | ṣ-ṣalīr māši məzyān, dākši ʿlāš kanqra l-ʿšiyya bāš nbəddəl l-xədma. | Het salaris is niet goed, daarom studeer ik 's avonds om van baan te veranderen.""",
        ["Ik gebruikte *ḥīt, bāš, dākši ʿlāš* en *walākin*.", "Na *bāš* stond geen *ka-*.", "Ik vertelde waar en sinds wanneer.", "Ik zei wat ik later wil doen."],
        "Dit is na *waar kom je vandaan?* de vraag die je het vaakst krijgt. Zorg dat je er een minuut over kunt praten.")]),
]
toets = [
    ko(WK, "مدير | directeur\nبيرو | kantoor\nدرس | les\nمهندس | ingenieur\nبناي | bouwvakker"),
    mk(WK, "Wat is «شوماج»?", ["werkloosheid", "stage", "salaris"], "Geen werk hebben.", x="شوماج"),
    mk(WK, "Wat is het verschil tussen «كانقرا» en «كانقري»?", ["*ik leer* en *ik geef les*", "*ik geef les* en *ik leer*", "Er is geen verschil."], "De dubbele *r*: laten leren.", x="كانقري"),
    mk(VB, "Wat volgt er na «باش»?", ["een werkwoord zonder *ka-*", "een werkwoord met *ka-*", "altijd de verleden tijd"], "Een doel is nog niet echt.", x="باش"),
    mk(VB, "Welke zin betekent \"Daarom ben ik gekomen\"?", ["داكشي علاش جيت", "حيت جيت", "علاش جيت؟"], "«داكشي علاش»: daarom.", x="داكشي علاش"),
    lu(WK, "ختي محامية وراجلها طباخ", "Wat doet de man van de zus?", ["Hij is kok.", "Hij is advocaat.", "Hij is bakker."], "*rājəlha ṭəbbāx*."),
    lu(VB, "كانخدم ف الليل باش نقرا ف النهار", "Waarom werkt deze persoon 's nachts?", ["om overdag te studeren", "omdat het meer betaalt", "om overdag te slapen"], "*bāš nəqra f n-nhār*."),
    iv(VB, "بغيت ندير سطاج ___ ما عنديش التجربة.", "Ik wil stage lopen omdat ik geen ervaring heb.", ["حيت", "باش", "داكشي علاش"], "Een reden.", x="سطاج"),
    vh(WK, "Geef het kale werkwoord van «تعلم» (leren):", "teellem", "ana huwa hna", "*nətʿəlləm, yətʿəlləm, nətʿəllmu*.", tijd="kaal"),
    od(VB, "Hij werkt veel, maar het salaris is laag.", "كايخدم بزاف، ولكن الصالير قليل.", "«ولكن»: maar."),
    an(WK, "كان كايقري ف الجامعة هادي عشر سنين.", "kān kayqərri f j-jāmiʿa hādi ʿšər snīn.", ["hij gaf {tien/10} jaar geleden les {aan/op} de universiteit", "{tien/10} jaar geleden gaf hij les {aan/op} de universiteit"], "*kān kay-*: gewoonte van vroeger.", x="جامعة"),
    na(WK, "Ik werk bij een bedrijf. (een man)", "{/أنا }{خدام/كانخدم} ف {شركة/واحد الشركة/شي شركة}", "*xəddām f šarika*.", x="شركة"),
    na(VB, "Ik leer Darija om met mijn oma te praten.", "{/أنا }{كانتعلم/كانقرا} {الدارجة/دارجة} باش نهضر مع {جداتي/جدة}", "*bāš nəhḍər mʿa jəddāti*.", x="باش"),
]
les(1, 4, "L46", "Werk en studie", "Vertellen wat ik doe", ["vertellen wat ik doe voor werk of studie.", "zinnen verbinden met *omdat, om te, daarom* en *maar*.", "beroepen herkennen aan hun vorm."], wd, gr, oef, toets)

# ───────────────────────────── L47 ─────────────────────────────
wd = woorden(1, 4, "L47", """
تفضل | tfəḍḍəl | kom binnen, ga je gang | uitdrukking | Tegen een vrouw: «تفضلي» (*tfəḍḍli*), tegen een groep: «تفضلو».
زيد | zīd | neem nog wat, ga door | werkwoord
دير بحال دارك | dīr b-ḥāl dārək | doe alsof je thuis bent | uitdrukking
ضيف | ḍīf | gast | zelfstandig naamwoord | Meervoud: «ضياف».
مول الدار | mūl d-dār | gastheer, heer des huizes | zelfstandig naamwoord
مولات الدار | mūlāt d-dār | gastvrouw, vrouw des huizes | zelfstandig naamwoord
صينية | ṣīniyya | dienblad (voor thee) | zelfstandig naamwoord
براد | bərrād | theepot | zelfstandig naamwoord
كعب الغزال | kʿəb l-ġzāl | gazellehoorntjes | zelfstandig naamwoord | Halvemaantjes gevuld met amandelspijs.
بسم الله | bismi-llāh | in Gods naam (voor je begint te eten) | uitdrukking
بالصحة | b ṣ-ṣəḥḥa | veel plezier ermee, op je gezondheid | uitdrukking | Na het eten, het douchen, de kapper en bij nieuwe kleren.
تبارك الله | tbārk ḷḷāh | wat mooi!, wat knap! | uitdrukking | Zeg dit bij elk compliment, zeker over een kind.
الله يبارك فيك | ḷḷāh ybārək fīk | dank je (antwoord op een wens) | uitdrukking
كتر خيرك | kəttər xīrək | heel erg bedankt | uitdrukking | | كثر خيرك;الله يكتر خيرك
الله يخلف | ḷḷāh yəxləf | dank voor het eten (tegen de gastheer) | uitdrukking
شبعت | šbəʿt | ik zit vol | werkwoord | Familie van «شبعان».
على سلامتك | ʿla slāmtək | welkom terug, fijn dat je er heelhuids bent | uitdrukking | Na een reis, ziekte of bevalling.
الله يسلمك | ḷḷāh ysəlləmk | dank je (antwoord op een groet of welkom) | uitdrukking
مبروك | məbrūk | gefeliciteerd | uitdrukking | | مبروك عليك
عيد مبارك سعيد | ʿīd mubārək sʿīd | een gezegend feest | uitdrukking | | عيد مبروك;عواشر مبروكة
حشومة | ḥšūma | schande, dat hoort niet | uitdrukking
نخليكم | nxəllīkum | ik ga maar eens | werkwoord | Letterlijk: *ik laat jullie*.
""")
gr = [
    gram("Wens en antwoord horen bij elkaar",
        tekst("Bij veel momenten hoort een vaste wens, en op bijna elke wens hoort een vast antwoord. Leer ze als paar:"),
        tabel(["Moment", "Wens", "Antwoord"], [
            ["na eten, kapper, nieuwe kleren", "بالصحة|b ṣ-ṣəḥḥa", "الله يعطيك الصحة|ḷḷāh yəʿṭīk ṣ-ṣəḥḥa"], ["na een reis of ziekte", "على سلامتك|ʿla slāmtək", "الله يسلمك|ḷḷāh ysəlləmk"], ["bruiloft, diploma, baby", "مبروك|məbrūk", "الله يبارك فيك|ḷḷāh ybārək fīk"], ["feestdag", "عيد مبارك سعيد|ʿīd mubārək sʿīd", "علينا وعليك|ʿlīna u ʿlīk"], ["iemand is ziek", "الله يشافيك|ḷḷāh yšāfīk", "آمين|ʾāmīn"]], [1, 2]),
        waarom("Kijk naar de klanken: *ṣəḥḥa* krijgt *ṣəḥḥa* terug, *slāma* krijgt *ysəlləmk*, *məbrūk* krijgt *ybārək*. Het antwoord pakt dezelfde medeklinkers en geeft de wens terug. Hoor je de wens goed, dan weet je het antwoord al."),
        letop("Vergeet je het antwoord? «الله يبارك فيك» past bijna altijd.")),
    gram("Ḷḷāh y-…: een wens is ook een kaal werkwoord",
        vb("""الله يحفظك. | ḷḷāh yəḥfəḍk. | Moge God je beschermen.
الله يرحمو. | ḷḷāh yrəḥmu. | Moge God hem genadig zijn. (over iemand die is overleden)
الله يسهل. | ḷḷāh ysəhhəl. | Moge het lukken."""),
        tekst("De bouw is steeds gelijk: **«الله» + kaal werkwoord (hij) + wie**: *yḥfəḍ-k* (jou), *yrəḥm-u* (hem), *yrəḥm-ha* (haar)."),
        waarom("Een wens is nog niet echt, dus geen *ka-*. En *wie* zit aan het werkwoord vast, zoals in les 37. Twee dingen die je al kunt, en je begrijpt ineens tientallen uitdrukkingen."),
        letop("Iedereen gebruikt deze wensen, gelovig of niet. Het is de gewone manier om aardig te zijn.")),
    gram("Te gast: drie keer nee, dan ja",
        vb("""تفضلو، ديرو بحال داركم! | tfəḍḍlu, dīru b-ḥāl dārkum! | Kom binnen, doe alsof je thuis bent!
زيد كول، ما كليتي والو! | zīd kūl, ma klīti wālu! | Neem nog wat, je hebt niks gegeten!
لا، شبعت، الحمد لله. كتر خيرك. | la, šbəʿt, l-ḥəmdu li-llāh. kəttər xīrək. | Nee, ik zit vol, dank God. Heel erg bedankt."""),
        tekst("De gastheer blijft aandringen, de gast slaat eerst beleefd af. «زيد» + opdracht is *ga door met*: «زيد كول», «زيد گلس»."),
        waarom("Aandringen laat zien dat er genoeg is en dat je welkom bent. Afslaan laat zien dat je niet voor het eten komt. Wil je echt niet meer, zeg dan «شبعت، الحمد لله» met je hand op je borst."),
        letop("Eet met je rechterhand, begin met «بسم الله», en blijf in de gezamenlijke schaal aan je eigen kant. Neem iets mee: suiker, gebak of fruit is altijd goed.")),
    gram("Gesprek: op de thee",
        vb("""السلام عليكم! — وعليكم السلام، تفضلي! على سلامتك! | s-salāmu ʿlīkum! — u ʿlīkum s-salām, tfəḍḍli! ʿla slāmtək! | Goedendag! — Goedendag, kom binnen! Welkom terug!
الله يسلمك أ خالتي. هادي حاجة صغيرة ليكم. | ḷḷāh ysəlləmk a xālti. hādi ḥāja ṣġīra līkum. | Dank u, tante. Dit is een kleinigheid voor jullie.
علاش عذبتي راسك؟ گلسي، شربي أتاي. | ʿlāš ʿəddəbti rāsək? gəlsi, šərbi atāy. | Dat had je niet hoeven doen! Ga zitten, drink thee.
بسم الله. تبارك الله، أتاي بنين! | bismi-llāh. tbārk ḷḷāh, atāy bnīn! | Bismillah. Wat een heerlijke thee!
بالصحة. زيدي كعب الغزال! | b ṣ-ṣəḥḥa. zīdi kʿəb l-ġzāl! | Laat het je smaken. Neem nog een gazellehoorntje!
الله يعطيك الصحة، شبعت. يالاه، نخليكم. | ḷḷāh yəʿṭīk ṣ-ṣəḥḥa, šbəʿt. yāḷḷāh, nxəllīkum. | Dank u wel, ik zit vol. Nou, ik ga maar eens.
مازال الحال! بقاي تعشاي معانا! | māzāl l-ḥāl! bqāy tʿəššāy mʿāna! | Het is nog vroeg! Blijf eten!"""),
        letop("«علاش عذبتي راسك؟» is letterlijk *waarom heb je jezelf gekweld?* Je zegt het als iemand iets meebrengt. Bij het weggaan duurt het afscheid nog minstens tien minuten.")),
]
oef = [
    ("Woorden herkennen", [
        ko(BK, "ضيف | gast\nصينية | dienblad\nبراد | theepot\nمول الدار | gastheer\nمبروك | gefeliciteerd"),
        ko(BK, "شبعت | ik zit vol\nزيد | neem nog wat\nتفضل | kom binnen\nحشومة | dat hoort niet\nنخليكم | ik ga maar eens"),
        lu(BK, "على سلامتك", "Wanneer hoor je dit?", ["na een reis", "voor het eten", "bij een sollicitatie"], "*ʿla slāmtək*: welkom terug."),
        mk(BK, "Wat zeg je voor je begint te eten?", ["بسم الله", "تبارك الله", "الله يخلف"], "*bismi-llāh*.", x="بسم الله"),
    ]),
    ("Wens en antwoord", [
        mk(BK, "Iemand zegt «بالصحة». Wat antwoord je?", ["الله يعطيك الصحة", "الله يسلمك", "بسلامة"], "*ṣəḥḥa* krijgt *ṣəḥḥa*.", x="بالصحة"),
        mk(BK, "Iemand zegt «على سلامتك». Wat antwoord je?", ["الله يسلمك", "الله يخلف", "مبروك"], "*slāma* krijgt *ysəlləmk*.", x="الله يسلمك"),
        mk(BK, "Iemand zegt «مبروك». Wat antwoord je?", ["الله يبارك فيك", "شبعت", "حشومة"], "*məbrūk* krijgt *ybārək*.", x="الله يبارك فيك"),
        mk(BK, "Je vriend laat zijn pasgeboren dochter zien. Wat zeg je?", ["تبارك الله", "الله يخلف", "حشومة"], "Bij elk compliment over een kind.", x="تبارك الله"),
        mk(BK, "Je vriendin komt terug van de kapper. Wat zeg je?", ["بالصحة", "بسم الله", "على سلامتك"], "Ook na kapper, douche en nieuwe kleren.", x="بالصحة"),
        lu(BK, "عيد مبارك سعيد", "Wat vieren deze mensen?", ["een religieus feest", "een verjaardag", "een diploma"], "Bij het Suiker- en Offerfeest."),
    ]),
    ("Op bezoek", [
        iv(BK, "أجيو، ___! الدار داركم.", "Kom, kom binnen! Ons huis is jullie huis.", ["تفضلو", "تفضلي", "نخليكم"], "Tegen een groep: *-u*.", x="تفضل"),
        iv(BK, "___ كول شوية د الكسكسو!", "Neem nog wat couscous!", ["زيد", "سير", "طفي"], "*Ga door met eten.*", x="زيد"),
        od(BK, "Nee, dank je, ik zit vol.", "لا شكرا، شبعت الحمد لله.", "Met de hand op je borst.", ["شبعت الحمد لله. لا شكرا،"]),
        od(BK, "De gastvrouw schonk ons thee uit een mooie theepot.", "مولات الدار عطاتنا أتاي ف واحد البراد زوين.", "*ʿṭātna*: zij gaf ons."),
        mk(BK, "Je wilt weggaan. Hoe begin je?", ["يالاه، نخليكم", "تفضلو", "دير بحال دارك"], "*Ik laat jullie.*", x="نخليكم"),
    ]),
    ("Vertalen", [
        an(BK, "دير بحال دارك وكول مزيان.", "dīr b-ḥāl dārək u kūl məzyān.", ["doe alsof je thuis bent en eet {goed/lekker}"], "«بحال»: zoals.", x="دير بحال دارك"),
        an(BK, "الضيف جاب معاه الحلوة.", "ḍ-ḍīf jāb mʿāh l-ḥəlwa.", ["de gast {bracht/heeft} {koekjes/gebak/koek/zoetigheid/snoep} {mee/meegebracht/meegenomen}"], "*jāb mʿāh*: hij bracht mee.", x="ضيف"),
        na(BK, "Ik zit vol.", "{/أنا }{شبعت/شبعان/شبعانة}", "*šbəʿt*.", x="شبعت"),
        na(BK, "Gefeliciteerd!", "{مبروك/مبروك عليك/ألف مبروك}", "*məbrūk*.", x="مبروك"),
        na(BK, "Kom binnen! (tegen een vrouw)", "{تفضلي/دخلي}", "*tfəḍḍli*.", x="تفضل"),
    ]),
    ("Zelf spreken", [spreek(BK, "Speel hardop een bezoek van begin tot eind, met beide rollen: binnenkomen, cadeautje, thee, aandringen, afslaan, een compliment en het afscheid.",
        """تفضلي، مرحبا بيك! — الله يبارك فيك. تبارك الله، الدار زوينة! | tfəḍḍli, mərḥba bīk! — ḷḷāh ybārək fīk. tbārk ḷḷāh, d-dār zwīna! | Kom binnen, welkom! — Dank je. Wat een mooi huis!
زيدي أتاي! — لا، شبعت. كتر خيرك. نخليكم، بسلامة! | zīdi atāy! — la, šbəʿt. kəttər xīrək. nxəllīkum, b-slāma! | Neem nog thee! — Nee, ik zit vol. Heel erg bedankt. Ik ga maar eens, dag!""",
        ["Ik gebruikte drie wensen met hun antwoord.", "Ik drong aan met *zīd*.", "Ik sloeg beleefd af met *šbəʿt*.", "Ik zei *tbārk ḷḷāh* bij een compliment."],
        "Kies elke week één wens en gebruik hem echt. Eén goed gekozen wens doet meer dan tien perfecte zinnen.")]),
]
toets = [
    ko(BK, "كعب الغزال | gazellehoorntjes\nمولات الدار | gastvrouw\nكتر خيرك | heel erg bedankt\nصينية | dienblad\nزيد | ga door"),
    mk(BK, "Wat antwoord je op «بالصحة»?", ["الله يعطيك الصحة", "الله يشافيك", "على سلامتك"], "*ṣəḥḥa* krijgt *ṣəḥḥa*.", x="بالصحة"),
    mk(BK, "Je tante komt terug uit Marokko. Wat zeg je?", ["على سلامتك", "بالصحة", "بسم الله"], "Na een reis.", x="على سلامتك"),
    mk(BK, "Je vriend heeft zijn diploma gehaald. Wat zeg je?", ["مبروك", "الله يخلف", "نخليكم"], "*Gefeliciteerd.*", x="مبروك"),
    mk(BK, "Waarom staat er geen *ka-* in «الله يشافيك»?", ["omdat het een wens is", "omdat het verleden tijd is", "omdat het een vraag is"], "Nog niet echt: het kale werkwoord."),
    lu(BK, "تفضلو، گلسو، ديرو بحال داركم", "Tegen wie praat deze persoon?", ["een groep gasten", "een vrouw", "een man"], "Overal *-u*."),
    lu(BK, "لا، صافي، شبعت الحمد لله", "Wat zegt deze persoon?", ["dat hij genoeg heeft gegeten", "dat hij honger heeft", "dat hij weggaat"], "*šbəʿt*: ik zit vol."),
    iv(BK, "تبارك ___، ولدك كبر!", "Wat is je zoon groot geworden!", ["الله", "الصحة", "السلامة"], "*tbārk ḷḷāh*.", x="تبارك الله"),
    vv(BK, "Geef de vorm van «تفضل»:", [("tegen een vrouw", "تفضلي", "tfəḍḍli"), ("tegen een groep", "تفضلو", "tfəḍḍlu")], "*-i* en *-u*."),
    od(BK, "Moge God jullie een goede gezondheid geven.", "الله يعطيكم الصحة.", "*-kum*: jullie."),
    an(BK, "حشومة، الضياف مازال ما كلاو والو!", "ḥšūma, ḍ-ḍyāf māzāl ma klāw wālu!", ["{schande/dat hoort niet/wat een schande}{,/} de gasten hebben nog niets gegeten"], "«مازال ما»: nog niet.", x="حشومة"),
    na(BK, "Heel erg bedankt!", "{كتر خيرك/شكرا بزاف/الله يكتر خيرك}", "*kəttər xīrək*.", x="كتر خيرك"),
    na(BK, "Doe alsof je thuis bent.", "{دير/ديري} {بحال دارك/بحال ف دارك}", "*dīr b-ḥāl dārək*.", x="دير بحال دارك"),
]
les(1, 4, "L47", "Op bezoek", "Gast en gastheer zijn", ["de vaste wensen gebruiken en beantwoorden.", "als gast en als gastheer het goede zeggen.", "beleefd aandringen en afslaan."], wd, gr, oef, toets)

# ───────────────────────────── L48 ─────────────────────────────
wd = woorden(1, 4, "L48", """
أصلي | ʾəṣli | mijn afkomst;ik kom oorspronkelijk | zelfstandig naamwoord | «أصلي من الناظور» (*ʾəṣli mən n-Nāḍūr*): ik kom oorspronkelijk uit Nador.
كبرت | kbərt | ik groeide op | werkwoord
هاجرو | hājru | zij emigreerden | werkwoord
قررت | qərrərt | ik besloot | werkwoord
وليت | wəllīt | ik werd | werkwoord
تزوجت | tzəwwəjt | ik trouwde | werkwoord
ف اللول | f l-ləwwəl | in het begin | uitdrukking | | ف الأول;فاللول
من تما | mən təmma | vanaf toen, sindsdien | uitdrukking
الحاصول | l-ḥāṣūl | kortom | bijwoord
بالنسبة ليا | b n-nisba liya | wat mij betreft, voor mij | uitdrukking | | بالنسبة لي
ف نفس الوقت | f nəfs l-wəqt | tegelijkertijd | uitdrukking
لغة | luġa | taal | zelfstandig naamwoord
ذكريات | dikrayāt | herinneringen | zelfstandig naamwoord (meervoud)
تقاليد | taqālīd | tradities | zelfstandig naamwoord (meervoud)
جيل | jīl | generatie | zelfstandig naamwoord
غربة | ġurba | het leven in den vreemde | zelfstandig naamwoord | Ook het heimwee dat erbij hoort.
فخور | fxūr | trots | bijvoeglijk naamwoord | Vrouwelijk: «فخورة» (*fxūra*).
كانحلم | kanḥləm | ik droom | werkwoord
""")
gr = [
    gram("Een verhaal heeft een skelet",
        tekst("Een goed verhaal over jezelf heeft vier delen. Elk deel heeft zijn eigen tijd en zijn eigen startwoorden:"),
        tabel(["Deel", "Startwoord", "Tijd"], [
            ["1 afkomst", "أصلي من…|ʾəṣli mən…", "geen werkwoord"], ["2 vroeger", "ملي كنت صغير|məlli kunt ṣġīr", "kunt + ka-"], ["3 wat er gebeurde", "واحد النهار، ف اللخر|wāḥəd n-nhār, f l-ləxxər", "verleden tijd"], ["4 nu en straks", "دابا، العام الجاي|dāba, l-ʿām j-jāy", "ka-, ġādi"]], [1]),
        waarom("Een luisteraar wil steeds weten **waar** en **wanneer** hij is. De startwoorden zijn de wegwijzers. Met een duidelijke wegwijzer mag je daarna best een foutje maken: iedereen volgt je nog.")),
    gram("Achtergrond en gebeurtenis",
        vb("""كنت كانقرا ف الجامعة، وواحد النهار تلاقيت مع مراتي. | kunt kanqra f j-jāmiʿa, u wāḥəd n-nhār tlāqīt mʿa mrāti. | Ik studeerde aan de universiteit en op een dag ontmoette ik mijn vrouw.
كنا ساكنين ف القرية، ومن بعد هاجرو الواليدين لهولندا. | kunna sāknīn f l-qərya, u mən bəʿd hājru l-wālidīn l-hulanda. | We woonden in het dorp en daarna emigreerden mijn ouders naar Nederland."""),
        tabel(["Achtergrond (duurde)", "Gebeurtenis (één keer)"], [
            ["كنت كانقرا|kunt kanqra", "تلاقيت معاها|tlāqīt mʿāha"], ["كنا ساكنين|kunna sāknīn", "هاجرو|hājru"], ["كان كايخدم|kān kayxdəm", "ولى معلم|wəlla mʿəlləm"]], [0, 1]),
        waarom("Denk aan een film. De achtergrond is het decor dat blijft staan: *kunt* + *ka-* of een deelwoord. De gebeurtenissen zijn wat er beweegt: de gewone verleden tijd. Een verhaal met alleen gebeurtenissen klinkt als een lijstje."),
        letop("«وليت» (*ik werd*) is een handig scharnier tussen vroeger en nu: «وليت كانفهم كلشي» (*nu begrijp ik ineens alles*, letterlijk *ik werd ik begrijp alles*).")),
    gram("Je mening en je gevoel",
        vb("""بالنسبة ليا، اللغة مهمة بزاف. | b n-nisba liya, l-luġa muhimma bəzzāf. | Voor mij is de taal heel belangrijk.
أنا فخورة بالعائلة ديالي. | āna fxūra b l-ʿāʾila dyāli. | Ik ben trots op mijn familie.
الحاصول، الغربة صعيبة ولكن زوينة. | l-ḥāṣūl, l-ġurba ṣʿība walākin zwīna. | Kortom, leven in den vreemde is moeilijk maar mooi."""),
        tekst("Sluit je verhaal af met wat het **voor jou** betekent. «بالنسبة ليا» opent je mening, «الحاصول» rondt af."),
        waarom("Feiten vertellen kan iedereen. Juist die laatste zin blijft hangen, en geeft de ander iets om op te reageren. Zo wordt een verhaal een gesprek.")),
    gram("Een verhaal van twee minuten",
        vb("""سميتي ياسين. أصلي من الناظور، ولكن تزاديت ف روتردام. | smiyti Yāsīn. ʾəṣli mən n-Nāḍūr, walākin tzādīt f Rotərdam. | Ik heet Yassine. Mijn familie komt uit Nador, maar ik ben in Rotterdam geboren.
جدي هاجر لهولندا هادي خمسين عام. كان كايخدم ف معمل. | jəddi hājər l-hulanda hādi xəmsīn ʿām. kān kayxdəm f məʿməl. | Mijn opa emigreerde vijftig jaar geleden naar Nederland. Hij werkte in een fabriek.
ملي كنت صغير، كنا كانمشيو للمغرب كل صيف. عندي ذكريات زوينة. | məlli kunt ṣġīr, kunna kanmšiw l-l-məġrib kul ṣīf. ʿəndi dikrayāt zwīna. | Toen ik klein was, gingen we elke zomer naar Marokko. Ik heb mooie herinneringen.
ف اللول ما كنتش كانفهم جداتي، وكنت كانحشم. | f l-ləwwəl ma kuntš kanfhəm jəddāti, u kunt kanḥšəm. | In het begin begreep ik mijn oma niet, en ik schaamde me.
واحد النهار قررت نتعلم الدارجة. من تما كانقرا كل نهار. | wāḥəd n-nhār qərrərt nətʿəlləm d-dārija. mən təmma kanqra kul nhār. | Op een dag besloot ik Darija te leren. Sindsdien leer ik elke dag.
الصيف الجاي غادي نمشي عندها وغادي نهضرو بزاف. أنا فرحان! | ṣ-ṣīf j-jāy ġādi nəmši ʿəndha u ġādi nhəḍru bəzzāf. āna fərḥān! | Volgende zomer ga ik naar haar toe en gaan we veel praten. Ik ben blij!"""),
        letop("Zoek de vier delen op in dit verhaal: afkomst, vroeger, wat er gebeurde, nu en straks. Bouw daarna je eigen verhaal op dezelfde manier.")),
]
Y1 = "سميتي ليلى. أصلي من وجدة، ولكن كبرت ف بلجيكا. ملي كنت صغيرة، كنت كانهضر غير الفرنسية. هادي عامين تزوجت ووليت كانتعلم الدارجة باش نهضر مع عائلة راجلي."
oef = [
    ("Woorden herkennen", [
        ko(MVH, "لغة | taal\nذكريات | herinneringen\nتقاليد | tradities\nجيل | generatie\nفخور | trots"),
        ko(MVH, "كبرت | ik groeide op\nقررت | ik besloot\nوليت | ik werd\nتزوجت | ik trouwde\nهاجرو | zij emigreerden"),
        lu(MVH, "أصلي من الحسيمة", "Wat vertelt deze persoon?", ["waar hij oorspronkelijk vandaan komt", "waar hij nu woont", "waar hij werkt"], "*ʾəṣli mən*: mijn afkomst."),
        mk(MVH, "Welk woord gebruik je om af te ronden?", ["الحاصول", "ف اللول", "ملي"], "*Kortom*.", x="الحاصول"),
    ]),
    ("Een verhaal begrijpen", [
        mk(LE, "Waar groeide Layla op?", ["in België", "in Oujda", "in Frankrijk"], "*kbərt f bəljīka*; haar familie komt uit Oujda.", ar=Y1),
        mk(LE, "Welke taal sprak ze als kind?", ["alleen Frans", "alleen Darija", "Frans en Darija"], "*kunt kanhḍər ġīr l-faransiyya*.", ar=Y1),
        mk(LE, "Wanneer trouwde ze?", ["twee jaar geleden", "vorige zomer", "tien jaar geleden"], "*hādi ʿāmayn*.", ar=Y1),
        mk(LE, "Waarom leert ze Darija?", ["om met haar schoonfamilie te praten", "om in Marokko te werken", "omdat haar man geen Frans spreekt"], "*bāš nəhḍər mʿa ʿāʾilt rājli*.", ar=Y1),
    ]),
    ("Achtergrond of gebeurtenis?", [
        iv(MVH, "___ ساكنين ف القرية ملي تزاد خويا.", "We woonden in het dorp toen mijn broer werd geboren.", ["كنا", "كان", "غادي"], "Achtergrond: *kunna* + deelwoord.", x="كنا"),
        iv(MVH, "كنت كانخدم ف مطعم، وواحد النهار ___ نبدل حياتي.", "Ik werkte in een restaurant en op een dag besloot ik mijn leven te veranderen.", ["قررت", "كانقرر", "غادي نقرر"], "Eén gebeurtenis: verleden tijd.", x="قررت"),
        mk(MVH, "Welke zin is **achtergrond**?", ["كانت كاتخدم ف معمل", "خدات التران", "واحد النهار جات"], "*Kānət* + *kat-*: het duurde."),
        vt(MVH, "Zet «ولى» (worden) in de verleden tijd:", "wella", "ana huwa hiya", "*wəllīt, wəlla, wəllāt*."),
        od(MVH, "In het begin was het moeilijk, maar nu begrijp ik alles.", "ف اللول كان صعيب، ولكن دابا كانفهم كلشي.", "Twee wegwijzers: «ف اللول» en «دابا»."),
        od(MVH, "Mijn opa emigreerde vijftig jaar geleden naar België.", "جدي هاجر لبلجيكا هادي خمسين عام.", "Vanaf 11: «عام».", ["هادي خمسين عام. جدي هاجر لبلجيكا"]),
    ]),
    ("Vertalen", [
        an(MVH, "أنا فخور بجدي حيت خدم بزاف.", "āna fxūr b-jəddi ḥīt xdəm bəzzāf.", ["ik ben trots op mijn {opa/grootvader} {omdat hij veel heeft gewerkt/omdat hij hard heeft gewerkt/omdat hij veel gewerkt heeft/omdat hij hard gewerkt heeft/omdat hij veel werkte/omdat hij hard werkte/want hij heeft hard gewerkt/want hij heeft veel gewerkt}"], "Trots *op*: «فخور ب».", x="فخور"),
        an(MVH, "بالنسبة ليا، التقاليد مهمة.", "b n-nisba liya, t-taqālīd muhimma.", ["{voor mij/wat mij betreft}{,/} zijn {de /}tradities belangrijk", "wat mij betreft zijn {de /}tradities belangrijk", "ik vind {de /}tradities belangrijk"], "«بالنسبة ليا»: je mening.", x="بالنسبة ليا"),
        na(MVH, "Ik ben in Nederland geboren.", "{/أنا }تزاديت ف هولندا", "*tzādīt f hulanda*.", x="هولندا"),
        na(MVH, "Ik besloot Darija te leren.", "{/أنا }قررت {نتعلم/نقرا} {الدارجة/دارجة}", "*qərrərt nətʿəlləm d-dārija*.", x="قررت"),
        na(MVH, "Ik ben trots. (een vrouw)", "{/أنا }فخورة", "*āna fxūra*.", x="فخور"),
    ]),
    ("Zelf spreken", [spreek(MVH, "Vertel hardop twee minuten jouw verhaal, in vier delen: afkomst, vroeger, wat er gebeurde, nu en straks. Sluit af met wat het voor jou betekent. Neem het op.",
        """أصلي من هولندا. ملي كنت صغيرة، كان عندنا جيران مغاربة وكنت كاناكل عندهم. | ʾəṣli mən hulanda. məlli kunt ṣġīra, kān ʿəndna jīrān mġārba u kunt kanākul ʿəndhum. | Ik kom uit Nederland. Toen ik klein was, hadden we Marokkaanse buren en at ik vaak bij hen.
ف اللخر قررت نتعلم اللغة ديالهم. الحاصول، ولات عندي عائلة تانية! | f l-ləxxər qərrərt nətʿəlləm l-luġa dyālhum. l-ḥāṣūl, wəllāt ʿəndi ʿāʾila tānya! | Uiteindelijk besloot ik hun taal te leren. Kortom, ik heb er een tweede familie bij gekregen!""",
        ["Mijn verhaal had vier delen met een startwoord.", "Ik gebruikte *kunt* + *ka-* voor de achtergrond.", "Ik gebruikte de verleden tijd voor gebeurtenissen.", "Ik keek vooruit met *ġādi*.", "Ik praatte twee minuten zonder te stoppen."],
        "Bewaar deze opname. Aan het eind van jaar 2 vertel je hetzelfde verhaal opnieuw, en dan hoor je hoever je gekomen bent.")]),
]
toets = [
    ko(MVH, "أصلي | mijn afkomst\nغربة | leven in den vreemde\nمن تما | sindsdien\nكانحلم | ik droom\nف نفس الوقت | tegelijkertijd"),
    mk(MVH, "Welk startwoord hoort bij je jeugd?", ["ملي كنت صغير", "العام الجاي", "الحاصول"], "*Toen ik klein was.*", x="ملي"),
    mk(MVH, "Hoe zeg je \"Ik werkte (toen) in een winkel\" als achtergrond?", ["كنت كانخدم ف حانوت", "غادي نخدم ف حانوت", "كانخدم ف حانوت"], "*Kunt* + *kan-*.", x="كنت"),
    mk(MVH, "Wat betekent «وليت أستاذة»?", ["Ik werd lerares.", "Ik was lerares.", "Ik ken een lerares."], "«وليت»: ik werd.", x="وليت"),
    mk(LE, "Waar komt de familie van Layla vandaan?", ["Oujda", "België", "Rabat"], "*ʾəṣli mən Wəjda*.", ar=Y1),
    lu(MVH, "كبرت ف طنجة ولكن دابا ساكنة ف مدريد", "Waar woont deze vrouw nu?", ["in Madrid", "in Tanger", "in Rabat"], "*dāba sākna f Madrid*."),
    lu(MVH, "تزوجنا هادي عشرين عام", "Wat hoor je?", ["We zijn twintig jaar geleden getrouwd.", "Ze zijn twintig jaar geleden getrouwd.", "We trouwen over twintig jaar."], "*-na*: wij; «هادي»: geleden."),
    iv(MVH, "قررت ___ لبلجيكا.", "Ik besloot naar België te emigreren.", ["نهاجر", "كانهاجر", "هاجرت"], "Na *besluiten* de kale vorm.", x="قررت"),
    iv(MVH, "خرجت من المدرسة، و___ تما خدمت مع با.", "Ik ging van school en sindsdien werkte ik met mijn vader.", ["من", "ف", "على"], "«من تما»: vanaf toen.", x="من تما"),
    od(MVH, "Voor mij is familie het belangrijkste.", "بالنسبة ليا العائلة هي أهم حاجة.", "«أهم حاجة»: het belangrijkste ding.", ["العائلة هي أهم حاجة. بالنسبة ليا"]),
    an(MVH, "كانحلم نرجع نسكن ف المغرب.", "kanḥləm nərjəʿ nəskən f l-məġrib.", ["ik droom ervan {om /}{weer/opnieuw/terug} in Marokko te {gaan /}wonen", "ik droom ervan {om /}terug te gaan en in Marokko te wonen", "ik droom ervan {om /}terug te keren en in Marokko te wonen"], "«رجع» + werkwoord: weer gaan doen.", x="كانحلم"),
    na(MVH, "Ik groeide op in Rotterdam.", "{/أنا }{كبرت/تربيت} ف {روتردام/روطردام}", "*kbərt f Rotərdam*.", x="كبرت"),
    na(MVH, "In het begin was het moeilijk.", "{ف اللول/ف الأول} {كان/كانت} {صعيب/صعيبة}", "*f l-ləwwəl kān ṣʿīb*.", x="ف اللول"),
]
les(1, 4, "L48", "Mijn verhaal", "Twee minuten over mezelf vertellen", ["mijn verhaal vertellen in vier delen.", "achtergrond en gebeurtenissen uit elkaar houden.", "zeggen wat iets voor mij betekent."], wd, gr, oef, toets)

# ───────────────────────────── H12 ─────────────────────────────
gr = [
    gram("Het hele jaar: het werkwoord op één pagina",
        tabel(["Vorm", "Voorbeeld (schrijven)", "Wanneer"], [
            ["ka- + …", "|".join(vorm("kteb", "ana")), "nu, altijd"], ["uitgang", "|".join(vorm("kteb", "ana", "verleden")), "voorbij"], ["kunt + ka-", "كنت كانكتب|kunt " + vorm("kteb", "ana")[1], "vroeger altijd"], ["ġādi + kaal", "|".join(vorm("kteb", "ana", "toekomst")), "straks"], ["kaal", "بغيت نكتب|bġīt " + vorm("kteb", "ana", "kaal")[1], "na wens, plan, doel"], ["stam", "|".join(vorm("kteb", "nta", "gebiedend")), "opdracht"], ["deelwoord", "گالس|gāləs", "toestand nu"]], [1]),
        waarom("Drie vragen brengen je altijd bij de goede vorm. Is het **voorbij**? Dan een uitgang. Is het **echt** aan de gang of een gewoonte? Dan *ka-*. Moet het **nog gebeuren**? Dan het kale werkwoord.")),
    gram("Het hele jaar: niet",
        tabel(["Wat", "Voorbeeld", "Nederlands"], [
            ["is niet", "ماشي عيان|māši ʿəyyān", "niet moe"], ["heeft niet", "ما عندوش|ma ʿəndūš", "hij heeft niet"], ["er is niet", "ما كاينش|ma kāynš", "er is geen"], ["doet niet", "ما كايعرفش|ma kayʿrəfš", "hij weet niet"], ["deed niet", "ما عرفش|ma ʿrəfš", "hij wist niet"], ["gaat niet", "ما غاديش يعرف|ma ġādīš yəʿrəf", "hij zal niet weten"], ["niemand, niets", "ما شاف والو|ma šāf wālu", "hij zag niets"]], [1]),
        waarom("Eén keer *māši* voor wat iets **is**, en verder overal dezelfde sandwich om het eerste woord. Bij *wālu* en *ḥətta wāḥəd* valt de «ش» weg, want het *niets* is al gezegd.")),
    gram("Een volledig gesprek",
        vb("""السلام عليكم! شكون معايا؟ | s-salāmu ʿlīkum! škun mʿāya? | Goedendag! Met wie spreek ik?
أنا سارة، صاحبة نادية. تلاقينا ف العرس، عقلتي عليا؟ | āna Sāra, ṣāḥbət Nādya. tlāqīna f l-ʿərs, ʿqəlti ʿliya? | Ik ben Sara, een vriendin van Nadia. We ontmoetten elkaar op de bruiloft, weet je nog?
طبعا! تبارك الله، وليتي كاتهضري الدارجة مزيان! | ṭəbʿan! tbārk ḷḷāh, wəllīti kathəḍri d-dārija məzyān! | Natuurlijk! Knap hoor, je spreekt nu goed Darija!
الله يبارك فيك. كانقراها هادي عام. | ḷḷāh ybārək fīk. kanqrāha hādi ʿām. | Dank je. Ik leer het al een jaar.
خاصك تجي عندنا باش نهضرو! واش مسالية السبت؟ | xəṣṣək tji ʿəndna bāš nhəḍru! wāš msālya s-səbt? | Je moet bij ons komen om te praten! Ben je zaterdag vrij?
إييه، غادي نجي. شنو نجيب معايا؟ | iyyəh, ġādi nji. šnu njīb mʿāya? | Ja, ik kom. Wat zal ik meenemen?
والو! غير راسك. مرحبا بيك! | wālu! ġīr rāsək. mərḥba bīk! | Niets! Alleen jezelf. Welkom!"""),
        letop("Lees dit gesprek hardop en let op: verleden, heden, toekomst, moeten, om te en een aangehecht *-ha*. Alles van dit jaar zit erin.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "جيران | buren\nسبيطار | ziekenhuis\nقياس | maat\nميساج | bericht\nمعمل | fabriek"),
        ko(V, "ديما | altijd\nدغيا | snel\nباقي | nog\nضروري | noodzakelijk\nللأسف | helaas"),
        lu(V, "النمرة ديالي طافية، صيفطي ليا ميساج", "Wat vraagt deze persoon?", ["een bericht te sturen", "terug te bellen", "langs te komen"], "*ṣīfṭi liya misāj*."),
        mk(BK, "Iemand heeft een nieuwe jas. Wat zeg je?", ["بالصحة", "الله يشافيك", "على سلامتك"], "Bij nieuwe kleren.", x="بالصحة"),
    ]),
    ("Alle vormen door elkaar", [
        vh(HD, "Vervoeg in het heden: «شرب» (drinken)", "shreb", "ana nti huma", "*ka-* + persoonsletter."),
        vt(ZW, "Vervoeg in het verleden: «شرا» (kopen)", "shra", "ana huwa hna", "*šrīt, šra, šrīna*."),
        iv(KA, "واش تقدر ___ ليا الباب؟", "Kun je de deur voor me opendoen?", ["تحل", "كاتحل", "حليتي"], "Na *kunnen* de kale vorm.", x="تقدر"),
        iv(HH, "هاد التصويرة زوينة. فين ___؟", "Deze foto is mooi. Waar heb je hem gevonden?", ["لقيتيها", "لقيتيه", "لقيتي ليها"], "«تصويرة» is vrouwelijk: *-ha*.", x="لقيتو"),
        iv(NV, "أنا ___ الدرس، كان صعيب.", "Ik begreep de les niet, hij was moeilijk.", ["ما فهمتش", "ما كانفهمش", "ماشي فاهم"], "Voorbij: verleden tijd.", x="درس"),
        mk(VR, "Hoe zeg je \"Vroeger hadden we geen auto\"?", ["زمان ما كانتش عندنا طوموبيل", "زمان ما عندناش طوموبيل", "زمان ما غاديش عندنا طوموبيل"], "«كان / كانت» krijgt de sandwich.", x="زمان"),
    ]),
    ("Uit het leven", [
        lu("da-prijzen", "كيلو د اللحم بمية وعشرة", "Hoeveel kost een kilo vlees?", ["110 dirham", "120 dirham", "100 dirham"], "*myya u ʿəšra*."),
        mk(CH, "Wat staat hier? **Ana f lkar, nwsl m3a stta.**", ["Ik zit in de bus, ik kom om zes uur aan.", "Ik zit in de auto, ik kom om drie uur aan.", "Ik zit in de bus, ik kom over zes dagen."], "*āna f l-kār, nəwṣəl mʿa s-sətta*."),
        od("da-dokter", "Mijn buik doet pijn, ik moet naar de dokter.", "كاتضرني كرشي، خاصني نمشي عند الطبيب.", "«كرش» is vrouwelijk."),
        od("da-weg", "Ga rechtdoor, het station is naast de bank.", "سير نيشان، المحطة حدا البنكة.", "Opdracht en plaats."),
    ]),
    ("Vertalen", [
        an(VG, "الجو ف المغرب حسن من هولندا.", "j-jəww f l-məġrib ḥsən mən hulanda.", ["het weer in Marokko is beter dan {in /}Nederland"], "«حسن من»: beter dan.", x="الجو"),
        an(AW, "ما قلت ليها والو على الحفلة.", "ma qəlt līha wālu ʿla l-ḥəfla.", ["ik {heb haar niets over het feest verteld/heb haar niets verteld over het feest/heb haar niets over het feest gezegd/vertelde haar niets over het feest/zei haar niets over het feest/heb niets tegen haar gezegd over het feest/heb haar niets gezegd over het feest}"], "Bij «والو» geen «ش».", x="ليها"),
        na(AA, "Ik heb drie kinderen.", "عندي {تلاتة/تلت} {د/ديال} {الولاد/الدراري}", "*ʿəndi tlāta d l-wlād*.", x="ولاد"),
        na(TK, "Morgen ga ik werken.", ["غدا {/أنا }{غادي/غا} نخدم", "{/أنا }{غادي/غا} نخدم غدا"], "*ġədda ġādi nəxdəm*.", x="غدا"),
        na(HH, "Ik ken haar niet.", "{/أنا }{ما /ما}كانعرفهاش", "*ma kanʿrəfhāš*.", x="كانعرفها"),
    ]),
    ("Zelf spreken", [spreek(D, "Doe hardop een gesprek van vijf minuten met jezelf of een ander: begroeting, hoe het gaat, werk, familie, wat je dit weekend deed, plannen voor de zomer en het afscheid.",
        """لاباس؟ شنو درتي ف الويكاند؟ — مشيت للبحر مع الدراري. كان الجو زوين. | lābās? šnu dərti f l-wikānd? — mšīt l-l-bḥər mʿa d-drāri. kān j-jəww zwīn. | Alles goed? Wat heb je in het weekend gedaan? — Ik ging met de kinderen naar het strand. Het was mooi weer.
وف الصيف؟ — غادي نسافرو، إن شاء الله. — مزيان! يالاه، نخليك. بسلامة! | u f ṣ-ṣīf? — ġādi nsāfru, n šāʾ ḷḷāh. — məzyān! yāḷḷāh, nxəllīk. b-slāma! | En in de zomer? — We gaan op reis, hopelijk. — Mooi! Nou, ik ga maar eens. Dag!""",
        ["Ik gebruikte verleden, heden en toekomst.", "Ik stelde minstens zes vragen.", "Ik gebruikte drie vaste wensen.", "Ik ontkende op drie verschillende manieren.", "Ik hield het vijf minuten vol."],
        "Zoek voor de vakantie één vaste gesprekspartner en bel elke week tien minuten in het Darija. Daarmee verlies je niets van dit jaar.")]),
]
toets = [
    ko(V, "محلول | open\nمشغول | bezet\nمسالي | vrij\nخاسر | kapot\nطري | vers"),
    mk("da-klanken", "Welke zin gebruikt **geen** werkwoord?", ["أنا مغربية", "كنت مغربي", "وليت مغربي"], "*Ik ben Marokkaanse*: geen *zijn* in het heden.", x="مغربية"),
    mk(VT, "Welke vorm is \"wij werkten\"?", ["خدمنا", "كانخدمو", "خدمو"], "*-na*: wij, voorbij."),
    mk(KA, "Na welk woord staat **geen** kaal werkwoord?", ["حيت", "باش", "غادي"], "«حيت» krijgt een gewone zin.", x="حيت"),
    mk("da-ontkenning", "Welke zin is goed?", ["هي ماشي مريضة", "هي ما مريضة", "هي ما كاتمريضة"], "*Is niet*: «ماشي».", x="ماشي"),
    lu(DT, "العرس نهار السبت، عشرين يوليوز", "Wanneer is de bruiloft?", ["zaterdag 20 juli", "zaterdag 10 juli", "zondag 20 juli"], "*ʿəšrīn yulyūz*."),
    lu(BZ, "مي گالسة ف الصالون وبا ناعس", "Wat doet de vader?", ["Hij slaapt.", "Hij zit.", "Hij kookt."], "*ba nāʿəs*."),
    iv(VB, "جيت معطل ___ التران فيه روطار.", "Ik kwam te laat omdat de trein vertraging had.", ["حيت", "باش", "ولكن"], "Een reden.", x="روطار"),
    iv(AW, "عيط ___ جداتك، راها توحشاتك.", "Bel je oma, ze mist je.", ["ل", "على", "مع"], "Bellen *naar*: «ل».", x="عيط ليا"),
    vh(TK, "Zet «شاف» (zien) in de toekomst:", "shaf", "ana hiya hna", "*ġādi nšūf, tšūf, nšūfu*.", tijd="toekomst"),
    vt(ZW, "Zet «جا» (komen) in de verleden tijd:", "ja", "nta hiya huma", "*jīti, jāt, jāw*."),
    od(SK, "Dit overhemd is te duur, is er een goedkoper?", "هاد القميجة غالية، واش كاين رخص منها؟", "*Goedkoper dan deze*."),
    an(MVH, "ملي كنت صغير، كنا كانمشيو عند جدي كل جمعة.", "məlli kunt ṣġīr, kunna kanmšiw ʿənd jəddi kul jəmʿa.", ["toen ik klein was{,/} gingen {we/wij} elke vrijdag naar mijn {opa/grootvader}"], "Achtergrond: *kunna kan-*.", x="ملي"),
    na(D, "Ik begrijp Darija nu.", ["{/أنا }{كانفهم/وليت كانفهم} {الدارجة/دارجة} دابا", "دابا {/أنا }{كانفهم/وليت كانفهم} {الدارجة/دارجة}"], "*dāba kanfhəm d-dārija*.", x="كانفهم"),
]
les(1, 4, "H12", "Herhaling jaar 1", "Alles van jaar 1 in één les", ["alle werkwoordsvormen van dit jaar door elkaar gebruiken.", "in elke situatie *niet* zeggen.", "een gesprek van vijf minuten voeren."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Neem deze les ruim de tijd: ze bereidt je voor op periodetoets 4 en op de niveau-evaluatie. Oefen vooraf je zwakke plekken.")

# ───────────────────────────── PT4 ─────────────────────────────
toets = [
    ko(MV, "بيبان | deuren\nعيالات | vrouwen\nحوانت | winkels\nتصاور | foto's\nقطوط | katten"),
    ko(V, "عنوان | adres\nميزان | weegschaal\nجلد | leer\nحدود | grens\nتقاليد | tradities"),
    ko(WK, "نجار | timmerman\nطباخ | kok\nمدير | directeur\nمحامي | advocaat\nفلاح | boer"),
    ko(WE, "ريح | wind\nتلج | sneeuw\nرعد | donder\nالربيع | de lente\nالخريف | de herfst"),
    # Aangehechte voornaamwoorden
    vv(HH, "Zeg het met «شاف» (hij zag …):", [("hij zag mij", "شافني", "šāfni"), ("hij zag hem", "شافو", "šāfu"), ("hij zag hen", "شافهم", "šāfhum")], "*-ni, -u, -hum*."),
    iv(HH, "فين الباليزة؟ — ___ ف الطوموبيل.", "Waar is de koffer? — Ik heb hem in de auto gelaten.", ["خليتها", "خليتو", "خليتهم"], "«باليزة» is vrouwelijk.", x="خليت"),
    mk(HH, "Hoe zeg je \"Ik heb je niet gezien\"?", ["ما شفتكش", "ما شفتش ليك", "ما شافكش"], "*ma šəft-k-š*.", x="شفتك"),
    na(HH, "Ik heb hem gevonden.", "{/أنا }لقيتو", "*lqītu*.", x="لقيتو"),
    vv(AW, "Geef de vorm van \"aan\":", [("aan mij", "ليا", "liya"), ("aan haar", "ليها", "līha"), ("aan jullie", "ليكم", "līkum")], "*l-* + uitgang."),
    iv(AW, "با، شريت ___ كاسكيطة.", "Papa, ik heb een pet voor je gekocht.", ["ليك", "ليه", "معاك"], "*Voor jou*: «ليك».", x="كاسكيطة"),
    od(AW, "Mijn broer heeft me de foto's laten zien.", "خويا ورى ليا التصاور.", "Werkwoord, ontvanger, ding.", ["ورى ليا خويا التصاور."]),
    # Souk en vergelijken
    mk(SK, "Hoe zeg je \"dit overhemd\"?", ["هاد القميجة", "هادي قميجة", "هاد قميجة"], "«هاد» + lidwoord.", x="قميجة"),
    iv(SK, "عبر ليا كيلو ___ التمر.", "Weeg een kilo dadels voor me af.", ["د", "من", "ب"], "Hoeveelheid + «د».", x="تمر"),
    lu(SK, "آخر تمن تلاتمية درهم", "Wat is de laatste prijs?", ["300 dirham", "200 dirham", "130 dirham"], "*tlātmyya*."),
    na(SK, "Doe er iets af!", "{نقص/نقصي} {شوية/ليا شوية/ليا}", "*nqəṣ šwiyya*.", x="نقص شوية"),
    vv(VG, "Maak de vergelijkende vorm (met «من»):", [("كبير", "كبر من", "kbər mən"), ("رخيص", "رخص من", "rxəṣ mən"), ("مزيان", "حسن من", "ḥsən mən")], "Kort, en gelijk voor iedereen."),
    an(VG, "ختي صغر مني ولكن طول مني.", "xti ṣġər mənni walākin ṭwəl mənni.", ["mijn {zus/zusje} is {jonger/kleiner} dan {ik/mij}{,/} maar {/ze is /zij is }{langer/groter}{/ dan ik/ dan mij}"], "*mənni*: dan ik.", x="صغر من"),
    # Meervoud en aantallen
    vv(MV, "Geef het meervoud:", [("دار", "ديور", "dyūr"), ("راجل", "رجال", "rjāl"), ("باب", "بيبان", "bībān")], "Vanbinnen veranderen."),
    mk(AA, "Welke vorm is goed?", ["خمسة د الكيسان", "خمسة كاس", "خمسة د الكاس"], "3 tot en met 10: «د» + lidwoord + meervoud.", x="كيسان"),
    mk(AA, "Welke vorm is goed?", ["عشرين كاس", "عشرين كيسان", "عشرين د الكيسان"], "Vanaf 11: enkelvoud.", x="كاس"),
    iv(DT, "ولدي عندو ___ سنين.", "Mijn zoon is acht.", ["تمن", "تمنية", "تمانين"], "Kort getal voor «سنين».", x="سنين"),
    vv(DT, "Geef het tweetal:", [("عام", "عامين", "ʿāmayn"), ("يوم", "يومين", "yūmayn")], "*-ayn*."),
    lu(DT, "تزاديت ف تلاتين مارس", "Wanneer is deze persoon geboren?", ["30 maart", "3 maart", "30 mei"], "*tlātīn mārs*."),
    na(DT, "Hoe oud ben je?", "شحال {ف عمرك/فعمرك/عندك ف عمرك/عندك من عام}", "*šḥāl f ʿəmrək?*", x="شحال ف عمرك؟"),
    # Deelwoorden en weer
    vv(BZ, "Geef het deelwoord van \"zitten\":", [("man", "گالس", "gāləs"), ("vrouw", "گالسة", "gālsa"), ("groep", "گالسين", "gālsīn")], "Lange *ā*."),
    iv(BZ, "الدراري ___، ما ديرش الصوت!", "De kinderen slapen, maak geen lawaai!", ["ناعسين", "كاينعسو", "نعسو"], "Een toestand, nu: het deelwoord.", x="ناعس"),
    lu(BZ, "أنا راجع من الخدمة", "Wat hoor je?", ["Ik ben op de terugweg van mijn werk.", "Ik ga naar mijn werk.", "Ik ben op mijn werk."], "*rājəʿ mən*."),
    mk(WE, "Hoe zeg je \"Het waait\"?", ["كاين الريح", "كايريح", "هو الريح"], "*Er is wind.*", x="ريح"),
    na(WE, "Het regent.", "{كاتصب الشتا/الشتا كاتصب/كاطيح الشتا/كاتطيح الشتا}", "*katṣəbb š-šta*.", x="كاتصب الشتا"),
    # Bellen, werk, bezoek
    mk(CH, "Wat vraagt **fin nta daba?**", ["Waar ben je nu?", "Hoe gaat het nu?", "Wat doe je nu?"], "*fīn nta dāba?*"),
    mk(CH, "Wat betekent **3yit liya ghda**?", ["Bel me morgen.", "Ik ben morgen moe.", "Kom morgen naar me toe."], "*ʿəyyəṭ liya ġədda*: 3 is ع, gh is غ."),
    lu(BE, "ما كانسمعكش، الريزو خايب", "Wat is het probleem?", ["slecht bereik", "een lege batterij", "een verkeerd nummer"], "*r-rīzu xāyb*."),
    od(BE, "Stuur me een bericht als je er bent.", "صيفط ليا ميساج ملي توصل.", "Na «ملي» over straks: kale vorm.", ["ملي توصل. صيفط ليا ميساج"]),
    iv(VB, "كانقرا ___ نولي مهندس.", "Ik studeer om ingenieur te worden.", ["باش", "حيت", "ولكن"], "Een doel.", x="باش"),
    mk(VB, "Welk woord past: \"Ik ben ziek, … blijf ik thuis\"?", ["داكشي علاش", "حيت", "باش"], "*Daarom*.", x="داكشي علاش"),
    mk(BK, "Iemand zegt «على سلامتك». Wat antwoord je?", ["الله يسلمك", "بسم الله", "تفضل"], "*slāma* krijgt *ysəlləmk*.", x="الله يسلمك"),
    mk(BK, "Je hebt genoeg gegeten. Wat zeg je?", ["شبعت، الحمد لله", "زيد شوية", "مبروك"], "*Ik zit vol.*", x="شبعت"),
    # Verhaal
    iv(MVH, "كنت ___ ف مطعم ملي تلاقيت معاها.", "Ik werkte in een restaurant toen ik haar ontmoette.", ["كانخدم", "خدمت", "نخدم"], "Achtergrond: *kunt* + *kan-*.", x="كنت"),
    vt(MVH, "Zet «ولى» (worden) in de verleden tijd:", "wella", "ana hiya hna", "*wəllīt, wəllāt, wəllīna*."),
    an(MVH, "هاجرو الواليدين ديالي هادي ربعين عام.", "hājru l-wālidīn dyāli hādi rəbʿīn ʿām.", ["mijn ouders {emigreerden veertig jaar geleden/zijn veertig jaar geleden geëmigreerd/emigreerden 40 jaar geleden/zijn 40 jaar geleden geëmigreerd}"], "«هادي»: geleden.", x="هاجرو"),
]
assert len(toets) == 40, len(toets)
les(1, 4, "PT4", "Periodetoets 4", "Alle leerdoelen van periode 4 (les 37 tot en met 48)", ["**Getoetst:** *hem, haar* en *aan wie* (L37, L38).", "**Getoetst:** kopen en vergelijken (L39, L40).", "**Getoetst:** meervoud, aantallen, leeftijd en data (L41, L42).", "**Getoetst:** onderweg zijn en het weer (L43, L44).", "**Getoetst:** bellen, werk, bezoek en je eigen verhaal (L45–L48).", "Geslaagd vanaf 70%. Maak eerst H12 en herhaal je flashcards."], [], [], [], toets, typ="periodetoets")

# ───────────────────────────── NE2 ─────────────────────────────
T1 = "سميتي حسن وعندي خمسة وستين عام. تزاديت ف دوار صغير حدا أگادير. هاجرت لهولندا ملي كان عندي عشرين عام، وخدمت ف معمل د الفرماج. دابا ما بقيتش خدام. كل شتوة كانمشي للمغرب حيت ف هولندا كاين البرد."
T2 = "البارح مشيت مع ختي للسوق باش نشريو كسوة للعرس. جربات تلاتة د الكساوي. اللولة كانت غالية، التانية مزيرة، ولكن التالتة جات معاها. البياع بغا ربعمية درهم. قلت ليه ينقص شوية، وف اللخر خديناها بتلاتمية وعشرين."
T3 = "سلام نادية! سمحي ليا، ما نقدرش نجي غدا. ولدي مريض، فيه السخانة، وخاصني نبقى معاه ف الدار. واش نأجلوها للحد؟ عيطي ليا العشية من بعد التمنية، قبل ما غاديش نكون مسالية."
toets = [
    # Lezen
    mk(LE, "Hoe oud was Hassan toen hij naar Nederland ging?", ["20", "25", "65"], "*məlli kān ʿəndi ʿəšrīn ʿām*.", ar=T1),
    mk(LE, "Waar werkte Hassan?", ["in een kaasfabriek", "in een restaurant", "op een boerderij"], "*f məʿməl d l-fərmāj*.", ar=T1),
    mk(LE, "Waarom gaat hij elke winter naar Marokko?", ["omdat het in Nederland koud is", "omdat zijn kinderen daar wonen", "omdat hij daar werkt"], "*ḥīt f hulanda kāyn l-bərd*.", ar=T1),
    mk(LE, "Waarom gingen ze naar de markt?", ["om een jurk voor een bruiloft te kopen", "om een cadeau te kopen", "om schoenen te ruilen"], "*bāš nəšriw kəswa l-l-ʿərs*.", ar=T2),
    mk(LE, "Wat was er met de tweede jurk?", ["te strak", "te duur", "te wijd"], "*t-tānya mzəyyra*.", ar=T2),
    mk(LE, "Hoeveel betaalden ze?", ["320 dirham", "400 dirham", "300 dirham"], "*b-tlātmyya u ʿəšrīn*.", ar=T2),
    mk(LE, "Waarom kan deze vrouw morgen niet?", ["Haar zoon is ziek.", "Ze moet werken.", "Ze is zelf ziek."], "*wəldi mrīḍ, fih s-sxāna*.", ar=T3),
    mk(LE, "Wat stelt ze voor?", ["naar zondag verzetten", "naar zaterdag verzetten", "helemaal afzeggen"], "*nʾəjjlūha l-l-ḥədd*.", ar=T3),
    mk(LE, "Wanneer moet Nadia bellen?", ["na acht uur 's avonds", "voor acht uur 's avonds", "morgenochtend"], "*mən bəʿd t-tmənya*.", ar=T3),
    # Luisteren
    lu(LU, "سير نيشان، دوز القنطرة ودور على ليسر", "Wat doe je na de brug?", ["linksaf slaan", "rechtsaf slaan", "rechtdoor gaan"], "*dūr ʿla līsər*."),
    lu(LU, "التران د الخمسة فيه روطار د نص ساعة", "Hoe laat vertrekt de trein nu?", ["half zes", "vijf uur", "half vijf"], "Vijf uur plus een half uur."),
    lu(LU, "كايضرني ضهري هادي سيمانة", "Wat is er aan de hand?", ["een week rugpijn", "een week hoofdpijn", "een maand rugpijn"], "*ḍəhri … hādi sīmāna*."),
    lu(LU, "الصيف اللي فات زرنا العائلة ف طنجة", "Wat deden ze vorige zomer?", ["Ze bezochten familie.", "Ze werkten in Tanger.", "Ze bleven thuis."], "*zərna l-ʿāʾila*."),
    lu(LU, "ما غاديش نشريها، غلى من لاخرى", "Waarom koopt deze persoon het niet?", ["Het is duurder dan de andere.", "Het is kleiner dan de andere.", "Het is niet mooi."], "*ġla mən*: duurder dan."),
    lu(LU, "شكون ديك المرا اللي لابسة جلابة خضرة؟", "Naar wie vraagt deze persoon?", ["een vrouw met een groene djellaba", "een vrouw met een blauwe djellaba", "een man met een groene jas"], "*lābsa jəllāba xəḍra*."),
    lu(LU, "عيطت ليك جوج د المرات ولكن ما جاوبتيش", "Wat zegt deze persoon?", ["Ik heb je twee keer gebeld.", "Je hebt me twee keer gebeld.", "Ik heb je tien keer gebeld."], "*ʿəyyəṭṭ līk jūj d l-mərrāt*."),
    lu(LU, "عندي تلاتة د الولاد، الكبير عندو طناش عام", "Hoe oud is het oudste kind?", ["12", "3", "20"], "*ṭnāš ʿām*."),
    # Grammatica
    vh(HD, "Vervoeg in het heden: «قرا» (lezen, leren)", "qra", "ana nti huma", "*ka-* + persoonsletter."),
    vt(VT, "Vervoeg in het verleden: «رجع» (terugkomen)", "rjee", "ana hiya hna", "*-t, -at, -na*."),
    vh(TK, "Zet «دار» (doen) in de toekomst:", "dar", "ana huwa ntuma", "«غادي» + kaal werkwoord.", tijd="toekomst"),
    vt(NV, "Maak ontkennend in het verleden: «شاف» (zien)", "shaf", "ana huwa huma", "«ما» … «ش».", niet=True),
    iv(KA, "خاصهم ___ دابا.", "Ze moeten nu gaan.", ["يمشيو", "كايمشيو", "مشاو"], "Na *moeten* de kale vorm.", x="خاصو"),
    iv(VR, "ملي كنت صغير ___ كانخاف من الضلام.", "Toen ik klein was, was ik bang in het donker.", ["كنت", "كان", "غادي"], "Gewoonte van vroeger: *kunt kan-*.", x="كنت"),
    iv(HH, "مي؟ ___ البارح.", "Mijn moeder? Die heb ik gisteren gezien.", ["شفتها", "شفتو", "شفت ليها"], "Direct: *-ha*.", x="شفتها"),
    iv(AW, "الأستاذة شرحات ___ الدرس مزيان.", "De lerares legde ons de les goed uit.", ["لينا", "ليهم", "عندنا"], "*Aan ons*.", x="لينا"),
    iv(BZ, "سلمى ___ حدا الباب.", "Salma staat bij de deur.", ["واقفة", "واقف", "واقفين"], "Vrouw: *-a*.", x="واقف"),
    mk(GB, "Hoe zeg je \"Vergeet het niet!\" tegen een vrouw?", ["ما تنسايش", "ما نسيتيش", "ما كاتنسايش"], "Verbod: kale vorm in de sandwich.", x="ما تنساش"),
    mk(AA, "Welke vorm is goed?", ["ربعة د البيوت", "ربعة بيت", "ربعة د البيت"], "3 tot en met 10: meervoud.", x="بيوت"),
    od(VB, "Ik ben naar de apotheek gegaan om medicijnen te kopen.", "مشيت للفرماسيان باش نشري الدوا.", "«باش» + kale vorm."),
    od(VG, "Mijn nieuwe huis is groter dan het oude.", "الدار الجديدة ديالي كبر من القديمة.", "«كبر من» verandert niet."),
    # Woordenschat
    ko(V, "سبيطار | ziekenhuis\nجيران | buren\nصالير | salaris\nقراية | studie\nعرس | bruiloft"),
    ko(V, "ديما | altijd\nمن بعد | daarna\nهادي شحال | lang geleden\nدابا | nu\nبعد غدا | overmorgen"),
    mk(BK, "Iemand is net getrouwd. Wat zeg je?", ["مبروك", "الله يشافيك", "على سلامتك"], "*Gefeliciteerd.*", x="مبروك"),
    mk(CH, "Wat staat hier? **7na f l9ahwa, aji 3ndna!**", ["We zijn in het café, kom naar ons!", "Ik drink koffie, wil je ook?", "We gaan naar huis, kom je mee?"], "*ḥna f l-qəhwa, āji ʿəndna!*"),
    # Schrijven en vertalen
    an(MVH, "كبرت ف الرباط، ولكن قررت نسكن ف هولندا.", "kbərt f r-Rbāṭ, walākin qərrərt nəskən f hulanda.", ["ik {groeide op in Rabat/ben opgegroeid in Rabat/ben in Rabat opgegroeid}{,/} maar {/ik }{besloot/heb besloten} in Nederland te {gaan /}wonen"], "Na *besluiten* de kale vorm.", x="قررت"),
    an(NV, "ما نعستش مزيان حيت كان الصهد.", "ma nʿəstš məzyān ḥīt kān ṣ-ṣəhd.", ["ik {heb niet goed geslapen/sliep niet goed/heb slecht geslapen/sliep slecht} {omdat het heet was/omdat het warm was/want het was heet/want het was warm}"], "«كان الصهد»: het was heet.", x="الصهد"),
    na(VT, "Gisteren ben ik naar de markt gegaan.", ["البارح {/أنا }مشيت {للسوق/ل السوق}", "{/أنا }مشيت {للسوق/ل السوق} البارح"], "*l-bārəḥ mšīt l-s-sūq*.", x="مشيت"),
    na(KA, "Ik kan morgen niet komen.", ["{/أنا }{ما نقدرش/مانقدرش} نجي غدا", "غدا {/أنا }{ما نقدرش/مانقدرش} نجي"], "*ma nəqdərš nji ġədda*.", x="ما نقدرش"),
    na(AW, "Geef me je nummer. (tegen een man)", "عطيني {النمرة ديالك/نمرتك/الرقم ديالك}", "*ʿṭīni n-nəmra dyālək*.", x="عطيني"),
    na(VG, "Dit café is beter dan dat.", "هاد القهوة {حسن/أحسن} من {ديك/هديك/لاخرى}", "*had l-qəhwa ḥsən mən dīk*.", x="حسن من"),
]
assert len(toets) == 40, len(toets)
les(1, 4, "NE2", "Niveau-evaluatie A2−", "Ben je klaar voor jaar 2? Lezen, luisteren, grammatica en woordenschat van heel jaar 1", ["**Lezen:** een levensverhaal, een dag op de markt en een bericht over een afspraak.", "**Luisteren:** de weg, reistijden, klachten en gebeurtenissen verstaan.", "**Grammatica:** alle tijden, de ontkenning en de aangehechte voornaamwoorden.", "**Woordenschat en vertalen:** de thema's van heel jaar 1.", "Advies: ga door naar jaar 2 als je in totaal 70% haalt én geen onderdeel onder 60% scoort. Zie de uitslag per onderdeel."], [], [], [], toets, typ="evaluatie")
