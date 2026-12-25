"""Darija, jaar 1 periode 1 blok 2: L05 t/m L08 en H02.  Gebruik: py tools/darija/p1_blok2.py"""
from dlib import *
tags(da_meervoud="Wij, jullie, zij en meervoud op -īn", da_lidwoord="Het lidwoord", da_bijvoeglijk="Mensen en dingen beschrijven", da_aanwijzen="Aanwijzen: dit en dat", da_vragen="Vragen stellen")
V, D, P, H, Z, F = "da-woorden", "da-gesprek", "da-voornaamwoorden", "da-herkomst", "da-zijn", "da-geslacht"
M, L_, B, W, Q = "da-meervoud", "da-lidwoord", "da-bijvoeglijk", "da-aanwijzen", "da-vragen"

# ───────────────────────────── L05 ─────────────────────────────
wd = woorden(1, 1, "L05", """
حنا | ḥna | wij | voornaamwoord | Met een hese ḥ; «هنا» (*hna*) is *hier*. | احنا;أحنا
نتوما | ntuma | jullie | voornaamwoord | Voor mannen, vrouwen en gemengde groepen. | أنتوما
هوما | huma | zij (meer personen) | voornaamwoord | | هما
ساكنين | sāknīn | wonen (over een groep) | bijvoeglijk naamwoord
خدامين | xəddāmīn | aan het werk (over een groep) | bijvoeglijk naamwoord
مشغولين | məšġūlīn | druk, bezet (over een groep) | bijvoeglijk naamwoord
عيان | ʿəyyān | moe | bijvoeglijk naamwoord | Vrouw: «عيانة» (*ʿəyyāna*). Groep: «عيانين» (*ʿəyyānīn*).
فرحان | fərḥān | blij | bijvoeglijk naamwoord | Vrouw: «فرحانة» (*fərḥāna*). Groep: «فرحانين» (*fərḥānīn*).
واجد | wājəd | klaar (om te gaan) | bijvoeglijk naamwoord | Vrouw: «واجدة» (*wājda*). Groep: «واجدين» (*wājdīn*).
كاملين | kāmlīn | allemaal | bijvoeglijk naamwoord
مغاربة | mġārba | Marokkanen | zelfstandig naamwoord | Eén Marokkaan: «مغربي». Dit meervoud leer je apart.
هولنديين | hulandiyyīn | Nederlanders | zelfstandig naamwoord
طلبة | ṭəlba | studenten | zelfstandig naamwoord | Eén student: «طالب».
صحاب | ṣḥāb | vrienden | zelfstandig naamwoord | «صحابي» (*ṣḥābi*) is *mijn vrienden*.
الناس | n-nās | de mensen | zelfstandig naamwoord
مع | mʿa | met | voorzetsel | | معا
بزاف | bəzzāf | heel, erg;veel | bijwoord | Staat achter het woord: «عيان بزاف» (heel moe). | بالزاف
شوية | šwiyya | een beetje | bijwoord
""")
gr = [
    gram("Wij, jullie en zij",
        vb("""حنا من هولندا. | ḥna mən hulanda. | Wij komen uit Nederland.
نتوما طلبة؟ | ntuma ṭəlba? | Zijn jullie studenten?
هوما صحابي. | huma ṣḥābi. | Zij zijn mijn vrienden."""),
        tekst("Met deze drie heb je alle voornaamwoorden compleet. Hier staan ze naast de vormen die je al kende:"),
        tabel(["Eén persoon", "Nederlands", "Groep", "Nederlands"], [
            ["أنا|āna", "ik", "حنا|ḥna", "wij"], ["نتا / نتي|nta / nti", "jij", "نتوما|ntuma", "jullie"], ["هو / هي|huwa / hiya", "hij / zij", "هوما|huma", "zij"]], [0, 2]),
        waarom("In het meervoud vervalt het verschil tussen man en vrouw. Of je nu tegen drie vrouwen of drie mannen praat, het is altijd «نتوما». Dat scheelt: er zijn maar **acht** vormen om te onthouden, en in de trainer zie je precies die acht terug."),
        letop("«حنا» (*ḥna*, wij) en «هنا» (*hna*, hier) verschillen alleen in de eerste klank. De ḥ komt diep uit je keel, alsof je op een bril ademt. «حنا هنا» is *wij zijn hier*.")),
    gram("Een groep beschrijven: de uitgang -īn",
        vb("""حنا ساكنين ف بلجيكا. | ḥna sāknīn f bəljīka. | Wij wonen in België.
هوما مشغولين اليوم. | huma məšġūlīn l-yūm. | Zij zijn vandaag druk.
نتوما واجدين؟ | ntuma wājdīn? | Zijn jullie klaar?"""),
        tekst("Uit les 1 ken je «كي دايرين؟» voor een groep. Dezelfde **-īn** zet je achter de meeste woorden die zeggen hoe iemand is:"),
        tabel(["Man", "Vrouw (-a)", "Groep (-īn)", "Nederlands"], [
            ["ساكن|sākən", "ساكنة|sākna", "ساكنين|sāknīn", "woont / wonen"], ["خدام|xəddām", "خدامة|xəddāma", "خدامين|xəddāmīn", "aan het werk"],
            ["عيان|ʿəyyān", "عيانة|ʿəyyāna", "عيانين|ʿəyyānīn", "moe"], ["هولندي|hulandi", "هولندية|hulandiyya", "هولنديين|hulandiyyīn", "Nederlands"]], [0, 1, 2]),
        waarom("Het systeem heeft drie vakjes: niets, *-a* en *-īn*. Je kiest het vakje door te kijken **over wie** de zin gaat. Ook hier valt de korte ə weg als er een klinker volgt: *sākən → sāknīn*, net als bij *sākna*."),
        letop("Niet elk meervoud gaat zo. «مغربي» wordt «مغاربة» (*mġārba*) en «طالب» wordt «طلبة» (*ṭəlba*). Het woord verandert dan van binnen, zoals bij ons *stad – steden*. Zulke meervouden leer je per woord.")),
    gram("Gesprek: op bezoek",
        vb("""سلام! كي دايرين؟ | slām! ki dāyrīn? | Hoi! Hoe gaat het met jullie?
لاباس، الحمد لله. عيانين شوية. | lābās, l-ḥəmdu li-llāh. ʿəyyānīn šwiyya. | Goed, godzijdank. Een beetje moe.
شكون هوما؟ | škūn huma? | Wie zijn zij?
هوما صحابي، طلبة من فاس. | huma ṣḥābi, ṭəlba mən fās. | Dat zijn mijn vrienden, studenten uit Fes.
مرحبا! حنا فرحانين بزاف. | mərḥba! ḥna fərḥānīn bəzzāf. | Welkom! Wij zijn heel blij."""),
        letop("«بزاف» en «شوية» staan **achter** het woord waar ze bij horen: *moe een beetje*, *blij heel*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "حنا | wij\nنتوما | jullie\nهوما | zij (meer personen)\nمع | met\nكاملين | allemaal"),
        ko(V, "عيان | moe\nفرحان | blij\nواجد | klaar\nبزاف | heel, erg\nشوية | een beetje"),
        lu(V, "صحاب", "Wat hoor je?", ["vrienden", "studenten", "mensen"], "Je hoorde «صحاب» (*ṣḥāb*)."),
        lu(P, "حنا", "Wat hoor je?", ["wij", "hier", "zij"], "Met de hese ḥ: «حنا» (*ḥna*, wij)."),
    ]),
    ("Wij, jullie, zij", [
        mk(P, "Je praat tegen twee vriendinnen. Welk woord gebruik je voor \"jullie\"?", ["نتوما", "نتي", "هوما"], "Voor elke groep waar je **tegen** praat: «نتوما».", x="نتوما"),
        iv(P, "___ من بلجيكا وساكنين ف هولندا.", "Wij komen uit België en wonen in Nederland.", ["حنا", "هنا", "أنا"], "*Wij* is «حنا» met ح. «هنا» is *hier*.", x="حنا"),
        iv(P, "شكون ___؟ هوما صحابي.", "Wie zijn zij? Dat zijn mijn vrienden.", ["هوما", "هو", "نتوما"], "Meer personen over wie je praat: «هوما».", x="هوما"),
        mk(P, "Wat betekent «حنا هنا»?", ["Wij zijn hier.", "Wij zijn wij.", "Hier is hij."], "*ḥna hna*: twee woorden die maar één klank verschillen.", x="حنا"),
    ]),
    ("De uitgang -īn", [
        vv(M, "Geef de vorm voor een groep:", [("خدام", "خدامين", "xəddāmīn"), ("عيان", "عيانين", "ʿəyyānīn"), ("ساكن", "ساكنين", "sāknīn"), ("هولندي", "هولنديين", "hulandiyyīn")], "Zet *-īn* («ين») achter het woord."),
        vv(M, "Vul aan met \"moe\":", [("هو", "عيان", "ʿəyyān"), ("هي", "عيانة", "ʿəyyāna"), ("هوما", "عيانين", "ʿəyyānīn")], "Niets, *-a* of *-īn*: kijk over wie het gaat."),
        iv(M, "نتوما ___ اليوم؟", "Zijn jullie vandaag druk?", ["مشغولين", "مشغول", "مشغولة"], "Bij «نتوما» hoort *-īn*.", x="مشغولين"),
        iv(M, "سلمى ونادية ___ ف الرباط.", "Salma en Nadia wonen in Rabat.", ["ساكنين", "ساكنة", "ساكن"], "Twee personen is een groep: *sāknīn*.", x="ساكنين"),
        od(M, "Wij zijn vandaag heel moe.", "حنا عيانين بزاف اليوم.", "«بزاف» staat achter *moe*.", ["اليوم. حنا عيانين بزاف", "حنا اليوم. عيانين بزاف"]),
    ]),
    ("Vertalen", [
        an(M, "هوما خدامين ف كازا.", "huma xəddāmīn f kāza.", ["{zij/ze} {werken/zijn aan het werk} in {casablanca/casa}"], "*-īn* hoort bij de groep.", x="خدامين"),
        an(D, "حنا مع صحاب من فاس.", "ḥna mʿa ṣḥāb mən fās.", ["{wij/we} zijn {met/bij} vrienden uit fes"], "«مع» is *met*.", x="مع"),
        na(P, "Zijn jullie studenten?", "{واش /}{نتوما/أنتوما} طلبة", "*ntuma ṭəlba?*", x="طلبة"),
        na(M, "Zij (meer personen) zijn blij.", "{هوما/هما} فرحانين", "*huma fərḥānīn*.", x="فرحان"),
        na(M, "Wij wonen in Nederland.", "{حنا/احنا} ساكنين {ف هولندا/في هولندا/فهولندا}", "*ḥna sāknīn f hulanda*.", x="ساكنين"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel hardop over jou en je vrienden of familie als groep: waar jullie vandaan komen, waar jullie wonen en hoe jullie je voelen.",
        """حنا من هولندا، ساكنين ف مدينة صغيرة. حنا فرحانين بزاف. | ḥna mən hulanda, sāknīn f mdīna ṣġīra. ḥna fərḥānīn bəzzāf. | Wij komen uit Nederland en wonen in een kleine stad. We zijn heel blij.
صحابي مشغولين اليوم. هوما خدامين. | ṣḥābi məšġūlīn l-yūm. huma xəddāmīn. | Mijn vrienden zijn vandaag druk. Ze zijn aan het werk.""",
        ["Ik gebruikte *ḥna* met een hese ḥ.", "Ik zette *-īn* achter de woorden over de groep.", "Ik vertelde ook iets over *huma*.", "Ik gebruikte *bəzzāf* of *šwiyya*."],
        "«صغيرة» (*ṣġīra*, klein) leer je in les 7.")]),
]
toets = [
    ko(V, "الناس | de mensen\nمغاربة | Marokkanen\nهوما | zij (meer personen)\nمع | met"),
    mk(V, "Wat betekent «عيان بزاف»?", ["heel moe", "een beetje moe", "heel blij"], "«بزاف» is *heel*, «شوية» *een beetje*.", x="بزاف"),
    mk(P, "Welk rijtje betekent \"wij – jullie – zij\"?", ["حنا – نتوما – هوما", "هوما – حنا – نتوما", "أنا – نتا – هو"], "Het tweede deel van de tabel uit deze les."),
    mk(M, "Wat past: \"huma … \" (klaar)?", ["واجدين", "واجد", "واجدة"], "Groep: *-īn*.", x="واجد"),
    mk(M, "Wat is het meervoud van «طالب»?", ["طلبة", "طالبة", "طالبين"], "Dit meervoud verandert van binnen: *ṭəlba*. «طالبة» is één studente.", x="طلبة"),
    lu(M, "هوما ساكنين ف طنجة", "Wat hoor je?", ["Zij wonen in Tanger.", "Hij woont in Tanger.", "Wij wonen in Tanger."], "*huma* en *-īn*."),
    lu(V, "شوية", "Wat hoor je?", ["een beetje", "heel veel", "allemaal"], "Je hoorde «شوية» (*šwiyya*)."),
    iv(P, "___ طلبة؟ لا، حنا خدامين.", "Zijn jullie studenten? Nee, wij werken.", ["نتوما", "حنا", "نتا"], "De vraag gaat naar een groep.", x="نتوما"),
    vv(M, "Geef de vorm voor een groep:", [("مشغول", "مشغولين", "məšġūlīn"), ("فرحان", "فرحانين", "fərḥānīn"), ("واجد", "واجدين", "wājdīn")], "Met *-īn*."),
    od(M, "Zij komen uit Marokko, maar ze wonen in België.", "هوما من المغرب، ولكن ساكنين ف بلجيكا.", "*mən* – *walākin* – *f*."),
    an(P, "حنا هولنديين.", "ḥna hulandiyyīn.", ["{wij/we} zijn nederlanders", "{wij/we} zijn nederlands"], "Groep op *-īn*.", x="هولنديين"),
    na(M, "Wij zijn moe.", "{حنا/احنا} عيانين", "*ḥna ʿəyyānīn*.", x="عيان"),
    na(P, "Wie zijn zij? (meer personen)", "شكون {هوما/هما}", "*škūn huma?*", x="هوما"),
]
les(1, 1, "L05", "Wij, jullie, zij", "Over een groep praten", ["over een groep praten met *wij*, *jullie* en *zij*.", "een groep beschrijven met de uitgang *-īn*.", "zeggen dat iets heel erg of een beetje zo is."], wd, gr, oef, toets)

# ───────────────────────────── L06 ─────────────────────────────
wd = woorden(1, 1, "L06", """
باب | bāb | deur | zelfstandig naamwoord
كتاب | ktāb | boek | zelfstandig naamwoord
ستيلو | stīlu | pen | zelfstandig naamwoord | Uit het Frans (*stylo*).
دفتر | dəftər | schrift | zelfstandig naamwoord
كرسي | kursi | stoel | zelfstandig naamwoord
طبلة | ṭəbla | tafel | zelfstandig naamwoord | Vrouwelijk.
قسم | qism | klas;klaslokaal | zelfstandig naamwoord
دار | dār | huis | zelfstandig naamwoord | Vrouwelijk, ook al eindigt het niet op -a.
بيت | bīt | kamer | zelfstandig naamwoord | Let op: *kamer*, niet *huis*.
كوزينة | kuzīna | keuken | zelfstandig naamwoord | Uit het Spaans (*cocina*).
سرجم | sərjəm | raam | zelfstandig naamwoord | In andere streken ook «شرجم» (*šərjəm*). | شرجم
ضو | ḍu | licht | zelfstandig naamwoord | Ook: *elektriciteit*.
تيليفون | tilifūn | telefoon | zelfstandig naamwoord | | تلفون;تليفون
ساروت | sārūt | sleutel | zelfstandig naamwoord
ما | ma | water | zelfstandig naamwoord | Bijna altijd met lidwoord: «الما» (*l-ma*). | ماء
خبز | xubz | brood | zelfstandig naamwoord
شمس | šəms | zon | zelfstandig naamwoord | Vrouwelijk.
كاس | kās | glas | zelfstandig naamwoord
صاك | ṣāk | tas | zelfstandig naamwoord | Uit het Frans (*sac*). | ساك
بيسي | pīsi | computer | zelfstandig naamwoord | Van *pc*. | پيسي
زنقة | zənqa | straat | zelfstandig naamwoord | Vrouwelijk.
ناموسية | nāmūsiyya | bed | zelfstandig naamwoord | Vrouwelijk.
حيط | ḥīṭ | muur | zelfstandig naamwoord
ورقة | wərqa | blad papier | zelfstandig naamwoord | Vrouwelijk.
""")
gr = [
    gram("Het lidwoord: l- voor elk woord",
        vb("""الكتاب هنا. | l-ktāb hna. | Het boek is hier.
الباب تما. | l-bāb təmma. | De deur is daar.
يوسف ف الكوزينة. | Yūsəf f l-kuzīna. | Youssef is in de keuken."""),
        tekst("*De* en *het* zijn in het Darija allebei **l-**, geschreven als «ال», vast aan het woord. Voor *een* staat er meestal niets: «كتاب» is *(een) boek*, «الكتاب» *het boek*."),
        waarom("Eén lidwoord voor alles: je hoeft dus nooit te gokken tussen *de* en *het*. Je spreekt het uit als een korte *l*, vast aan de volgende klank: *lbāb*, *lktāb*. Er komt geen duidelijke *al-* voor."),
        letop("Na «ف» (*in*) blijft het lidwoord gewoon staan: «ف الدار» (*f d-dār*, in het huis). Je ziet het ook aan elkaar geschreven: «فالدار».")),
    gram("Als de l verdwijnt: ššəms, ddār, ssārūt",
        vb("""الشمس سخونة. | š-šəms sxūna. | De zon is heet.
الساروت ف الصاك. | s-sārūt f ṣ-ṣāk. | De sleutel zit in de tas.
حنا ف الدار. | ḥna f d-dār. | Wij zijn thuis. (in het huis)"""),
        tekst("Voor sommige letters hoor je de *l* niet. In plaats daarvan wordt de eerste letter van het woord **dubbel** uitgesproken. In het schrift blijft «ال» staan."),
        tabel(["Je hoort de l", "Nederlands", "De l verdwijnt", "Nederlands"], [
            ["الباب|l-bāb", "de deur", "الدار|d-dār", "het huis"], ["الكتاب|l-ktāb", "het boek", "الشمس|š-šəms", "de zon"],
            ["القسم|l-qism", "de klas", "الساروت|s-sārūt", "de sleutel"], ["الما|l-ma", "het water", "الطبلة|ṭ-ṭəbla", "de tafel"], ["الخبز|l-xubz", "het brood", "الزنقة|z-zənqa", "de straat"]], [0, 2]),
        waarom("Dit is gemakzucht van de tong, en dat is goed nieuws. Bij *d, t, s, z, š, j, n, r* en hun zware broers *ṣ, ḍ, ṭ* ligt je tong al bijna op de plek van de *l*. De *l* glijdt dan vanzelf in de volgende letter. Bij *b, k, m, q, x* zit de klank ergens anders in je mond, en blijft de *l* hoorbaar."),
        letop("Je kende dit al zonder het te weten: *ṣbāḥ **l**-xīr* met een l, maar *s-salāmu ʿlīkum* en *r-rbāṭ* zonder. Ook «الجار» (*j-jār*, de buurman) hoort in dit rijtje.")),
    gram("Gesprek: waar is de sleutel?",
        vb("""سمح ليا، الساروت هنا؟ | sməḥ liya, s-sārūt hna? | Sorry, is de sleutel hier?
لا، الساروت ف الكوزينة. | la, s-sārūt f l-kuzīna. | Nee, de sleutel is in de keuken.
والتيليفون؟ | u t-tilifūn? | En de telefoon?
التيليفون تما، ف الصاك. | t-tilifūn təmma, f ṣ-ṣāk. | De telefoon is daar, in de tas.
شكرا بزاف! | šukran bəzzāf! | Heel erg bedankt!"""),
        letop("«شكرا بزاف» is een handige vaste combinatie: *heel erg bedankt*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "باب | deur\nكرسي | stoel\nطبلة | tafel\nسرجم | raam\nحيط | muur"),
        ko(V, "خبز | brood\nما | water\nكاس | glas\nساروت | sleutel\nصاك | tas"),
        ko(V, "ستيلو | pen\nدفتر | schrift\nورقة | blad papier\nقسم | klas\nكتاب | boek"),
        mk(V, "Wat is «بيت» in het Darija?", ["een kamer", "een huis", "een bed"], "Een huis is «دار».", x="بيت"),
        lu(V, "ناموسية", "Wat hoor je?", ["bed", "keuken", "straat"], "Je hoorde «ناموسية» (*nāmūsiyya*)."),
    ]),
    ("Hoor je de l?", [
        mk(L_, "Hoe spreek je «الشمس» uit?", ["š-šəms", "l-šəms", "al-šəms"], "De *l* gaat op in de *š*.", x="شمس"),
        mk(L_, "Hoe spreek je «الكتاب» uit?", ["l-ktāb", "k-ktāb", "t-tāb"], "Bij *k* blijft de *l* hoorbaar.", x="كتاب"),
        mk(L_, "Bij welk woord hoor je de *l* **niet**?", ["الدار", "الباب", "الما"], "*d-dār*: de tong ligt bij *d* op dezelfde plek als bij *l*.", x="دار"),
        mk(L_, "Bij welk woord hoor je de *l* **wel**?", ["الخبز", "الساروت", "الزنقة"], "*l-xubz*: de x zit achter in je keel.", x="خبز"),
        lu(L_, "الطبلة", "Wat hoor je?", ["de tafel", "de stoel", "een deur"], "Je hoorde «الطبلة» (*ṭ-ṭəbla*)."),
    ]),
    ("Met of zonder lidwoord", [
        vv(L_, "Zet het lidwoord ervoor:", [("كتاب", "الكتاب", "l-ktāb"), ("دار", "الدار", "d-dār"), ("باب", "الباب", "l-bāb"), ("شمس", "الشمس", "š-šəms")], "In het schrift is het altijd «ال»; alleen de uitspraak verschilt."),
        iv(L_, "___ ف الكوزينة.", "Het brood is in de keuken.", ["الخبز", "خبز", "الكاس"], "*Het* brood: met «ال».", x="خبز"),
        iv(L_, "سلمى ف ___.", "Salma is in de klas.", ["القسم", "الباب", "الشمس"], "*l-qism*.", x="قسم"),
        od(L_, "De telefoon is in de tas.", "التيليفون ف الصاك.", "Ding + «ف» + plaats."),
        od(D, "Sorry, is de sleutel hier?", "سمح ليا، الساروت هنا؟", "Een vraag zonder andere volgorde.", ["الساروت هنا؟ سمح ليا،"]),
    ]),
    ("Vertalen", [
        an(L_, "الما ف الكاس.", "l-ma f l-kās.", ["het water {is/zit} in het glas"], "«ال» is *de* en *het*.", x="كاس"),
        an(L_, "البيسي ف البيت.", "l-pīsi f l-bīt.", ["de {computer/pc} {is/staat} in de kamer"], "«بيت» is *kamer*.", x="بيسي"),
        na(L_, "het boek", "الكتاب", "*l-ktāb*.", x="كتاب"),
        na(L_, "De deur is hier.", "الباب {هنا/هنايا}", "*l-bāb hna*.", x="باب"),
        na(L_, "Wij zijn in de keuken.", "{حنا/احنا} {ف الكوزينة/في الكوزينة/فالكوزينة}", "*ḥna f l-kuzīna*.", x="كوزينة"),
    ]),
    ("Zelf spreken", [spreek(D, "Loop door je kamer of huis en noem hardop acht dingen met het lidwoord. Zeg bij vier ervan waar ze zijn.",
        """الباب، الطبلة، السرجم، الناموسية. | l-bāb, ṭ-ṭəbla, s-sərjəm, n-nāmūsiyya. | De deur, de tafel, het raam, het bed.
الكتاب هنا. الستيلو ف الصاك. الخبز ف الكوزينة. | l-ktāb hna. s-stīlu f ṣ-ṣāk. l-xubz f l-kuzīna. | Het boek is hier. De pen zit in de tas. Het brood is in de keuken.""",
        ["Ik noemde acht dingen.", "Ik zei een *l* bij woorden als *bāb* en *ktāb*.", "Ik verdubbelde de eerste letter bij woorden als *dār* en *šəms*.", "Ik zei van vier dingen waar ze zijn."],
        "Plak in het echt briefjes op je spullen; dat werkt verrassend goed.")]),
]
toets = [
    ko(V, "زنقة | straat\nضو | licht\nكوزينة | keuken\nتيليفون | telefoon"),
    mk(V, "Wat betekent «دار»?", ["huis", "kamer", "deur"], "«بيت» is *kamer*, «باب» *deur*.", x="دار"),
    mk(L_, "Wat is \"de pen\"?", ["الستيلو", "ستيلو", "الدفتر"], "Met «ال», uitgesproken *s-stīlu*.", x="ستيلو"),
    mk(L_, "Hoe spreek je «الزنقة» uit?", ["z-zənqa", "l-zənqa", "l-ənqa"], "De *l* gaat op in de *z*.", x="زنقة"),
    mk(L_, "In welk rijtje hoor je bij **alle** woorden de *l*?", ["الباب، القسم، الما", "الدار، الشمس، الباب", "الكتاب، الساروت، الخبز"], "*b, q, m* laten de *l* staan."),
    lu(L_, "السرجم", "Wat hoor je?", ["het raam", "de sleutel", "de muur"], "Je hoorde «السرجم» (*s-sərjəm*)."),
    lu(L_, "الدفتر ف الصاك", "Wat hoor je?", ["Het schrift zit in de tas.", "Het schrift ligt op tafel.", "Het boek zit in de tas."], "*d-dəftər f ṣ-ṣāk*."),
    iv(L_, "___ ف الكاس.", "Het water zit in het glas.", ["الما", "ما", "الخبز"], "*Het* water: «الما».", x="ما"),
    vv(L_, "Zet het lidwoord ervoor:", [("كرسي", "الكرسي", "l-kursi"), ("طبلة", "الطبلة", "ṭ-ṭəbla"), ("حيط", "الحيط", "l-ḥīṭ")], "Schrift altijd «ال»."),
    od(L_, "Het boek is daar, in de klas.", "الكتاب تما، ف القسم.", "Eerst *daar*, dan de precieze plek."),
    an(L_, "الساروت ف الدار.", "s-sārūt f d-dār.", ["de sleutel {is/ligt} {in het huis/in huis/thuis}"], "«الدار» is *het huis*.", x="ساروت"),
    na(L_, "de zon", "الشمس", "*š-šəms*.", x="شمس"),
    na(L_, "Het brood is hier.", "الخبز {هنا/هنايا}", "*l-xubz hna*.", x="خبز"),
]
les(1, 1, "L06", "In de klas en thuis", "Voorwerpen en het lidwoord", ["voorwerpen in de klas en thuis benoemen.", "het lidwoord gebruiken en goed uitspreken.", "zeggen dat iets hier, daar of ergens in is."], wd, gr, oef, toets)

# ───────────────────────────── L07 ─────────────────────────────
wd = woorden(1, 1, "L07", """
كبير | kbīr | groot;oud (over mensen) | bijvoeglijk naamwoord
صغير | ṣġīr | klein;jong | bijvoeglijk naamwoord
طويل | ṭwīl | lang | bijvoeglijk naamwoord
قصير | qṣīr | kort;klein van lengte | bijvoeglijk naamwoord
زوين | zwīn | mooi | bijvoeglijk naamwoord | Over mensen en dingen.
خايب | xāyəb | lelijk;slecht | bijvoeglijk naamwoord | Vrouwelijk: «خايبة» (*xāyba*).
جديد | jdīd | nieuw | bijvoeglijk naamwoord
قديم | qdīm | oud (over dingen) | bijvoeglijk naamwoord
غليظ | ġlīḍ | dik | bijvoeglijk naamwoord | | غليض
رقيق | rqīq | dun, slank | bijvoeglijk naamwoord
ظريف | ḍrīf | aardig, lief | bijvoeglijk naamwoord | | ضريف
معقول | məʿqūl | serieus, betrouwbaar | bijvoeglijk naamwoord
ذكي | dki | slim | bijvoeglijk naamwoord | Vrouwelijk: «ذكية» (*dkiyya*).
سخون | sxūn | heet, warm | bijvoeglijk naamwoord
بارد | bārəd | koud | bijvoeglijk naamwoord | Vrouwelijk: «باردة» (*bārda*).
غالي | ġāli | duur | bijvoeglijk naamwoord | Vrouwelijk: «غالية» (*ġālya*).
رخيص | rxīṣ | goedkoop | bijvoeglijk naamwoord
ساهل | sāhəl | makkelijk | bijvoeglijk naamwoord | Vrouwelijk: «ساهلة» (*sāhla*).
صعيب | ṣʿīb | moeilijk | bijvoeglijk naamwoord
نقي | nqi | schoon | bijvoeglijk naamwoord | Vrouwelijk: «نقية» (*nqiyya*).
موسخ | mwəssəx | vies | bijvoeglijk naamwoord | Vrouwelijk: «موسخة» (*mwəssxa*).
شعر | šʿər | haar (op je hoofd) | zelfstandig naamwoord
عينين | ʿīnīn | ogen | zelfstandig naamwoord | Eén oog: «عين» (*ʿīn*).
حيت | ḥīt | want, omdat | voegwoord
""")
gr = [
    gram("Groot of grote: de vorm past bij het woord",
        vb("""يوسف طويل. | Yūsəf ṭwīl. | Youssef is lang.
سلمى طويلة وظريفة. | Salma ṭwīla u ḍrīfa. | Salma is lang en aardig.
الدار قديمة، ولكن زوينة. | d-dār qdīma, walākin zwīna. | Het huis is oud, maar mooi."""),
        tekst("Een bijvoeglijk naamwoord krijgt **-a** bij een vrouw. Maar ook **dingen** zijn in het Darija mannelijk of vrouwelijk, dus die *-a* komt ook bij een tafel of een straat."),
        tabel(["Mannelijk", "Vrouwelijk", "Nederlands"], [
            ["كبير|kbīr", "كبيرة|kbīra", "groot"], ["زوين|zwīn", "زوينة|zwīna", "mooi"], ["بارد|bārəd", "باردة|bārda", "koud"], ["غالي|ġāli", "غالية|ġālya", "duur"], ["ذكي|dki", "ذكية|dkiyya", "slim"]], [0, 1]),
        waarom("Hoe weet je of een ding vrouwelijk is? Bijna altijd door te luisteren: eindigt het op **-a**, dan is het vrouwelijk (*ṭəbla, zənqa, mdīna*). De *-a* van het ding en de *-a* van het bijvoeglijk naamwoord rijmen dan: *ṭ-ṭəbla kbīra*."),
        letop("Een paar woorden zijn vrouwelijk zonder *-a*. Onthoud nu vooral «دار» (*dār*, huis) en «شمس» (*šəms*, zon): «الدار كبيرة».")),
    gram("Een groot huis, het grote huis, het huis is groot",
        vb("""دار كبيرة | dār kbīra | een groot huis
الدار الكبيرة | d-dār l-kbīra | het grote huis
الدار كبيرة. | d-dār kbīra. | Het huis is groot."""),
        tekst("Het bijvoeglijk naamwoord staat altijd **achter** het woord: *huis groot*.", "Met het lidwoord maak je er drie verschillende dingen van. Kijk goed waar «ال» staat:"),
        tabel(["Lidwoord", "Darija", "Nederlands"], [
            ["nergens", "كتاب جديد|ktāb jdīd", "een nieuw boek"], ["bij allebei", "الكتاب الجديد|l-ktāb j-jdīd", "het nieuwe boek"], ["alleen bij het eerste", "الكتاب جديد|l-ktāb jdīd", "Het boek is nieuw."]], [1]),
        waarom("Het tweede «ال» is een lijmstrip: het zegt \"dit woord hoort nog bij het vorige\". Laat je het weg, dan begint er nieuwe informatie, en dat is precies wat in het Nederlands *is* doet. Zo kan het Darija zonder *is* en blijft het toch duidelijk."),
        letop("Wil je *het grote huis* zeggen en vergeet je het tweede lidwoord, dan zeg je een hele zin: *het huis is groot*.")),
    gram("Over een groep",
        vb("""هوما ظريفين. | huma ḍrīfīn. | Zij zijn aardig.
الناس زوينين. | n-nās zwīnīn. | De mensen zijn mooi.
ولاد كبار | wlād kbār | grote jongens"""),
        tekst("Bij een groep gebruik je de *-īn* uit les 5. Vier veelgebruikte woorden hebben een eigen meervoud: «كبار» (*kbār*, groot), «صغار» (*ṣġār*, klein), «طوال» (*ṭwāl*, lang) en «قصار» (*qṣār*, kort)."),
        waarom("Juist de woorden die mensen het vaakst zeggen, houden hun oude, onregelmatige vorm. Dat is in het Nederlands ook zo: *goed – beter*, niet *goeder*. Alle vier hebben hetzelfde klankpatroon met een lange *ā*, dus als je er één kent, ken je ze alle vier."),
        letop("De *-īn*-vorm moet je zelf kunnen maken. De vier met *ā* hoef je nu alleen te herkennen.")),
    gram("Gesprek: hoe ziet hij eruit?",
        vb("""شكون يوسف؟ | škūn Yūsəf? | Wie is Youssef?
يوسف طويل ورقيق. | Yūsəf ṭwīl u rqīq. | Youssef is lang en slank.
الشعر قصير؟ | š-šʿər qṣīr? | Is zijn haar kort?
إييه، الشعر قصير. وهو ظريف بزاف. | iyyəh, š-šʿər qṣīr. u huwa ḍrīf bəzzāf. | Ja, zijn haar is kort. En hij is heel aardig.
مزيان، حيت أنا جديد هنا. | məzyān, ḥīt āna jdīd hna. | Mooi, want ik ben nieuw hier."""),
        letop("Bij lichaamsdelen zegt het Darija vaak gewoon *het haar*. Uit het gesprek blijkt van wie.")),
]
oef = [
    ("Tegenstellingen", [
        ko(V, "كبير | groot\nصغير | klein\nطويل | lang\nقصير | kort\nجديد | nieuw"),
        ko(V, "سخون | heet\nبارد | koud\nغالي | duur\nرخيص | goedkoop\nنقي | schoon"),
        mk(V, "Wat is het tegenovergestelde van «ساهل»?", ["صعيب", "غالي", "نقي"], "*sāhəl* makkelijk, *ṣʿīb* moeilijk.", x="صعيب"),
        mk(V, "Welk woord gebruik je voor een oud **ding**?", ["قديم", "كبير", "طويل"], "Over mensen zeg je «كبير», over dingen «قديم».", x="قديم"),
        lu(V, "ظريف", "Wat hoor je?", ["aardig", "dik", "slim"], "Je hoorde «ظريف» (*ḍrīf*)."),
    ]),
    ("De juiste vorm", [
        vv(B, "Geef de vrouwelijke vorm:", [("زوين", "زوينة", "zwīna"), ("بارد", "باردة", "bārda"), ("ذكي", "ذكية", "dkiyya"), ("قديم", "قديمة", "qdīma")], "Met *-a*; de korte ə valt weg in *bārda*."),
        iv(B, "الزنقة ___.", "De straat is lang.", ["طويلة", "طويل", "الطويلة"], "«زنقة» eindigt op *-a*: vrouwelijk.", x="طويل"),
        iv(B, "الكرسي ___.", "De stoel is nieuw.", ["جديد", "جديدة", "الجديد"], "«كرسي» is mannelijk.", x="جديد"),
        iv(B, "الدار ___، ولكن زوينة.", "Het huis is klein, maar mooi.", ["صغيرة", "صغير", "الصغير"], "«دار» is vrouwelijk, ook zonder *-a*.", x="صغير"),
        lu(B, "هي ذكية بزاف", "Wat hoor je?", ["Zij is heel slim.", "Hij is heel slim.", "Zij is heel aardig."], "*dkiyya* is de vrouwelijke vorm."),
    ]),
    ("Het grote huis of het huis is groot?", [
        mk(B, "Wat betekent «الكتاب الجديد»?", ["het nieuwe boek", "Het boek is nieuw.", "een nieuw boek"], "Twee keer «ال»: de woorden horen bij elkaar.", x="جديد"),
        mk(B, "Wat betekent «الطبلة نقية»?", ["De tafel is schoon.", "de schone tafel", "een schone tafel"], "Alleen het eerste woord heeft «ال»: een hele zin.", x="نقي"),
        mk(B, "Hoe zeg je \"een mooi huis\"?", ["دار زوينة", "زوينة دار", "الدار الزوينة"], "Eerst het ding, dan hoe het is, zonder lidwoord.", x="زوين"),
        od(B, "Het grote raam is vies.", "السرجم الكبير موسخ.", "*het raam het grote – vies*."),
        od(B, "Het brood is goedkoop en koud.", "الخبز رخيص وبارد.", "Eerst «رخيص», dan met «و» het tweede woord.", ["وبارد. الخبز رخيص"]),
    ]),
    ("Vertalen", [
        an(B, "كريم صغير، ولكن معقول.", "Karīm ṣġīr, walākin məʿqūl.", ["karim is {jong/klein}{,/} maar {serieus/betrouwbaar}"], "«صغير» over mensen: *jong* of *klein*.", x="معقول"),
        an(B, "التيليفون الجديد غالي.", "t-tilifūn j-jdīd ġāli.", ["de nieuwe telefoon is duur"], "Eerst een groep met twee keer «ال», dan de informatie.", x="غالي"),
        na(B, "Zij is lang.", "هي طويلة", "*hiya ṭwīla*.", x="طويل"),
        na(B, "Het water is koud.", "{الما/الماء} بارد", "*l-ma bārəd*. «الما» is mannelijk.", x="بارد"),
        na(B, "het grote huis", "الدار الكبيرة", "*d-dār l-kbīra*: twee keer het lidwoord.", x="كبير"),
    ]),
    ("Zelf spreken", [spreek(D, "Beschrijf hardop één persoon en één ding uit je huis. Gebruik voor elk minstens drie bijvoeglijke naamwoorden.",
        """صاحبتي ليلى قصيرة، ظريفة وذكية. الشعر طويل. | ṣāḥəbti Layla qṣīra, ḍrīfa u dkiyya. š-šʿər ṭwīl. | Mijn vriendin Layla is klein, aardig en slim. Ze heeft lang haar.
الطبلة قديمة وكبيرة، ولكن زوينة. | ṭ-ṭəbla qdīma u kbīra, walākin zwīna. | De tafel is oud en groot, maar mooi.""",
        ["Ik beschreef een persoon met drie woorden.", "Ik beschreef een ding met drie woorden.", "Ik gebruikte *-a* bij vrouwen en vrouwelijke dingen.", "Ik zette het bijvoeglijk naamwoord achteraan."],
        "Luister of de *-a*'s rijmen: *ṭ-ṭəbla qdīma u kbīra*.")]),
]
toets = [
    ko(V, "خايب | lelijk\nغليظ | dik\nموسخ | vies\nعينين | ogen"),
    mk(V, "Wat betekent «رخيص»?", ["goedkoop", "duur", "dun"], "«رقيق» is *dun*, «غالي» *duur*.", x="رخيص"),
    mk(B, "Wat past: \"l-mdīna …\" (mooi)?", ["زوينة", "زوين", "زوينين"], "«المدينة» eindigt op *-a*.", x="زوين"),
    mk(B, "Hoe zeg je \"Het huis is oud\"?", ["الدار قديمة", "الدار القديمة", "دار قديمة"], "Alleen «ال» bij het eerste woord.", x="قديم"),
    mk(B, "Wat betekent «الستيلو الصغير»?", ["de kleine pen", "De pen is klein.", "een kleine pen"], "Twee keer «ال»: de woorden horen bij elkaar.", x="صغير"),
    lu(B, "الما سخون", "Wat hoor je?", ["Het water is heet.", "het hete water", "Het water is koud."], "*l-ma sxūn*: een hele zin."),
    lu(V, "صعيب", "Wat hoor je?", ["moeilijk", "makkelijk", "klein"], "Je hoorde «صعيب» (*ṣʿīb*)."),
    iv(B, "نادية ___ وظريفة.", "Nadia is slim en aardig.", ["ذكية", "ذكي", "الذكية"], "Nadia is een vrouw: *dkiyya*.", x="ذكي"),
    vv(B, "Geef de vrouwelijke vorm:", [("كبير", "كبيرة", "kbīra"), ("غالي", "غالية", "ġālya"), ("موسخ", "موسخة", "mwəssxa")], "Met *-a*."),
    od(B, "De nieuwe leraar is heel aardig.", "الأستاذ الجديد ظريف بزاف.", "*de leraar de nieuwe – aardig heel*."),
    an(B, "الدارجة ساهلة.", "d-dārija sāhla.", ["{het /}darija is {makkelijk/gemakkelijk}"], "«الدارجة» is vrouwelijk: *sāhla*.", x="ساهل"),
    na(B, "Hij is lang en slank.", "هو طويل ورقيق", "*huwa ṭwīl u rqīq*.", x="رقيق"),
    na(B, "De deur is nieuw.", "الباب جديد", "*l-bāb jdīd*. «باب» is mannelijk.", x="جديد"),
]
les(1, 1, "L07", "Mensen beschrijven", "Zeggen hoe iemand of iets is", ["zeggen hoe iemand eruitziet en is.", "bijvoeglijke naamwoorden mannelijk en vrouwelijk maken.", "het verschil horen tussen *het grote huis* en *het huis is groot*."], wd, gr, oef, toets)

# ───────────────────────────── L08 ─────────────────────────────
wd = woorden(1, 1, "L08", """
هادا | hāda | dit, deze (mannelijk) | aanwijzend voornaamwoord | | هدا;هذا
هادي | hādi | dit, deze (vrouwelijk) | aanwijzend voornaamwoord | | هدي;هذه;هذي
هادو | hādu | deze (meer dan één) | aanwijzend voornaamwoord | | هدو;هذو
هداك | hadāk | dat, die (mannelijk) | aanwijzend voornaamwoord | | هاداك
هديك | hadīk | dat, die (vrouwelijk) | aanwijzend voornaamwoord | | هاديك
هدوك | hadūk | die (meer dan één) | aanwijzend voornaamwoord | | هادوك
واش | wāš | (begin van een ja/nee-vraag) | vraagwoord | Heeft zelf geen vertaling: «واش نتا طالب؟» is *Ben jij student?*
حاجة | ḥāja | ding;iets | zelfstandig naamwoord
شي واحد | ši wāḥəd | iemand | uitdrukking
كلمة | kəlma | woord | zelfstandig naamwoord
معنى | məʿna | betekenis | zelfstandig naamwoord | | معنا
بالدارجة | b-d-dārija | in het Darija | uitdrukking
بالهولندية | b-l-hulandiyya | in het Nederlands | uitdrukking
تصويرة | təṣwīra | foto | zelfstandig naamwoord
هدية | hdiyya | cadeau | zelfstandig naamwoord
حانوت | ḥānūt | winkeltje | zelfstandig naamwoord | De kleine buurtwinkel.
جامع | jāməʿ | moskee | zelfstandig naamwoord
مدرسة | mədrāsa | school | zelfstandig naamwoord
أتاي | atāy | thee | zelfstandig naamwoord | | اتاي;آتاي
صحيح | ṣḥīḥ | juist, waar | bijvoeglijk naamwoord
""")
gr = [
    gram("Dit en deze: hāda, hādi, hādu",
        vb("""هادا كتاب. | hāda ktāb. | Dit is een boek.
هادي سلمى. | hādi Salma. | Dit is Salma.
هادو صحابي. | hādu ṣḥābi. | Dit zijn mijn vrienden."""),
        tekst("Om iets aan te wijzen kies je tussen drie woorden. Je kijkt daarbij naar het ding of de persoon die je aanwijst:"),
        tabel(["", "Dichtbij", "Verder weg", "Voorbeeld"], [
            ["mannelijk", "هادا|hāda", "هداك|hadāk", "een boek, een man"], ["vrouwelijk", "هادي|hādi", "هديك|hadīk", "een tafel, een vrouw"], ["meer dan één", "هادو|hādu", "هدوك|hadūk", "vrienden, boeken"]], [1, 2]),
        waarom("Je herkent hier oude bekenden: de **-i** hoorde je al bij «نتي» (vrouw) en de **-u** hoort bij een groep. Het Darija gebruikt dezelfde klanken steeds voor dezelfde taak. Met **-k** erachter wijs je verder weg."),
        letop("«هادا كتاب» is een hele zin: *dit is een boek*. Er staat, net als in les 4, geen woord voor *is*.")),
    gram("Vragen met wāš",
        vb("""واش هادا أتاي؟ | wāš hāda atāy? | Is dit thee?
واش نتي مغربية؟ | wāš nti məġribiyya? | Ben jij Marokkaanse?
واش هادي مدرسة؟ لا، هادي دار. | wāš hādi mədrāsa? la, hādi dār. | Is dit een school? Nee, dit is een huis."""),
        tekst("«واش» zet je vóór een gewone zin en je hebt een **ja/nee-vraag**. Verder verandert er niets aan de zin."),
        waarom("In les 4 deed je stem al het werk. «واش» is een waarschuwing vooraf: *let op, er komt een vraag*. Handig aan de telefoon of in een druk café. Beide manieren zijn goed; met «واش» is het duidelijker."),
        letop("Staat er al een vraagwoord zoals «شنو», «شكون» of «منين», dan gebruik je «واش» niet.")),
    gram("Wat of wie?",
        vb("""شنو هادا؟ | šnu hāda? | Wat is dit?
شكون هداك؟ | škūn hadāk? | Wie is dat? (een man, verder weg)
شنو معنى 'حانوت' بالهولندية؟ | šnu məʿna 'ḥānūt' b-l-hulandiyya? | Wat betekent 'ḥānūt' in het Nederlands?"""),
        tekst("Vraag je naar een **ding**, dan gebruik je «شنو». Vraag je naar een **persoon**, dan gebruik je «شكون». De volgorde is altijd vraagwoord + aanwijswoord."),
        waarom("Weet je nog niet wat iets is, dan kun je ook niet weten of het vrouwelijk is. Daarom vraag je standaard «شنو هادا؟» met de mannelijke vorm. In het antwoord kies je wel de juiste: «هادي تصويرة»."),
        letop("«شنو معنى…» is de nuttigste vraag van deze les. Hiermee leer je op straat zelf nieuwe woorden.")),
    gram("Gesprek: foto's kijken",
        vb("""شنو هادا؟ | šnu hāda? | Wat is dit?
هادي تصويرة من طنجة. | hādi təṣwīra mən ṭanja. | Dit is een foto uit Tanger.
زوينة! وشكون هديك؟ | zwīna! u škūn hadīk? | Mooi! En wie is dat? (die vrouw)
هديك نادية، جارتي. | hadīk Nādya, jārti. | Dat is Nadia, mijn buurvrouw.
واش هدوك صحابك؟ | wāš hadūk ṣḥābək? | Zijn dat je vrienden?
إييه، صحيح. | iyyəh, ṣḥīḥ. | Ja, dat klopt."""),
        letop("«صحابك» is «صحاب» met *-ək*, *jouw*. Die uitgang ken je van «سميتك».")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "كلمة | woord\nتصويرة | foto\nهدية | cadeau\nجامع | moskee\nأتاي | thee"),
        mk(V, "Wat koop je in een «حانوت»?", ["brood en water", "een huis", "een foto van een moskee"], "Een *ḥānūt* is het winkeltje op de hoek.", x="حانوت"),
        mk(V, "Iemand vraagt: «شنو معنى \"ساروت\" بالهولندية؟» Wat antwoord je?", ["sleutel", "tas", "straat"], "«معنى» is *betekenis*: *Wat betekent sārūt in het Nederlands?*", x="معنى"),
        lu(V, "شي واحد", "Wat hoor je?", ["iemand", "iets", "niemand"], "Je hoorde «شي واحد» (*ši wāḥəd*)."),
    ]),
    ("Aanwijzen", [
        iv(W, "___ كتاب جديد.", "Dit is een nieuw boek.", ["هادا", "هادي", "هادو"], "«كتاب» is mannelijk.", x="هادا"),
        iv(W, "___ طبلة قديمة.", "Dit is een oude tafel.", ["هادي", "هادا", "هادو"], "«طبلة» is vrouwelijk.", x="هادي"),
        iv(W, "___ صحابي من فاس.", "Dit zijn mijn vrienden uit Fes.", ["هادو", "هادا", "هادي"], "Meer dan één: «هادو».", x="هادو"),
        mk(W, "Je wijst naar een man aan de overkant van de straat. Wat zeg je?", ["هداك", "هادا", "هديك"], "Verder weg en mannelijk: *hadāk*.", x="هداك"),
        vv(W, "Van dichtbij naar verder weg:", [("هادا", "هداك", "hadāk"), ("هادي", "هديك", "hadīk"), ("هادو", "هدوك", "hadūk")], "Met *-k* wijs je verder weg."),
        lu(W, "هديك مدرسة", "Wat hoor je?", ["Dat is een school.", "Dit is een school.", "Dat is een moskee."], "*hadīk*: verder weg, vrouwelijk."),
    ]),
    ("Vragen stellen", [
        mk(Q, "Je ziet een onbekend ding. Wat vraag je?", ["شنو هادا؟", "شكون هادا؟", "واش هادا؟"], "Naar een ding vraag je met «شنو».", x="هادا"),
        mk(Q, "Wat doet «واش» in een zin?", ["Het maakt er een ja/nee-vraag van.", "Het betekent *wat*.", "Het betekent *is*."], "«واش» heeft zelf geen vertaling.", x="واش"),
        od(Q, "Ben jij student? (tegen een man)", "واش نتا طالب؟", "«واش» + gewone zin."),
        od(Q, "Wie is dat? Is het je vriend?", "شكون هداك؟ واش صاحبك؟", "Eerst het vraagwoord, dan een ja/nee-vraag met «واش»."),
        iv(Q, "___ هادي؟ هادي جارتي.", "Wie is dit? Dit is mijn buurvrouw.", ["شكون", "شنو", "واش"], "Het antwoord is een persoon.", x="هادي"),
    ]),
    ("Vertalen", [
        an(Q, "واش هادي هدية؟", "wāš hādi hdiyya?", ["is dit een cadeau{/tje}?", "is dit {het/'n} cadeau?"], "«واش» vertaal je niet.", x="هدية"),
        an(W, "هداك جامع كبير.", "hadāk jāməʿ kbīr.", ["dat is een grote moskee"], "«جامع» is in het Darija mannelijk.", x="جامع"),
        na(Q, "Wat is dit?", "{شنو/آشنو} {هادا/هدا}", "*šnu hāda?*", x="هادا"),
        na(Q, "Is hij Marokkaan?", "{واش /}هو مغربي", "*wāš huwa məġribi?*", x="واش"),
        na(W, "Dit is Salma.", "هادي سلمى", "*hādi Salma*.", x="هادي"),
    ]),
    ("Zelf spreken", [spreek(D, "Wijs hardop zes dingen aan om je heen: drie dichtbij en drie verder weg. Stel daarna drie vragen met *šnu*, *škūn* en *wāš*.",
        """هادا تيليفون، هادي ورقة، هادو كتوبة. | hāda tilifūn, hādi wərqa, hādu ktūba. | Dit is een telefoon, dit is een blad papier, dit zijn boeken.
هداك باب وهديك زنقة. شنو هداك؟ واش هداك حانوت؟ | hadāk bāb u hadīk zənqa. šnu hadāk? wāš hadāk ḥānūt? | Dat is een deur en dat is een straat. Wat is dat? Is dat een winkeltje?""",
        ["Ik wees drie dingen dichtbij aan.", "Ik wees drie dingen verder weg aan.", "Ik gebruikte *hādi* of *hadīk* bij vrouwelijke woorden.", "Ik stelde een vraag met *šnu*, *škūn* en *wāš*."],
        "«كتوبة» (*ktūba*) is het meervoud van «كتاب».")]),
]
toets = [
    ko(V, "حاجة | ding\nمدرسة | school\nشي واحد | iemand\nصحيح | juist, waar"),
    mk(V, "Wat betekent «بالدارجة»?", ["in het Darija", "in het Nederlands", "met Darija-les"], "«ب» is hier *in* (een taal).", x="بالدارجة"),
    mk(W, "Welk woord past bij «مدينة»?", ["هادي", "هادا", "هادو"], "«مدينة» is vrouwelijk.", x="هادي"),
    mk(W, "Wat is het verschil tussen «هادا» en «هداك»?", ["*hadāk* is verder weg", "*hadāk* is vrouwelijk", "*hadāk* is meervoud"], "De *-k* wijst verder weg.", x="هداك"),
    mk(Q, "Welke vraag is **fout**?", ["واش شكون هو؟", "شكون هو؟", "واش هو هنا؟"], "«واش» gebruik je niet samen met een ander vraagwoord.", x="واش"),
    lu(W, "هادو طلبة", "Wat hoor je?", ["Dit zijn studenten.", "Dit is een studente.", "Dat zijn studenten."], "*hādu*: meer dan één, dichtbij."),
    lu(Q, "واش هادا أتاي؟", "Wat hoor je?", ["Is dit thee?", "Wat is dit?", "Dit is thee."], "«واش» maakt er een ja/nee-vraag van."),
    iv(Q, "___ هداك؟ هداك حانوت.", "Wat is dat? Dat is een winkeltje.", ["شنو", "شكون", "واش"], "Een ding: «شنو».", x="حانوت"),
    vv(W, "\"Dit is…\" Kies het aanwijswoord bij:", [("كرسي", "هادا", "hāda"), ("تصويرة", "هادي", "hādi"), ("صحاب", "هادو", "hādu")], "Mannelijk, vrouwelijk, meer dan één."),
    od(Q, "Is dit een nieuwe foto?", "واش هادي تصويرة جديدة؟", "«واش» + *dit* + ding + hoe het is."),
    an(Q, "شنو معنى هادي؟", "šnu məʿna hādi?", ["wat betekent {dit/deze/dat}?", "wat is de betekenis {van dit/hiervan/van deze}?"], "«معنى» is *betekenis*.", x="معنى"),
    na(Q, "Wie is dit? (een man)", "شكون {هادا/هدا}", "*škūn hāda?*", x="هادا"),
    na(W, "Dit is een deur.", "{هادا/هدا} باب", "*hāda bāb*.", x="هادا"),
]
les(1, 1, "L08", "Wat is dit?", "Iets aanwijzen en ernaar vragen", ["iets dichtbij en verder weg aanwijzen.", "een ja/nee-vraag stellen met *wāš*.", "vragen wat of wie iets is en wat een woord betekent."], wd, gr, oef, toets)

# ───────────────────────────── H02 ─────────────────────────────
gr = [
    gram("Overzicht: drie vakjes, overal",
        tabel(["", "Man / mannelijk", "Vrouw / vrouwelijk", "Groep"], [
            ["wie", "هو|huwa", "هي|hiya", "هوما|huma"], ["hoe", "عيان|ʿəyyān", "عيانة|ʿəyyāna", "عيانين|ʿəyyānīn"],
            ["dit", "هادا|hāda", "هادي|hādi", "هادو|hādu"], ["dat", "هداك|hadāk", "هديك|hadīk", "هدوك|hadūk"]], [1, 2, 3]),
        waarom("Bijna alles in dit blok was dezelfde keuze: **mannelijk, vrouwelijk of een groep?** Stel jezelf die vraag vóór je een zin begint. Dan vallen het voornaamwoord, het aanwijswoord en het bijvoeglijk naamwoord vanzelf op hun plek.")),
    gram("Overzicht: het lidwoord",
        tabel(["Darija", "Nederlands", "Waarom"], [
            ["باب كبير|bāb kbīr", "een grote deur", "geen lidwoord"], ["الباب الكبير|l-bāb l-kbīr", "de grote deur", "lidwoord bij allebei"],
            ["الباب كبير|l-bāb kbīr", "De deur is groot.", "alleen bij het eerste: een zin"]], [0]),
        letop("Denk ook aan de uitspraak: *l-bāb*, maar *d-dār* en *š-šəms*.")),
    gram("Een volledig gesprek",
        vb("""سلام! واش نتوما من هنا؟ | slām! wāš ntuma mən hna? | Hoi! Komen jullie hiervandaan?
لا، حنا هولنديين. شنو هداك؟ | la, ḥna hulandiyyīn. šnu hadāk? | Nee, wij zijn Nederlanders. Wat is dat?
هداك الجامع الكبير. قديم بزاف وزوين. | hadāk j-jāməʿ l-kbīr. qdīm bəzzāf u zwīn. | Dat is de grote moskee. Heel oud en mooi.
وهديك الدار الصغيرة؟ | u hadīk d-dār ṣ-ṣġīra? | En dat kleine huis daar?
هديك مدرسة. الطلبة تما اليوم. | hadīk mədrāsa. ṭ-ṭəlba təmma l-yūm. | Dat is een school. De studenten zijn er vandaag.
شكرا بزاف! بسلامة. | šukran bəzzāf! b-slāma. | Heel erg bedankt! Tot ziens.""")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "ساروت | sleutel\nشوية | een beetje\nغالي | duur\nكلمة | woord\nالناس | de mensen"),
        ko(V, "بيت | kamer\nنقي | schoon\nهدية | cadeau\nمع | met\nضو | licht"),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["حانوت", "كبير", "طويل"], "«حانوت» is een winkeltje; de andere twee beschrijven iets.", x="حانوت"),
        lu(V, "كوزينة", "Wat hoor je?", ["keuken", "straat", "school"], "Je hoorde «كوزينة» (*kuzīna*)."),
    ]),
    ("Mannelijk, vrouwelijk of groep", [
        vv(M, "Vul aan met \"blij\":", [("يوسف", "فرحان", "fərḥān"), ("سلمى", "فرحانة", "fərḥāna"), ("الناس", "فرحانين", "fərḥānīn")], "Niets, *-a*, *-īn*."),
        iv(W, "___ دار زوينة.", "Dit is een mooi huis.", ["هادي", "هادا", "هادو"], "«دار» is vrouwelijk.", x="دار"),
        iv(B, "الناموسية ___.", "Het bed is klein.", ["صغيرة", "صغير", "الصغيرة"], "Vrouwelijk, en alleen het eerste woord heeft «ال».", x="ناموسية"),
        mk(P, "Karim en Salma: \"… xəddāmīn\". Welk woord past?", ["هوما", "هو", "نتي"], "Twee personen over wie je praat.", x="هوما"),
    ]),
    ("Zinnen bouwen", [
        od(B, "De nieuwe stoel is duur.", "الكرسي الجديد غالي.", "Twee keer «ال» voor *de nieuwe stoel*, dan *duur*."),
        od(Q, "Zijn jullie vandaag druk?", "واش نتوما مشغولين اليوم؟", "«واش» + gewone zin.", ["اليوم؟ واش نتوما مشغولين", "واش اليوم؟ نتوما مشغولين"]),
        mk(L_, "Hoe spreek je «الناس» uit?", ["n-nās", "l-nās", "l-ās"], "De *l* gaat op in de *n*.", x="الناس"),
        iv(Q, "___ معنى 'سرجم' بالهولندية؟", "Wat betekent 'sərjəm' in het Nederlands?", ["شنو", "شكون", "منين"], "Naar een betekenis vraag je met «شنو».", x="معنى"),
    ]),
    ("Vertalen", [
        an(B, "المدينة القديمة زوينة بزاف.", "l-mdīna l-qdīma zwīna bəzzāf.", ["de oude {stad/binnenstad} is {heel/erg} mooi"], "Twee keer «ال» en daarna de informatie.", x="مدينة"),
        an(W, "هدوك طلبة من بلجيكا.", "hadūk ṭəlba mən bəljīka.", ["{dat/die} zijn studenten uit belgië"], "*hadūk*: meer dan één, verder weg.", x="هدوك"),
        na(M, "Wij zijn klaar.", "{حنا/احنا} واجدين", "*ḥna wājdīn*.", x="واجد"),
        na(L_, "Het schrift is in de tas.", "الدفتر {ف الصاك/في الصاك/فالصاك}", "*d-dəftər f ṣ-ṣāk*.", x="دفتر"),
        na(Q, "Is dit de sleutel?", "{واش /}{هادا/هدا} {هو /}الساروت", "*wāš hāda s-sārūt?*", x="ساروت"),
    ]),
    ("Zelf spreken", [spreek(D, "Geef hardop een rondleiding door een huis of een buurt aan een groepje vrienden. Wijs minstens vijf dingen aan en zeg hoe ze zijn.",
        """مرحبا! هادي الكوزينة. صغيرة، ولكن نقية. | mərḥba! hādi l-kuzīna. ṣġīra, walākin nqiyya. | Welkom! Dit is de keuken. Klein, maar schoon.
وهداك البيت الكبير. واش نتوما عيانين؟ | u hadāk l-bīt l-kbīr. wāš ntuma ʿəyyānīn? | En dat is de grote kamer. Zijn jullie moe?""",
        ["Ik wees vijf dingen aan met *hāda*, *hādi* of verder weg.", "Ik beschreef ze met de juiste vorm.", "Ik gebruikte het lidwoord met de goede uitspraak.", "Ik stelde de groep een vraag met *wāš ntuma…*"],
        "Doe het lopend: dan koppel je het woord aan de plek.")]),
]
toets = [
    ko(V, "زنقة | straat\nفرحان | blij\nصعيب | moeilijk\nحاجة | ding"),
    mk(V, "Wat betekent «كاملين»?", ["allemaal", "studenten", "samenwerken"], "*kāmlīn*: allemaal.", x="كاملين"),
    mk(P, "Wat is het verschil tussen «حنا» en «هنا»?", ["*wij* en *hier*", "*hier* en *wij*", "Er is geen verschil."], "«حنا» met de hese ḥ is *wij*.", x="حنا"),
    mk(L_, "Bij welk woord verdwijnt de *l* in de uitspraak?", ["الصاك", "الكتاب", "القسم"], "*ṣ-ṣāk*.", x="صاك"),
    mk(B, "Hoe zeg je \"de kleine tas\"?", ["الصاك الصغير", "الصاك صغير", "صاك صغير"], "Lidwoord bij allebei.", x="صاك"),
    lu(M, "حنا خدامين ف المدرسة", "Wat hoor je?", ["Wij werken op school.", "Zij werken op school.", "Hij werkt op school."], "*ḥna … xəddāmīn*."),
    lu(W, "هديك الدار غالية", "Wat hoor je?", ["Dat huis is duur.", "Dit huis is goedkoop.", "Dat is een oud huis."], "*hadīk* wijst verder weg, *ġālya* is *duur*."),
    iv(W, "___ ستيلو جديد.", "Dat is een nieuwe pen. (verder weg)", ["هداك", "هديك", "هدوك"], "«ستيلو» is mannelijk.", x="هداك"),
    iv(B, "القسم ___.", "Het klaslokaal is groot.", ["كبير", "كبيرة", "الكبير"], "Mannelijk en geen tweede «ال».", x="قسم"),
    vv(M, "Geef de vorm voor een groep:", [("ساكن", "ساكنين", "sāknīn"), ("ظريف", "ظريفين", "ḍrīfīn"), ("هولندي", "هولنديين", "hulandiyyīn")], "Met *-īn*."),
    od(D, "Dit zijn mijn vrienden, ze zijn heel aardig.", "هادو صحابي، هوما ظريفين بزاف.", "Alles in de groepsvorm: *hādu, huma, -īn*."),
    an(Q, "واش هادا كتاب جديد؟", "wāš hāda ktāb jdīd?", ["is dit een nieuw boek?"], "Zonder lidwoord: *een*.", x="كتاب"),
    na(Q, "Wat is dat? (verder weg)", "{شنو/آشنو} {هداك/هاداك}", "*šnu hadāk?*", x="هداك"),
    na(B, "Het water is heet.", "{الما/الماء} سخون", "*l-ma sxūn*.", x="سخون"),
]
les(1, 1, "H02", "Herhaling blok 2", "Groepen, lidwoord, beschrijven en aanwijzen", ["over mannen, vrouwen en groepen praten in de juiste vorm.", "het lidwoord goed gebruiken en uitspreken.", "dingen aanwijzen, beschrijven en ernaar vragen."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 5 tot en met 8 in je flashcards; hieronder komen ze door elkaar terug.")
