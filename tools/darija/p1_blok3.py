"""Darija, jaar 1 periode 1 blok 3: L09 t/m L12, H03 en PT1.  Gebruik: py tools/darija/p1_blok3.py"""
from dlib import *
tags(da_getallen="Getallen", da_hebben="Hebben: ʿəndi, ʿəndək …", da_familie="Familie en bezit", da_ontkenning="Ontkennen met māši en ma…š", da_gevoel="Zeggen hoe je je voelt")
V, G, A, D, P, N, H, Z, F = "da-woorden", "da-groeten", "da-aanspreken", "da-gesprek", "da-voornaamwoorden", "da-naam", "da-herkomst", "da-zijn", "da-geslacht"
M, L_, B, W, Q = "da-meervoud", "da-lidwoord", "da-bijvoeglijk", "da-aanwijzen", "da-vragen"
T, E, K, O, S = "da-getallen", "da-hebben", "da-familie", "da-ontkenning", "da-gevoel"

# ───────────────────────────── L09 ─────────────────────────────
wd = woorden(1, 1, "L09", """
صفر | ṣifr | nul | telwoord
واحد | wāḥəd | één | telwoord | Bij een vrouwelijk woord: «وحدة» (*wəḥda*).
جوج | jūj | twee | telwoord
تلاتة | tlāta | drie | telwoord | | ثلاثة
ربعة | rəbʿa | vier | telwoord | | أربعة;اربعة
خمسة | xəmsa | vijf | telwoord
ستة | sətta | zes | telwoord
سبعة | səbʿa | zeven | telwoord
تمنية | tmənya | acht | telwoord | | ثمنية;تمانية
تسعود | təsʿūd | negen | telwoord | | تسعة
عشرة | ʿəšra | tien | telwoord
شحال | šḥāl | hoeveel | vraagwoord
نمرة | nəmra | nummer | zelfstandig naamwoord | Vrouwelijk. Je hoort ook «رقم» (*rəqm*). | رقم
درهم | dərhəm | dirham | zelfstandig naamwoord | De munt van Marokko. Meer dan één: «دراهم» (*drāhəm*).
كتوبة | ktūba | boeken | zelfstandig naamwoord | Eén boek: «كتاب».
ولاد | wlād | jongens;kinderen | zelfstandig naamwoord | Eén jongen: «ولد».
بنات | bnāt | meisjes | zelfstandig naamwoord | Eén meisje: «بنت».
مرة | mərra | keer | zelfstandig naamwoord | *Eén keer* is «مرة وحدة». Meer keren: «مرات» (*mərrāt*).
""")
gr = [
    gram("Tellen van nul tot tien",
        vb("""واحد، جوج، تلاتة! | wāḥəd, jūj, tlāta! | Eén, twee, drie!
ربعة، خمسة، ستة | rəbʿa, xəmsa, sətta | vier, vijf, zes"""),
        tekst("Leer de getallen als een liedje, in drie groepjes: 1-2-3, 4-5-6 en 7-8-9-10. Zeg ze daarna ook achterstevoren."),
        tabel(["Getal", "Darija", "Getal", "Darija"], [
            ["1", "واحد|wāḥəd", "6", "ستة|sətta"], ["2", "جوج|jūj", "7", "سبعة|səbʿa"], ["3", "تلاتة|tlāta", "8", "تمنية|tmənya"], ["4", "ربعة|rəbʿa", "9", "تسعود|təsʿūd"], ["5", "خمسة|xəmsa", "10", "عشرة|ʿəšra"]], [1, 3]),
        waarom("«جوج» lijkt op geen enkel ander getal. Het betekende oorspronkelijk *een paar*, zoals wij *een paar schoenen* zeggen. In Marokko heeft dat woord het gewone getal twee verdrongen. Je hoort er een Marokkaan meteen aan."),
        letop("«سبعة» (7) en «تسعود» (9) worden door beginners vaak verwisseld. Luister naar het begin: *səbʿa* begint met s en *təsʿūd* met t.")),
    gram("Je telefoonnummer geven",
        vb("""شنو نمرة التيليفون؟ | šnu nəmrət t-tilifūn? | Wat is het telefoonnummer?
صفر، ستة، جوج، خمسة… | ṣifr, sətta, jūj, xəmsa… | nul, zes, twee, vijf…"""),
        tekst("Zeg een nummer cijfer voor cijfer, zoals wij dat ook doen. Een mobiel nummer begint in Marokko net als in Nederland vaak met «صفر ستة» (06)."),
        waarom("In «نمرة التيليفون» (*nəmrət t-tilifūn*) hoor je een *t* tussen de twee woorden. Dat ken je van «جارة سلمى»: een woord op *-a* krijgt een *-t* als er meteen achter staat waar het bij hoort: *nummer-van de telefoon*."),
        letop("Veel Marokkanen geven hun nummer in het Frans en in tweetallen. Vraag gerust «بالدارجة، عافاك» (*in het Darija, alsjeblieft*).")),
    gram("Drie boeken, vijf dirham",
        vb("""جوج كتوبة | jūj ktūba | twee boeken
تلاتة د الكتوبة | tlāta d l-ktūba | drie boeken
خمسة د الدراهم | xəmsa d d-drāhəm | vijf dirham
شحال؟ | šḥāl? | Hoeveel?"""),
        tekst("Na **twee** komt het meervoud meestal meteen. Van **drie tot en met tien** zet je er «د» (*d*, van) en het lidwoord tussen: *drie van de boeken*. Bij **één** staat het getal erachter: «كتاب واحد»."),
        tabel(["Aantal", "Darija", "Nederlands"], [
            ["1", "كتاب واحد|ktāb wāḥəd", "één boek"], ["2", "جوج كتوبة|jūj ktūba", "twee boeken"], ["3–10", "ربعة د الكتوبة|rəbʿa d l-ktūba", "vier boeken"]], [1]),
        waarom("«د» is een klein lijmwoordje. Wij kennen het ook: *een glas **van** het water* werd *een glas water*, maar het Darija laat het lijmwoordje staan. In les 13 kom je de lange vorm tegen."),
        letop("Je hoort ook korte vormen zonder «د», zoals *səbʿ snīn* (zeven jaar). Die hoef je nog niet zelf te maken.")),
    gram("Gesprek: in het winkeltje",
        vb("""السلام عليكم. شحال الخبز؟ | s-salāmu ʿlīkum. šḥāl l-xubz? | Goedendag. Hoeveel kost het brood?
جوج دراهم. | jūj drāhəm. | Twee dirham.
وأتاي؟ | u atāy? | En thee?
عشرة د الدراهم. | ʿəšra d d-drāhəm. | Tien dirham.
مزيان. شكرا، بسلامة! | məzyān. šukran, b-slāma! | Goed. Dank je, tot ziens!"""),
        letop("Voor *kost* heb je geen werkwoord nodig: *hoeveel het brood?* is genoeg.")),
]
oef = [
    ("Getallen herkennen", [
        ko(T, "واحد | 1\nجوج | 2\nتلاتة | 3\nربعة | 4\nخمسة | 5"),
        ko(T, "ستة | 6\nسبعة | 7\nتمنية | 8\nتسعود | 9\nعشرة | 10"),
        lu(T, "سبعة", "Welk getal hoor je?", ["7", "9", "4"], "Je hoorde «سبعة» (*səbʿa*)."),
        lu(T, "تسعود", "Welk getal hoor je?", ["9", "7", "10"], "Je hoorde «تسعود» (*təsʿūd*)."),
        lu(T, "صفر، ستة، جوج", "Welk begin van een telefoonnummer hoor je?", ["0 6 2", "0 7 2", "0 6 3"], "*ṣifr, sətta, jūj*."),
    ]),
    ("Tellen", [
        vv(T, "Schrijf het getal voluit:", [("2", "جوج", "jūj"), ("5", "خمسة", "xəmsa"), ("8", "تمنية", "tmənya"), ("10", "عشرة", "ʿəšra")], "Kijk naar het rijtje in de grammatica."),
        iv(T, "واحد، جوج، ___، ربعة", "één, twee, …, vier", ["تلاتة", "ستة", "تمنية"], "Tussen 2 en 4: *tlāta*.", x="تلاتة"),
        iv(T, "عشرة، تسعود، ___، سبعة", "tien, negen, …, zeven", ["تمنية", "خمسة", "ستة"], "Terugtellen: *tmənya*.", x="تمنية"),
        mk(T, "Hoeveel is «ربعة» + «جوج»?", ["ستة", "سبعة", "خمسة"], "4 + 2 = 6.", x="ستة"),
        mk(T, "Hoeveel is «عشرة» − «واحد»?", ["تسعود", "سبعة", "تمنية"], "10 − 1 = 9.", x="تسعود"),
    ]),
    ("Getal en ding", [
        mk(T, "Hoe zeg je \"vijf boeken\"?", ["خمسة د الكتوبة", "خمسة كتاب", "الكتوبة د خمسة"], "Van 3 tot 10: getal + «د» + lidwoord + meervoud.", x="كتوبة"),
        iv(T, "تلاتة ___ البنات", "drie meisjes", ["د", "ف", "من"], "Het lijmwoordje is «د».", x="بنات"),
        od(T, "Twee jongens en vier meisjes.", "جوج ولاد وربعة د البنات.", "Na *twee* meteen het meervoud, na *vier* «د» + lidwoord."),
        od(T, "Hoeveel kost het nieuwe boek?", "شحال الكتاب الجديد؟", "Geen werkwoord nodig."),
    ]),
    ("Vertalen", [
        an(T, "شحال الخبز؟ تلاتة د الدراهم.", "šḥāl l-xubz? tlāta d d-drāhəm.", ["{hoeveel/wat} kost het brood? {drie/3} dirham{/s}", "hoeveel is het brood? {drie/3} dirham{/s}"], "«شحال» is *hoeveel*.", x="شحال"),
        an(T, "ستة د الولاد هنا.", "sətta d l-wlād hna.", ["{er zijn/hier zijn} {zes/6} {jongens/kinderen}{/ hier}", "{zes/6} {jongens/kinderen} zijn hier"], "«ولاد» is het meervoud van «ولد».", x="ولاد"),
        na(T, "twee keer", ["جوج مرات", "جوج د المرات", "مرتين"], "*jūj mərrāt*.", x="مرة"),
        na(T, "Hoeveel?", "{شحال/بشحال}", "*šḥāl?* «بشحال» vraagt naar een prijs.", x="شحال"),
        na(T, "tien dirham", "عشرة {د الدراهم/دراهم/د الدرهم/دالدراهم}", "*ʿəšra d d-drāhəm*.", x="درهم"),
    ]),
    ("Zelf spreken", [spreek(T, "Zeg hardop je telefoonnummer cijfer voor cijfer (een verzonnen nummer mag). Tel daarna dingen in je kamer: één ding, twee dingen en vier dingen.",
        """النمرة: صفر، ستة، واحد، تلاتة، خمسة، تمنية. | n-nəmra: ṣifr, sətta, wāḥəd, tlāta, xəmsa, tmənya. | Het nummer: 0, 6, 1, 3, 5, 8.
باب واحد، جوج كتوبة، ربعة د الكتوبة. | bāb wāḥəd, jūj ktūba, rəbʿa d l-ktūba. | Eén deur, twee boeken, vier boeken.""",
        ["Ik zei alle cijfers zonder te spieken.", "Ik zei *jūj* voor twee.", "Ik gebruikte *d* en het lidwoord na drie of meer.", "Ik zette *wāḥəd* achter het woord."],
        "Neem elke dag één nummer dat je ziet, een huisnummer of kenteken, en lees het hardop voor.")]),
]
toets = [
    ko(T, "صفر | 0\nسبعة | 7\nتسعود | 9\nربعة | 4\nستة | 6"),
    mk(V, "Wat betekent «شحال»?", ["hoeveel", "wat", "nummer"], "«شحال» vraagt naar een aantal of prijs.", x="شحال"),
    mk(T, "Hoeveel is «تلاتة» + «خمسة»?", ["تمنية", "سبعة", "تسعود"], "3 + 5 = 8.", x="تمنية"),
    mk(T, "Hoe zeg je \"zeven meisjes\"?", ["سبعة د البنات", "سبعة بنت", "البنات سبعة د"], "Getal + «د» + lidwoord + meervoud.", x="بنات"),
    mk(T, "Hoe zeg je \"één boek\"?", ["كتاب واحد", "واحد د الكتوبة", "كتوبة واحد"], "*Eén* staat achter het woord.", x="واحد"),
    lu(T, "عشرة د الدراهم", "Welke prijs hoor je?", ["10 dirham", "7 dirham", "4 dirham"], "*ʿəšra* is tien."),
    lu(T, "ربعة، سبعة، واحد", "Welke cijfers hoor je?", ["4 7 1", "4 9 1", "7 4 1"], "*rəbʿa, səbʿa, wāḥəd*."),
    iv(T, "خمسة، ستة، ___، تمنية", "vijf, zes, …, acht", ["سبعة", "تسعود", "تلاتة"], "Tussen 6 en 8: *səbʿa*.", x="سبعة"),
    vv(T, "Schrijf het getal voluit:", [("3", "تلاتة", "tlāta"), ("6", "ستة", "sətta"), ("9", "تسعود", "təsʿūd")], "Kijk naar het rijtje."),
    od(T, "Vijf boeken en één pen.", "خمسة د الكتوبة وستيلو واحد.", "Na vijf «د» + lidwoord; *één* staat achteraan."),
    an(T, "شنو نمرة التيليفون؟", "šnu nəmrət t-tilifūn?", ["wat is het telefoonnummer?", "wat is het nummer van de telefoon?"], "Letterlijk *nummer-van de telefoon*.", x="نمرة"),
    na(T, "twee boeken", "جوج {كتوبة/د الكتوبة/كتب}", "*jūj ktūba*.", x="جوج"),
    na(T, "drie dirham", "تلاتة {د الدراهم/دراهم/دالدراهم}", "*tlāta d d-drāhəm*.", x="تلاتة"),
]
les(1, 1, "L09", "Getallen 0–10", "Tellen, prijzen en telefoonnummers", ["tellen van nul tot tien.", "mijn telefoonnummer geven en een nummer verstaan.", "zeggen hoeveel dingen er zijn en een kleine prijs vragen."], wd, gr, oef, toets)

# ───────────────────────────── L10 ─────────────────────────────
wd = woorden(1, 1, "L10", """
عندي | ʿəndi | ik heb | uitdrukking | Letterlijk: *bij mij*.
عندك | ʿəndək | jij hebt | uitdrukking | Voor een man en een vrouw.
عندو | ʿəndu | hij heeft | uitdrukking | | عنده
عندها | ʿəndha | zij heeft | uitdrukking
عندنا | ʿəndna | wij hebben | uitdrukking
عندكم | ʿəndkum | jullie hebben | uitdrukking
عندهم | ʿəndhum | zij hebben | uitdrukking
طوموبيل | ṭumubīl | auto | zelfstandig naamwoord | Vrouwelijk. Uit het Frans (*automobile*). | طوموبيلة
بيسكليت | bisklīt | fiets | zelfstandig naamwoord | Vrouwelijk. Je hoort ook «بيكالا» (*bikāla*). | بيكالا;بسكليت
فلوس | flūs | geld | zelfstandig naamwoord | Meervoud in het Darija.
وقت | wəqt | tijd | zelfstandig naamwoord | | وقيتة
خدمة | xədma | werk, baan | zelfstandig naamwoord | Familie van «خدام».
قط | qəṭṭ | kat | zelfstandig naamwoord | Je hoort ook «مش» (*məšš*). | مش
كلب | kəlb | hond | zelfstandig naamwoord
سؤال | suʾāl | vraag | zelfstandig naamwoord | | سوال
مشكل | muškil | probleem | zelfstandig naamwoord | | مشكلة
فكرة | fikra | idee | zelfstandig naamwoord
عام | ʿām | jaar | zelfstandig naamwoord | Meer jaren, bij 3 tot 10: «سنين» (*snīn*).
حفلة | ḥəfla | feestje | zelfstandig naamwoord
موعد | mawʿid | afspraak | zelfstandig naamwoord | Je hoort ook «رونديفو» (*rundivu*). | رونديفو;رانديفو
""")
gr = [
    gram("\"Bij mij\" betekent \"ik heb\"",
        vb("""عندي سؤال. | ʿəndi suʾāl. | Ik heb een vraag.
عندها خدمة جديدة. | ʿəndha xədma jdīda. | Zij heeft een nieuwe baan.
عندنا الوقت. | ʿəndna l-wəqt. | Wij hebben tijd."""),
        tekst("Het Darija heeft **geen werkwoord \"hebben\"**. Je zegt \"bij mij (is) een vraag\". Het woordje «عند» (*ʿənd*, bij) krijgt daarvoor een uitgang:"),
        tabel(["Wie?", "Darija", "Uitgang"], [
            ["ik heb", "عندي|ʿəndi", "-i"], ["jij hebt", "عندك|ʿəndək", "-ək"], ["hij heeft", "عندو|ʿəndu", "-u"], ["zij heeft", "عندها|ʿəndha", "-ha"],
            ["wij hebben", "عندنا|ʿəndna", "-na"], ["jullie hebben", "عندكم|ʿəndkum", "-kum"], ["zij hebben", "عندهم|ʿəndhum", "-hum"]], [1]),
        waarom("De eerste vier uitgangen ken je al: *smiyt-i, smiyt-ək, smiyt-u, smiyt-ha*. Het zijn precies dezelfde. Je leert er nu drie bij voor groepen, en dan is de rij compleet. Deze zeven uitgangen kun je achter bijna elk woord zetten."),
        letop("Denk niet in *ik* en *heb* als twee woorden. «أنا عندي سؤال» mag wel, maar «أنا» is alleen nadruk: *ík heb een vraag*.")),
    gram("Zeggen wíe iets heeft",
        vb("""كريم عندو طوموبيل. | Karīm ʿəndu ṭumubīl. | Karim heeft een auto.
سلمى ونادية عندهم موعد. | Salma u Nādya ʿəndhum mawʿid. | Salma en Nadia hebben een afspraak."""),
        tekst("Noem je de persoon bij naam, dan blijft de uitgang er **ook** bij staan: *Karim, bij hem een auto*. Naam en uitgang moeten kloppen: *Karīm → -u*, *Salma → -ha*, twee personen → *-hum*."),
        waarom("De uitgang is het enige dat zegt wie de bezitter is. Laat je hem weg, dan valt de zin uit elkaar. De naam vooraan is eigenlijk extra uitleg: *Karim, hij heeft…*"),
        letop("Vergelijk met les 2: *huwa ṣāḥbi, smiytu Yūsəf*. Ook daar wees de *-u* terug naar *hij*.")),
    gram("Vragen of iemand iets heeft, en hoe oud iemand is",
        vb("""واش عندك فكرة؟ | wāš ʿəndək fikra? | Heb je een idee?
شحال عندك د الفلوس؟ | šḥāl ʿəndək d l-flūs? | Hoeveel geld heb je?
البنت عندها سبع سنين. | l-bənt ʿəndha səbʿ snīn. | Het meisje is zeven jaar."""),
        tekst("Een vraag maak je met «واش» of met je stem. Ook je **leeftijd** zeg je met *hebben*: *zij heeft zeven jaren*. Vragen naar leeftijd doe je met «شحال ف عمرك؟» (*šḥāl f ʿəmrək?*)."),
        waarom("Leeftijd is in het Darija iets wat je **hebt**, net als in het Frans (*j'ai sept ans*). Wij zeggen *zij is zeven*; vertaal dus nooit woord voor woord."),
        letop("Bij jaren gebruik je de korte getallen: *tlət snīn* (3), *rbəʿ snīn* (4), *xəms snīn* (5), *sətt snīn* (6), *səbʿ snīn* (7). Herkennen is nu genoeg.")),
    gram("Gesprek: heb je tijd?",
        vb("""سلمى، واش عندك الوقت اليوم؟ | Salma, wāš ʿəndək l-wəqt l-yūm? | Salma, heb je vandaag tijd?
إييه، عندي شوية د الوقت. علاه؟ | iyyəh, ʿəndi šwiyya d l-wəqt. ʿlāh? | Ja, ik heb een beetje tijd. Hoezo?
عندنا حفلة ف الدار. | ʿəndna ḥəfla f d-dār. | We hebben een feestje thuis.
فكرة زوينة! شكون تما؟ | fikra zwīna! škūn təmma? | Leuk idee! Wie zijn er?
كريم وصحابو. عندهم طوموبيل. | Karīm u ṣḥābu. ʿəndhum ṭumubīl. | Karim en zijn vrienden. Zij hebben een auto."""),
        letop("«شوية د الوقت»: hier is het lijmwoordje «د» uit les 9 weer, nu na *een beetje*. En «علاه؟» (*ʿlāh?*) is een korte manier om *hoezo?* te vragen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "طوموبيل | auto\nبيسكليت | fiets\nقط | kat\nكلب | hond\nفلوس | geld"),
        ko(V, "سؤال | vraag\nمشكل | probleem\nفكرة | idee\nوقت | tijd\nموعد | afspraak"),
        lu(V, "حفلة", "Wat hoor je?", ["feestje", "werk", "idee"], "Je hoorde «حفلة» (*ḥəfla*)."),
        mk(V, "Welk woord is familie van «خدام»?", ["خدمة", "خبز", "كلب"], "*xəddām* (aan het werk) en *xədma* (werk) hebben dezelfde medeklinkers.", x="خدمة"),
    ]),
    ("De zeven vormen", [
        vv(E, "Geef de vorm van \"hebben\" (één persoon):", [("ik", "عندي", "ʿəndi"), ("jij", "عندك", "ʿəndək"), ("hij", "عندو", "ʿəndu"), ("zij", "عندها", "ʿəndha")], "Dezelfde uitgangen als bij *smiyti, smiytək…*"),
        vv(E, "Geef de vorm van \"hebben\" (groep):", [("wij", "عندنا", "ʿəndna"), ("jullie", "عندكم", "ʿəndkum"), ("zij", "عندهم", "ʿəndhum")], "*-na, -kum, -hum*."),
        iv(E, "كريم ___ كلب كبير.", "Karim heeft een grote hond.", ["عندو", "عندها", "عندي"], "Karim is een man: *-u*.", x="عندو"),
        iv(E, "سلمى ___ خدمة مزيانة.", "Salma heeft een goede baan.", ["عندها", "عندو", "عندهم"], "Salma: *-ha*.", x="عندها"),
        iv(E, "حنا ___ جوج بيسكليتات.", "Wij hebben twee fietsen.", ["عندنا", "عندكم", "عندهم"], "Bij «حنا» hoort *-na*.", x="عندنا"),
        lu(E, "عندهم مشكل", "Wat hoor je?", ["Zij hebben een probleem.", "Jullie hebben een probleem.", "Wij hebben een probleem."], "*-hum*: zij (meer personen)."),
    ]),
    ("Zinnen en vragen", [
        od(E, "Heb je een vraag?", "واش عندك سؤال؟", "«واش» + gewone zin."),
        od(E, "Mijn vriend heeft een nieuwe auto.", "صاحبي عندو طوموبيل جديدة.", "Persoon – *bij hem* – ding – hoe het is."),
        mk(E, "Wat betekent «الولد عندو خمس سنين»?", ["De jongen is vijf jaar.", "De jongen heeft vijf broers.", "De vijf jongens zijn hier."], "Leeftijd zeg je met *hebben*.", x="عام"),
        mk(E, "Hoe vraag je aan een groep of ze tijd hebben?", ["واش عندكم الوقت؟", "واش عندك الوقت؟", "واش عندهم الوقت؟"], "Tegen een groep: *-kum*.", x="عندكم"),
    ]),
    ("Vertalen", [
        an(E, "عندي موعد اليوم.", "ʿəndi mawʿid l-yūm.", ["ik heb {vandaag een afspraak/een afspraak vandaag}"], "*bij mij een afspraak*.", x="موعد"),
        an(E, "واش عندكم قط؟", "wāš ʿəndkum qəṭṭ?", ["hebben jullie een {kat/poes}?"], "*-kum* is *jullie*.", x="قط"),
        na(E, "Ik heb een idee.", "عندي فكرة", "*ʿəndi fikra*.", x="فكرة"),
        na(E, "Hij heeft geld.", "عندو {/ال}فلوس", "*ʿəndu l-flūs*. Zonder lidwoord mag ook.", x="فلوس"),
        na(E, "Wij hebben een klein huis.", "عندنا دار صغيرة", "*ʿəndna dār ṣġīra*. «دار» is vrouwelijk.", x="عندنا"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel hardop vier dingen die jij hebt en twee dingen die een vriend of vriendin heeft. Stel daarna twee vragen met *wāš ʿəndək*.",
        """عندي بيسكليت قديمة وتيليفون جديد. عندي خدمة وشوية د الوقت. | ʿəndi bisklīt qdīma u tilifūn jdīd. ʿəndi xədma u šwiyya d l-wəqt. | Ik heb een oude fiets en een nieuwe telefoon. Ik heb werk en een beetje tijd.
صاحبتي عندها قط. واش عندك كلب؟ | ṣāḥəbti ʿəndha qəṭṭ. wāš ʿəndək kəlb? | Mijn vriendin heeft een kat. Heb jij een hond?""",
        ["Ik noemde vier dingen met *ʿəndi*.", "Ik koos *ʿəndu* of *ʿəndha*, passend bij de ander.", "Ik zei bij twee dingen hoe ze zijn.", "Ik stelde twee vragen met *wāš ʿəndək*."],
        "Begin de ʿ van *ʿəndi* diep in je keel.")]),
]
toets = [
    ko(E, "عندي | ik heb\nعندو | hij heeft\nعندنا | wij hebben\nعندهم | zij hebben"),
    mk(V, "Wat betekent «وقت»?", ["tijd", "geld", "jaar"], "«عندي الوقت»: ik heb tijd.", x="وقت"),
    mk(E, "Wat betekent «عندي» letterlijk?", ["bij mij", "ik ben", "van mij af"], "Het Darija heeft geen werkwoord *hebben*.", x="عندي"),
    mk(E, "Nadia … een vraag. Welke vorm past?", ["عندها", "عندو", "عندك"], "Eén vrouw: *-ha*.", x="عندها"),
    mk(E, "Hoe zeg je \"Zij is zes jaar\"?", ["عندها ست سنين", "هي ست سنين", "عندي ست سنين"], "Leeftijd met *hebben*: *ʿəndha sətt snīn*.", x="عام"),
    lu(E, "عندنا حفلة", "Wat hoor je?", ["Wij hebben een feestje.", "Zij heeft een feestje.", "Jullie hebben een feestje."], "*-na* is *wij*."),
    lu(E, "واش عندك طوموبيل؟", "Wat hoor je?", ["Heb je een auto?", "Heeft hij een auto?", "Heb je een fiets?"], "*ʿəndək … ṭumubīl*."),
    iv(E, "الطلبة ___ سؤال.", "De studenten hebben een vraag.", ["عندهم", "عندكم", "عندو"], "Een groep over wie je praat: *-hum*.", x="عندهم"),
    vv(E, "Geef de vorm van \"hebben\":", [("jij", "عندك", "ʿəndək"), ("zij (één vrouw)", "عندها", "ʿəndha"), ("jullie", "عندكم", "ʿəndkum")], "*-ək, -ha, -kum*."),
    od(E, "Karim heeft een klein probleem.", "كريم عندو مشكل صغير.", "Naam – *bij hem* – ding – hoe het is."),
    an(E, "عندها خدمة ف الرباط.", "ʿəndha xədma f r-rbāṭ.", ["{zij/ze} heeft {werk/een baan} in rabat"], "*-ha* is *zij*.", x="خدمة"),
    na(E, "Ik heb een vraag.", "عندي سؤال", "*ʿəndi suʾāl*.", x="سؤال"),
    na(E, "Heb je tijd?", "{واش /}عندك {الوقت/وقت}", "*wāš ʿəndək l-wəqt?*", x="وقت"),
]
les(1, 1, "L10", "Hebben", "Zeggen wat je hebt", ["zeggen wat ik en anderen hebben.", "vragen of iemand iets heeft.", "een leeftijd herkennen."], wd, gr, oef, toets)

# ───────────────────────────── L11 ─────────────────────────────
wd = woorden(1, 1, "L11", """
با | bba | mijn vader | zelfstandig naamwoord | Kinderen zeggen «بابا» (*bāba*). | بابا;بّا
باك | bbāk | jouw vader | zelfstandig naamwoord | | بّاك
مي | mmi | mijn moeder | zelfstandig naamwoord | Je hoort ook «يما» (*yəmma*). | يما;مّي;أمي;ماما
مك | mmək | jouw moeder | zelfstandig naamwoord | | مّك;أمك;يماك
خويا | xūya | mijn broer | zelfstandig naamwoord | Ook vriendelijk tegen een onbekende man.
خوك | xūk | jouw broer | zelfstandig naamwoord
ختي | xti | mijn zus | zelfstandig naamwoord | Ook vriendelijk tegen een onbekende vrouw. | أختي
ختك | xtək | jouw zus | zelfstandig naamwoord | | أختك
خوتي | xūti | mijn broers en zussen | zelfstandig naamwoord
الواليدين | l-wālidīn | de ouders | zelfstandig naamwoord | | الوالدين
عائلة | ʿāʾila | familie | zelfstandig naamwoord | | عايلة
جدي | jəddi | mijn opa | zelfstandig naamwoord
جداتي | jəddāti | mijn oma | zelfstandig naamwoord | Veel families zeggen «حنا» of «لالة». | جدتي | Regionale variatie: jəddāti, jədda, ḥənna, mmi lalla. Welke vorm is in Casablanca/Rabat het gewoonst?
عمي | ʿəmmi | mijn oom (broer van je vader) | zelfstandig naamwoord
عمتي | ʿəmmti | mijn tante (zus van je vader) | zelfstandig naamwoord
خالي | xāli | mijn oom (broer van je moeder) | zelfstandig naamwoord
خالتي | xālti | mijn tante (zus van je moeder) | zelfstandig naamwoord
ولدي | wəldi | mijn zoon | zelfstandig naamwoord
بنتي | bənti | mijn dochter | zelfstandig naamwoord
ولادي | wlādi | mijn kinderen | zelfstandig naamwoord
راجلي | rājli | mijn man, echtgenoot | zelfstandig naamwoord
مراتي | mrāti | mijn vrouw, echtgenote | zelfstandig naamwoord
مزوج | mzəwwəj | getrouwd | bijvoeglijk naamwoord | Vrouw: «مزوجة» (*mzəwwja*).
عازب | ʿāzəb | ongetrouwd, vrijgezel | bijvoeglijk naamwoord | Vrouw: «عازبة» (*ʿāzba*).
دارنا | dārna | ons huis;bij ons thuis | zelfstandig naamwoord
""")
gr = [
    gram("Mijn, jouw, zijn: de uitgang aan de familie",
        vb("""هادي ختي. | hādi xti. | Dit is mijn zus.
واش هداك ولدك؟ | wāš hadāk wəldək? | Is dat jouw zoon?
بنتها ذكية بزاف. | bəntha dkiyya bəzzāf. | Haar dochter is heel slim."""),
        tekst("Bij familie plak je de uitgang van «عندي» direct aan het woord. Je hebt dus niets nieuws nodig:"),
        tabel(["", "dochter", "zus"], [
            ["mijn", "بنتي|bənti", "ختي|xti"], ["jouw", "بنتك|bəntək", "ختك|xtək"], ["zijn", "بنتو|bəntu", "ختو|xtu"], ["haar", "بنتها|bəntha", "ختها|xətha"],
            ["ons / onze", "بنتنا|bəntna", "ختنا|xətna"], ["jullie", "بنتكم|bəntkum", "ختكم|xətkum"], ["hun", "بنتهم|bənthum", "ختهم|xəthum"]], [1, 2]),
        waarom("Familie, je huis en je naam horen zo dicht bij je dat ze de uitgang aan het lijf dragen. Voor andere dingen (*mijn auto, mijn telefoon*) gebruikt het Darija meestal een los woord. Dat leer je in les 13."),
        letop("Er komt **geen lidwoord** bij: «ختي» is al *mijn zus*. «الختي» bestaat niet.")),
    gram("Vader en broer: de lange klinker",
        vb("""با أستاذ وخويا طالب. | bba ustād u xūya ṭālib. | Mijn vader is leraar en mijn broer is student.
باك هنا؟ | bbāk hna? | Is je vader hier?
خوها مزوج. | xūha mzəwwəj. | Haar broer is getrouwd."""),
        tekst("*Vader* en *broer* zijn kort en eindigen op een klinker. Daardoor zien de uitgangen er een beetje anders uit:"),
        tabel(["", "vader", "broer"], [
            ["mijn", "با|bba", "خويا|xūya"], ["jouw", "باك|bbāk", "خوك|xūk"], ["zijn", "باه|bbāh", "خوه|xūh"], ["haar", "باها|bbāha", "خوها|xūha"], ["ons / onze", "بانا|bbāna", "خونا|xūna"]], [1, 2]),
        waarom("Twee klinkers achter elkaar zijn lastig uit te spreken. Na *xū-* zou *-i* botsen, dus er schuift een *y* tussen: *xūya*. En *-ək* verliest zijn ə: *xū + ək → xūk*. Bij \"mijn vader\" is er zelfs helemaal geen uitgang."),
        letop("«خويا» en «ختي» hoor je de hele dag op straat, ook tussen onbekenden. Het is een warme manier om iemand aan te spreken: «شكرا خويا».")),
    gram("Je familie voorstellen",
        vb("""عندي جوج خوت وخت وحدة. | ʿəndi jūj xūt u xt wəḥda. | Ik heb twee broers en één zus.
عمي ساكن ف طنجة وخالتي ف فاس. | ʿəmmi sākən f ṭanja u xālti f fās. | Mijn oom woont in Tanger en mijn tante in Fes.
دارنا صغيرة. | dārna ṣġīra. | Ons huis is klein."""),
        tekst("*Oom* en *tante* bestaan niet als één woord. Je zegt of het familie van je **vader** is («عمي», «عمتي») of van je **moeder** («خالي», «خالتي»)."),
        waarom("In een grote familie is het handig om meteen te horen aan welke kant iemand hoort. Een ezelsbruggetje: *xāli* en *xālti* horen bij mama; de *ʿ* van *ʿəmmi* bij papa."),
        letop("«عمي» en «خالتي» zeg je ook beleefd tegen oudere mensen die geen familie zijn.")),
    gram("Gesprek: een familiefoto",
        vb("""شكون هادو؟ | škūn hādu? | Wie zijn dit?
هادي عائلتي. هادا با وهادي مي. | hādi ʿāʾilti. hāda bba u hādi mmi. | Dit is mijn familie. Dit is mijn vader en dit is mijn moeder.
وهديك ختك؟ | u hadīk xtək? | En is dat je zus?
لا، هديك خالتي. ختي ماشي هنا. | la, hadīk xālti. xti māši hna. | Nee, dat is mijn tante. Mijn zus is er niet bij.
واش خوك مزوج؟ | wāš xūk mzəwwəj? | Is je broer getrouwd?
إييه، وعندو بنت صغيرة. | iyyəh, u ʿəndu bənt ṣġīra. | Ja, en hij heeft een dochtertje."""),
        letop("«ماشي» betekent *niet*. Daar gaat de volgende les over.")),
]
oef = [
    ("Woorden herkennen", [
        ko(K, "با | mijn vader\nمي | mijn moeder\nخويا | mijn broer\nختي | mijn zus\nجدي | mijn opa"),
        ko(K, "ولدي | mijn zoon\nبنتي | mijn dochter\nراجلي | mijn man\nمراتي | mijn vrouw\nولادي | mijn kinderen"),
        mk(K, "Wie is «خالتي»?", ["de zus van je moeder", "de zus van je vader", "de moeder van je vader"], "*xāli* en *xālti* horen bij je moeder.", x="خالتي"),
        mk(K, "Wie is «عمي»?", ["de broer van je vader", "de broer van je moeder", "je eigen broer"], "*ʿəmmi* hoort bij je vader.", x="عمي"),
        lu(K, "خوتي", "Wat hoor je?", ["mijn broers en zussen", "mijn broer", "mijn zus"], "Je hoorde «خوتي» (*xūti*)."),
    ]),
    ("De juiste uitgang", [
        vv(K, "Vul in met \"dochter\":", [("mijn", "بنتي", "bənti"), ("jouw", "بنتك", "bəntək"), ("zijn", "بنتو", "bəntu"), ("haar", "بنتها", "bəntha")], "Dezelfde uitgangen als bij *ʿəndi*."),
        vv(K, "Vul in met \"broer\":", [("mijn", "خويا", "xūya"), ("jouw", "خوك", "xūk"), ("haar", "خوها", "xūha")], "Na de lange *ū* verandert de uitgang een beetje."),
        iv(K, "واش ___ هنا؟", "Is je vader hier?", ["باك", "با", "باها"], "*Jouw* vader: *-k*.", x="باك"),
        iv(K, "كريم و___ ساكنين ف كازا.", "Karim en zijn zus wonen in Casablanca.", ["ختو", "ختها", "ختي"], "*Zijn* zus: *-u*."),
        mk(K, "Welke vorm bestaat **niet**?", ["الختي", "ختي", "ختك"], "Met een uitgang komt er geen lidwoord bij.", x="ختي"),
    ]),
    ("Zinnen bouwen", [
        od(K, "Mijn broer is getrouwd en heeft een zoon.", "خويا مزوج وعندو ولد.", "Eerst hoe hij is, dan wat hij heeft."),
        od(K, "Dit is mijn moeder en dat is mijn tante.", "هادي مي وهديك خالتي.", "*hādi* dichtbij, *hadīk* verder weg.", ["وهديك خالتي. هادي مي"]),
        iv(K, "جدي وجداتي ___ ف دارنا.", "Mijn opa en oma wonen bij ons thuis.", ["ساكنين", "ساكن", "ساكنة"], "Twee personen: *-īn*.", x="دارنا"),
        lu(K, "بنتها طبيبة", "Wat hoor je?", ["Haar dochter is dokter.", "Mijn dochter is dokter.", "Zijn dochter is dokter."], "*-ha* is *haar*."),
    ]),
    ("Vertalen", [
        an(K, "ختي عازبة وخدامة ف هولندا.", "xti ʿāzba u xəddāma f hulanda.", ["mijn {zus/zusje} is {ongetrouwd/vrijgezel/niet getrouwd} en {ze /}werkt in nederland"], "*ʿāzba* en *xəddāma*: allebei vrouwelijk.", x="عازب"),
        an(K, "واش هادو ولادك؟", "wāš hādu wlādək?", ["zijn {dit/deze/dat} {jouw/je} kinderen?"], "*-ək* is *jouw*.", x="ولادي"),
        na(K, "Mijn vader is leraar.", "{با/بابا/بّا} {هو /}أستاذ", "*bba ustād*.", x="با"),
        na(K, "Dit is mijn broer.", "{هادا/هدا} خويا", "*hāda xūya*.", x="خويا"),
        na(K, "Ons huis is groot.", "دارنا كبيرة", "*dārna kbīra*. «دار» is vrouwelijk.", x="دارنا"),
    ]),
    ("Zelf spreken", [spreek(K, "Pak een familiefoto (of denk aan je familie) en stel hardop minstens vier mensen voor: wie het is, waar die persoon woont en hoe hij of zij is.",
        """هادي مي. هي ظريفة بزاف. | hādi mmi. hiya ḍrīfa bəzzāf. | Dit is mijn moeder. Ze is heel lief.
هداك خويا، سميتو سامي. ساكن ف بلجيكا وعندو جوج ولاد. | hadāk xūya, smiytu Sāmi. sākən f bəljīka u ʿəndu jūj wlād. | Dat is mijn broer, hij heet Sami. Hij woont in België en heeft twee kinderen.""",
        ["Ik stelde vier mensen voor.", "Ik plakte de uitgang aan het familiewoord, zonder lidwoord.", "Ik vertelde waar minstens twee mensen wonen.", "Ik gebruikte *ʿəndu* of *ʿəndha*.", "Bij vrouwen gebruikte ik *-a*."],
        "Heb je Marokkaanse familie? Vraag hoe zij hun oma noemen; dat verschilt per streek.")]),
]
toets = [
    ko(K, "الواليدين | de ouders\nعمتي | mijn tante (kant van vader)\nمزوج | getrouwd\nعائلة | familie"),
    mk(K, "Wat betekent «مك»?", ["jouw moeder", "mijn moeder", "haar moeder"], "*-ək* is *jouw*.", x="مك"),
    mk(K, "Hoe zeg je \"mijn broer\"?", ["خويا", "خوك", "خوتي"], "«خوتي» zijn al je broers en zussen.", x="خويا"),
    mk(K, "Je wilt het over de broer van je **moeder** hebben. Welk woord kies je?", ["خالي", "عمي", "جدي"], "*xāli* hoort bij je moeder.", x="خالي"),
    mk(K, "Wat betekent «دارهم»?", ["hun huis", "ons huis", "jullie huis"], "*-hum* is *hun*.", x="دارنا"),
    lu(K, "ولدي عندو تمن سنين", "Wat hoor je?", ["Mijn zoon is acht jaar.", "Mijn dochter is acht jaar.", "Mijn zoon is drie jaar."], "*wəldi*: mijn zoon; *tmən snīn*: acht jaar."),
    lu(K, "هديك مراتي", "Wat hoor je?", ["Dat is mijn vrouw.", "Dit is mijn moeder.", "Dat is mijn zus."], "Je hoorde *mrāti*."),
    iv(K, "سلمى و___ ف الدار.", "Salma en haar vader zijn thuis.", ["باها", "باك", "با"], "*Haar* vader: *bbāha*."),
    vv(K, "Vul in met \"zus\":", [("mijn", "ختي", "xti"), ("jouw", "ختك", "xtək"), ("zijn", "ختو", "xtu")], "*-i, -ək, -u*."),
    od(K, "Mijn ouders wonen in Marokko.", "الواليدين ساكنين ف المغرب.", "Bij «الواليدين» is *mijn* vanzelf duidelijk."),
    an(K, "خويا ماشي هنا، هو ف دارنا.", "xūya māši hna, huwa f dārna.", ["mijn {broer/broertje} is {niet hier/hier niet}{,/} hij is {thuis/in ons huis/bij ons thuis}"], "«دارنا» is *ons huis* of *bij ons thuis*.", x="خويا"),
    na(K, "Dit is mijn moeder.", "هادي {مي/يما/أمي/ماما}", "*hādi mmi*.", x="مي"),
    na(K, "Is je zus getrouwd?", "{واش /}{ختك/أختك} مزوجة", "*wāš xtək mzəwwja?*", x="مزوج"),
]
les(1, 1, "L11", "Familie", "Mijn familie voorstellen", ["mijn familie voorstellen.", "*mijn*, *jouw*, *zijn* en *haar* aan een familiewoord plakken.", "vragen stellen over iemands familie."], wd, gr, oef, toets)

# ───────────────────────────── L12 ─────────────────────────────
wd = woorden(1, 1, "L12", """
ماشي | māši | niet;geen | partikel | Vóór het woord dat je ontkent. | مشي
ما عنديش | ma ʿəndīš | ik heb geen;ik heb niet | uitdrukking | | ماعنديش;معنديش
مريض | mrīḍ | ziek | bijvoeglijk naamwoord | Vrouw: «مريضة» (*mrīḍa*).
مقلق | mqəlləq | bezorgd, van streek | bijvoeglijk naamwoord | Vrouw: «مقلقة» (*mqəllqa*).
معصب | mʿəṣṣəb | boos, geïrriteerd | bijvoeglijk naamwoord | Vrouw: «معصبة» (*mʿəṣṣba*).
خايف | xāyəf | bang | bijvoeglijk naamwoord | Vrouw: «خايفة» (*xāyfa*).
مرتاح | mərtāḥ | ontspannen, op je gemak | bijvoeglijk naamwoord | Vrouw: «مرتاحة» (*mərtāḥa*).
فيا الجوع | fiyya j-jūʿ | ik heb honger | uitdrukking | Letterlijk: *in mij de honger*.
فيا العطش | fiyya l-ʿəṭš | ik heb dorst | uitdrukking
فيا النعاس | fiyya n-nʿās | ik heb slaap | uitdrukking
فيا البرد | fiyya l-bərd | ik heb het koud | uitdrukking
مالك؟ | mālək? | wat is er met je? | uitdrukking | Voor een man en een vrouw.
والو | wālu | niets | voornaamwoord
كلشي | kulši | alles | voornaamwoord | | كل شي
غير | ġīr | alleen maar;gewoon | bijwoord
باقي | bāqi | nog, nog steeds | bijwoord | Vrouw: «باقية» (*bāqya*). | باقا
وحدي | wəḥdi | alleen, in mijn eentje | uitdrukking | Met uitgang: «وحدك» (*wəḥdək*), jij alleen. | بوحدي
ماشي مشكل | māši muškil | geen probleem | uitdrukking | | ماشي موشكيل;ماشي مشكلة
الله يشافيك | ḷḷāh yšāfīk | beterschap | uitdrukking | Letterlijk: *moge God je genezen*.
بصح | b-ṣəḥḥ | echt (waar) | bijwoord | | بالصح;بصاح
""")
gr = [
    gram("Niet: māši",
        vb("""أنا ماشي مريض. | āna māši mrīḍ. | Ik ben niet ziek.
هي ماشي أستاذة. | hiya māši ustāda. | Zij is geen lerares.
هادا ماشي مشكل. | hāda māši muškil. | Dit is geen probleem."""),
        tekst("Een zin zonder werkwoord ontken je met «ماشي» (*māši*). Je zet het vlak vóór het woord dat **niet** klopt:"),
        tabel(["Gewone zin", "Met māši", "Nederlands"], [
            ["هو هنا|huwa hna", "هو ماشي هنا|huwa māši hna", "Hij is niet hier."], ["أنا من فاس|āna mən fās", "أنا ماشي من فاس|āna māši mən fās", "Ik kom niet uit Fes."], ["الدار كبيرة|d-dār kbīra", "الدار ماشي كبيرة|d-dār māši kbīra", "Het huis is niet groot."]], [0, 1]),
        waarom("«ماشي» verandert nooit: niet voor een vrouw, niet voor een groep. Het zegt simpelweg *niet dit*. Daarom kan het ook los: «ماشي أنا!» is *ik niet!* of *ik was het niet!*"),
        letop("*Niet* en *geen* zijn in het Darija hetzelfde woord: «ماشي مريض» (niet ziek), «ماشي أستاذة» (geen lerares).")),
    gram("Niet hebben: ma … š",
        vb("""ما عنديش الوقت. | ma ʿəndīš l-wəqt. | Ik heb geen tijd.
كريم ما عندوش طوموبيل. | Karīm ma ʿəndūš ṭumubīl. | Karim heeft geen auto.
واش ما عندكش سؤال؟ | wāš ma ʿəndəkš suʾāl? | Heb je geen vraag?"""),
        tekst("Bij «عندي» gebruik je geen «ماشي». Je pakt het woord in: **«ما»** ervoor en **«ش»** erachter vast."),
        tabel(["Wel", "Niet", "Nederlands"], [
            ["عندي|ʿəndi", "ما عنديش|ma ʿəndīš", "ik heb geen"], ["عندك|ʿəndək", "ما عندكش|ma ʿəndəkš", "jij hebt geen"], ["عندو|ʿəndu", "ما عندوش|ma ʿəndūš", "hij heeft geen"], ["عندها|ʿəndha", "ما عندهاش|ma ʿəndhāš", "zij heeft geen"],
            ["عندنا|ʿəndna", "ما عندناش|ma ʿəndnāš", "wij hebben geen"], ["عندكم|ʿəndkum", "ما عندكمش|ma ʿəndkumš", "jullie hebben geen"], ["عندهم|ʿəndhum", "ما عندهمش|ma ʿəndhumš", "zij hebben geen"]], [0, 1]),
        waarom("Die twee helften werken als een sandwich, net als het Franse *ne … pas*. De «ش» komt van «شي» (*ši*, iets): je zegt eigenlijk *ik heb niet iéts*. In periode 2 pak je alle werkwoorden op precies dezelfde manier in."),
        letop("Hoor je hoe de klinker vóór de *-š* lang wordt? *ʿəndi* wordt *ʿəndīš*, *ʿəndu* wordt *ʿəndūš*. De klemtoon schuift naar achteren.")),
    gram("Honger zit in je",
        vb("""فيا الجوع. | fiyya j-jūʿ. | Ik heb honger.
واش فيك النعاس؟ | wāš fīk n-nʿās? | Heb je slaap?
مالك؟ والو، غير عيان. | mālək? wālu, ġīr ʿəyyān. | Wat is er? Niets, alleen maar moe."""),
        tekst("Honger, dorst, slaap en kou **zitten in je**: «فيا» (*fiyya*) is *in mij*. Ook hier komen de uitgangen terug: *fiyya* (in mij), *fīk* (in jou), *fīh* (in hem), *fīha* (in haar), *fīna* (in ons), *fīkum*, *fīhum*."),
        waarom("Je hebt nu drie manieren om over jezelf te praten, en ze zijn logisch verdeeld. Wat je **bent**: *āna ʿəyyān*. Wat je **bij je hebt**: *ʿəndi flūs*. Wat **in je zit**: *fiyya j-jūʿ*."),
        letop("«أنا بارد» betekent dus niet *ik heb het koud*, maar *ik ben een kille, sloffe persoon*. Zeg «فيا البرد».")),
    gram("Gesprek: wat is er met je?",
        vb("""مالك؟ واش نتي مريضة؟ | mālək? wāš nti mrīḍa? | Wat is er? Ben je ziek?
لا، ماشي مريضة. غير عيانة شوية. | la, māši mrīḍa. ġīr ʿəyyāna šwiyya. | Nee, niet ziek. Alleen een beetje moe.
واش فيك الجوع؟ | wāš fīk j-jūʿ? | Heb je honger?
إييه، ولكن ما عندناش الخبز. | iyyəh, walākin ma ʿəndnāš l-xubz. | Ja, maar we hebben geen brood.
ماشي مشكل، الحانوت هنا. | māši muškil, l-ḥānūt hna. | Geen probleem, het winkeltje is hier vlakbij."""),
        letop("«ماشي مشكل» is de meest bruikbare zin van deze les. Je hoort hem overal.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "مريض | ziek\nمعصب | boos\nخايف | bang\nمرتاح | ontspannen\nمقلق | bezorgd"),
        ko(S, "فيا الجوع | ik heb honger\nفيا العطش | ik heb dorst\nفيا النعاس | ik heb slaap\nفيا البرد | ik heb het koud"),
        mk(V, "Iemand is ziek. Wat zeg je?", ["الله يشافيك", "ماشي مشكل", "بلا جميل"], "Je wenst *beterschap*.", x="الله يشافيك"),
        lu(V, "كلشي", "Wat hoor je?", ["alles", "niets", "alleen maar"], "Je hoorde «كلشي» (*kulši*)."),
        lu(V, "مالك؟", "Wat hoor je?", ["Wat is er met je?", "Hoe heet je?", "Wat heb je bij je?"], "Je hoorde «مالك؟» (*mālək?*)."),
    ]),
    ("māši of ma…š?", [
        mk(O, "Hoe zeg je \"Ik ben niet moe\" (man)?", ["أنا ماشي عيان", "أنا ما عيانش عندي", "ما عنديش عيان"], "Een zin zonder werkwoord: «ماشي».", x="ماشي"),
        mk(O, "Hoe zeg je \"Ik heb geen geld\"?", ["ما عنديش الفلوس", "ماشي عندي الفلوس", "أنا ماشي فلوس"], "Bij «عندي»: *ma … š*.", x="ما عنديش"),
        iv(O, "سلمى ___ هنا، هي ف الدار.", "Salma is niet hier, ze is thuis.", ["ماشي", "ما عندهاش", "والو"], "Een zin zonder werkwoord: «ماشي».", x="ماشي"),
        vv(O, "Maak ontkennend:", [("عندي", "ما عنديش", "ma ʿəndīš"), ("عندك", "ما عندكش", "ma ʿəndəkš"), ("عندو", "ما عندوش", "ma ʿəndūš"), ("عندنا", "ما عندناش", "ma ʿəndnāš")], "«ما» ervoor, «ش» erachter vast."),
        iv(O, "هوما ___ طوموبيل.", "Zij hebben geen auto.", ["ما عندهمش", "ما عندناش", "ماشي"], "Bij «هوما» hoort *-hum*.", x="ما عنديش"),
    ]),
    ("Hoe voel je je?", [
        mk(S, "Het is laat en je gaapt. Wat zeg je?", ["فيا النعاس", "فيا العطش", "أنا معصب"], "*n-nʿās* is slaap.", x="فيا النعاس"),
        iv(S, "واش ___ الجوع؟ إييه، فيا الجوع.", "Heb je honger? Ja, ik heb honger.", ["فيك", "فيا", "عندك"], "*In jou*: «فيك».", x="فيا الجوع"),
        lu(S, "هي مقلقة شوية", "Wat hoor je?", ["Zij is een beetje bezorgd.", "Zij is heel boos.", "Hij is een beetje bezorgd."], "*mqəllqa* is vrouwelijk, *šwiyya* een beetje."),
        od(S, "Wat is er? Niets, alleen maar moe.", "مالك؟ والو، غير عيان.", "«غير» staat vóór *moe*."),
        od(O, "Mijn broer is niet ziek, hij heeft slaap.", "خويا ماشي مريض، فيه النعاس.", "*niet zijn* met «ماشي», slaap zit *in hem*: «فيه».", ["فيه النعاس. خويا ماشي مريض،"]),
    ]),
    ("Vertalen", [
        an(O, "ما عندناش الوقت دابا.", "ma ʿəndnāš l-wəqt dāba.", ["{wij/we} hebben {nu geen tijd/geen tijd nu}"], "*-na* is *wij*.", x="ما عنديش"),
        an(O, "هداك ماشي خويا.", "hadāk māši xūya.", ["{dat/die} is {niet mijn broer/mijn broer niet}"], "«ماشي» vóór wat niet klopt.", x="ماشي"),
        na(O, "Geen probleem.", "ماشي {مشكل/مشكلة/موشكيل}", "*māši muškil*.", x="ماشي مشكل"),
        na(S, "Ik heb dorst.", "{فيا/فيّا} العطش", "*fiyya l-ʿəṭš*.", x="فيا العطش"),
        na(O, "Zij is niet boos.", "هي ماشي معصبة", "*hiya māši mʿəṣṣba*.", x="معصب"),
    ]),
    ("Zelf spreken", [spreek(S, "Vertel hardop hoe je je nu voelt. Noem twee dingen die je wél bent of voelt, twee dingen die je níet bent en één ding dat je niet hebt.",
        """أنا عيانة شوية وفيا الجوع. ماشي مريضة وماشي معصبة. | āna ʿəyyāna šwiyya u fiyya j-jūʿ. māši mrīḍa u māši mʿəṣṣba. | Ik ben een beetje moe en ik heb honger. Ik ben niet ziek en niet boos.
ما عنديش بزاف د الوقت اليوم. | ma ʿəndīš bəzzāf d l-wəqt l-yūm. | Ik heb vandaag niet veel tijd.""",
        ["Ik noemde twee gevoelens.", "Ik gebruikte *māši* twee keer.", "Ik gebruikte *ma ʿəndīš* één keer.", "Ik gebruikte *fiyya* voor honger, dorst, slaap of kou.", "Ik koos de vorm die bij mij past (man of vrouw)."],
        "Doe dit een week lang elke avond, dan zit het erin.")]),
]
toets = [
    ko(V, "والو | niets\nغير | alleen maar\nوحدي | in mijn eentje\nباقي | nog steeds\nبصح | echt waar"),
    mk(V, "Wat betekent «مرتاح»?", ["ontspannen", "bang", "ziek"], "*mərtāḥ*: op je gemak.", x="مرتاح"),
    mk(O, "Welke zin betekent \"Hij is geen dokter\"?", ["هو ماشي طبيب", "هو ما عندوش طبيب", "هو والو طبيب"], "«ماشي» is *niet* én *geen*.", x="ماشي"),
    mk(O, "Wat betekent «ما عندهاش خدمة»?", ["Zij heeft geen werk.", "Hij heeft geen werk.", "Zij is niet aan het werk."], "*-ha* is *zij*.", x="ما عنديش"),
    mk(S, "Hoe zeg je \"Ik heb het koud\"?", ["فيا البرد", "أنا بارد", "عندي بارد"], "De kou zit *in* je.", x="فيا البرد"),
    lu(O, "أنا ماشي من هنا", "Wat hoor je?", ["Ik kom hier niet vandaan.", "Ik kom hiervandaan.", "Ik ben niet hier."], "*māši mən hna*: niet van hier."),
    lu(S, "فيا العطش", "Wat hoor je?", ["Ik heb dorst.", "Ik heb honger.", "Ik heb slaap."], "Je hoorde *l-ʿəṭš*."),
    iv(O, "المدينة ___ كبيرة، ولكن زوينة.", "De stad is niet groot, maar mooi.", ["ماشي", "ما عندهاش", "غير"], "Een zin zonder werkwoord.", x="ماشي"),
    vv(O, "Maak ontkennend:", [("عندي", "ما عنديش", "ma ʿəndīš"), ("عندها", "ما عندهاش", "ma ʿəndhāš"), ("عندهم", "ما عندهمش", "ma ʿəndhumš")], "«ما» … «ش»."),
    od(O, "Karim heeft geen auto, maar hij heeft een fiets.", "كريم ما عندوش طوموبيل، ولكن عندو بيسكليت.", "Eerst *niet hebben*, dan «ولكن», dan *wel hebben*."),
    an(S, "مالك؟ واش نتا خايف؟", "mālək? wāš nta xāyəf?", ["wat is er{/ met je/ aan de hand}? ben {je/jij} bang?", "wat heb je? ben {je/jij} bang?"], "«مالك» vraagt wat er scheelt.", x="خايف"),
    na(O, "Ik heb geen tijd.", "{ما عندي/ماعندي}ش {الوقت/وقت}", "*ma ʿəndīš l-wəqt*.", x="ما عنديش"),
    na(O, "Hij is niet ziek.", "هو ماشي مريض", "*huwa māši mrīḍ*.", x="مريض"),
]
les(1, 1, "L12", "Hoe voel je je?", "Gevoelens en \"niet\"", ["zeggen hoe ik me voel en ernaar vragen.", "een zin ontkennen met *māši*.", "zeggen wat ik niet heb met *ma ʿəndīš*."], wd, gr, oef, toets)

# ───────────────────────────── H03 ─────────────────────────────
gr = [
    gram("Overzicht: zeven uitgangen, vier toepassingen",
        tabel(["", "naam", "hebben", "in (gevoel)"], [
            ["ik", "سميتي|smiyti", "عندي|ʿəndi", "فيا|fiyya"], ["jij", "سميتك|smiytək", "عندك|ʿəndək", "فيك|fīk"], ["hij", "سميتو|smiytu", "عندو|ʿəndu", "فيه|fīh"], ["zij", "سميتها|smiytha", "عندها|ʿəndha", "فيها|fīha"],
            ["wij", "سميتنا|smiytna", "عندنا|ʿəndna", "فينا|fīna"], ["jullie", "سميتكم|smiytkum", "عندكم|ʿəndkum", "فيكم|fīkum"], ["zij", "سميتهم|smiythum", "عندهم|ʿəndhum", "فيهم|fīhum"]], [1, 2, 3]),
        waarom("De vierde toepassing is je familie: *xti, xtək, xtu, xətha…* Eén rijtje uitgangen geeft je dus naam, bezit, familie én gevoel. Ken je dit rijtje uit je hoofd, dan heb je de helft van periode 1 in handen.")),
    gram("Overzicht: niet en wel",
        tabel(["Je wilt…", "Wel", "Niet"], [
            ["zeggen wat iemand is", "هو طبيب|huwa ṭbīb", "هو ماشي طبيب|huwa māši ṭbīb"], ["zeggen waar iemand is", "هي هنا|hiya hna", "هي ماشي هنا|hiya māši hna"], ["zeggen wat je hebt", "عندي الوقت|ʿəndi l-wəqt", "ما عنديش الوقت|ma ʿəndīš l-wəqt"]], [1, 2]),
        letop("Staat er een uitgang van *hebben*, dan *ma … š*. In alle andere zinnen die je nu kent: *māši*.")),
    gram("Een volledig gesprek",
        vb("""السلام عليكم. واش هادي دار نادية؟ | s-salāmu ʿlīkum. wāš hādi dār Nādya? | Goedendag. Is dit het huis van Nadia?
إييه، أنا ختها. نادية ماشي هنا دابا. | iyyəh, āna xətha. Nādya māši hna dāba. | Ja, ik ben haar zus. Nadia is er nu niet.
أنا صاحبها من هولندا. سميتي توم. | āna ṣāḥəbha mən hulanda. smiyti Tom. | Ik ben haar vriend uit Nederland. Ik heet Tom.
مرحبا توم! واش عندك نمرة التيليفون؟ | mərḥba Tom! wāš ʿəndək nəmrət t-tilifūn? | Welkom Tom! Heb je een telefoonnummer?
إييه: صفر، ستة، جوج، ربعة، تمنية… | iyyəh: ṣifr, sətta, jūj, rəbʿa, tmənya… | Ja: 0, 6, 2, 4, 8…
مزيان. واش فيك العطش؟ عندنا أتاي سخون. | məzyān. wāš fīk l-ʿəṭš? ʿəndna atāy sxūn. | Mooi. Heb je dorst? We hebben warme thee.
شكرا بزاف، نتي ظريفة! | šukran bəzzāf, nti ḍrīfa! | Heel erg bedankt, je bent aardig!""")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "صاحبتي | mijn vriendin\nمدينة | stad\nساروت | sleutel\nفلوس | geld\nخالي | mijn oom (kant van moeder)"),
        ko(V, "رخيص | goedkoop\nمشغول | druk, bezet\nمريض | ziek\nواجد | klaar\nقديم | oud (over dingen)"),
        ko(T, "تلاتة | 3\nسبعة | 7\nجوج | 2\nتسعود | 9\nخمسة | 5"),
        lu(V, "الله يشافيك", "Wat hoor je?", ["beterschap", "graag gedaan", "aangenaam"], "Je hoorde *ḷḷāh yšāfīk*."),
    ]),
    ("De juiste vorm", [
        vv(E, "Geef de vorm van \"hebben\":", [("ik", "عندي", "ʿəndi"), ("zij (één vrouw)", "عندها", "ʿəndha"), ("wij", "عندنا", "ʿəndna"), ("zij (groep)", "عندهم", "ʿəndhum")], "*-i, -ha, -na, -hum*."),
        vv(K, "Vul in met \"zoon\":", [("mijn", "ولدي", "wəldi"), ("jouw", "ولدك", "wəldək"), ("zijn", "ولدو", "wəldu")], "Dezelfde uitgangen."),
        iv(B, "الطوموبيل الجديدة ___.", "De nieuwe auto is duur.", ["غالية", "غالي", "الغالية"], "«طوموبيل» is vrouwelijk; zonder tweede lidwoord wordt het een zin.", x="غالي"),
        iv(M, "ولادي ___ ف المدرسة.", "Mijn kinderen voelen zich op hun gemak op school.", ["مرتاحين", "مرتاح", "مرتاحة"], "Een groep: *-īn*. *mərtāḥīn*: op hun gemak.", x="مرتاح"),
        iv(W, "___ عمتي وهادا راجلها.", "Dit is mijn tante en dit is haar man.", ["هادي", "هادا", "هادو"], "Een vrouw: «هادي».", x="هادي"),
    ]),
    ("Niet en wel", [
        mk(O, "Welke ontkenning past bij «عندك سؤال»?", ["ما عندكش سؤال", "ماشي عندك سؤال", "عندك ماشي سؤال"], "Bij *hebben*: *ma … š*.", x="ما عنديش"),
        iv(O, "أنا ___ هولندي، أنا بلجيكي.", "Ik ben geen Nederlander, ik ben Belg.", ["ماشي", "ما عنديش", "واش"], "Geen *hebben*, dus «ماشي».", x="ماشي"),
        od(O, "Zij is niet bang, ze is alleen maar moe.", "هي ماشي خايفة، غير عيانة.", "«ماشي» vóór *bang*, «غير» vóór *moe*."),
        lu(O, "ما عندوش خوت", "Wat hoor je?", ["Hij heeft geen broers en zussen.", "Zij heeft geen broers en zussen.", "Ik heb geen broers en zussen."], "*ʿəndūš*: hij."),
    ]),
    ("Vertalen", [
        an(D, "صاحبي عندو جوج بنات.", "ṣāḥbi ʿəndu jūj bnāt.", ["mijn vriend heeft {twee/2} {dochters/meisjes}"], "«بنات» zijn meisjes of dochters.", x="بنات"),
        an(O, "الكتاب ماشي هنا، هو ف القسم.", "l-ktāb māši hna, huwa f l-qism.", ["het boek is {niet hier/hier niet}{,/} het {is/ligt} in {de klas/het klaslokaal/het lokaal}"], "«هو» wijst hier terug naar het boek.", x="كتاب"),
        na(H, "Mijn moeder komt uit Tanger.", "{مي/يما/أمي} من طنجة", "*mmi mən ṭanja*.", x="مي"),
        na(Q, "Heb je broers en zussen?", "{واش /}عندك {/ال}خوت", "*wāš ʿəndək xūt?*", x="خوتي"),
        na(B, "Ons huis is oud, maar mooi.", "دارنا قديمة {ولكن/و لكن/ولاكن} زوينة", "*dārna qdīma, walākin zwīna*.", x="دارنا"),
    ]),
    ("Zelf spreken", [spreek(D, "Houd hardop een praatje van één minuut over jezelf: naam, herkomst, woonplaats, werk of studie, familie, iets wat je hebt, iets wat je niet hebt en hoe je je voelt.",
        """السلام عليكم. أنا سميتي ليلى، من بلجيكا. ساكنة ف مدينة صغيرة وخدامة. | s-salāmu ʿlīkum. āna smiyti Layla, mən bəljīka. sākna f mdīna ṣġīra u xəddāma. | Goedendag. Ik heet Layla, uit België. Ik woon in een kleine stad en ik werk.
عندي جوج خوت. خويا الكبير مزوج. ما عنديش طوموبيل، ولكن عندي بيسكليت. اليوم أنا فرحانة! | ʿəndi jūj xūt. xūya l-kbīr mzəwwəj. ma ʿəndīš ṭumubīl, walākin ʿəndi bisklīt. l-yūm āna fərḥāna! | Ik heb twee broers. Mijn oudste broer is getrouwd. Ik heb geen auto, maar wel een fiets. Vandaag ben ik blij!""",
        ["Ik zei wie ik ben, waar ik vandaan kom en waar ik woon.", "Ik vertelde over minstens twee familieleden.", "Ik gebruikte *ʿəndi* en *ma ʿəndīš*.", "Ik gebruikte *māši* of vertelde hoe ik me voel.", "Ik praatte een minuut zonder voor te lezen."],
        "Neem jezelf op en bewaar de opname. Luister er aan het eind van jaar 1 naar terug.")]),
]
toets = [
    ko(V, "منين | waarvandaan\nكلشي | alles\nموعد | afspraak\nشوية | een beetje"),
    mk(G, "Wat antwoord je op «السلام عليكم»?", ["وعليكم السلام", "الحمد لله", "تصبح على خير"], "Het vaste paar uit les 1.", x="وعليكم السلام"),
    mk(E, "Wat betekent «عندكم»?", ["jullie hebben", "zij hebben", "wij hebben"], "*-kum* is *jullie*.", x="عندكم"),
    mk(K, "Hoe zeg je \"haar broer\"?", ["خوها", "ختها", "خويا"], "*xū + ha*.", x="خويا"),
    mk(T, "Hoe zeg je \"zes boeken\"?", ["ستة د الكتوبة", "ستة كتاب", "كتوبة ستة"], "Getal + «د» + lidwoord + meervoud.", x="كتوبة"),
    lu(D, "ختي ما عندهاش الوقت", "Wat hoor je?", ["Mijn zus heeft geen tijd.", "Mijn broer heeft geen tijd.", "Mijn zus is niet op tijd."], "*xti … ʿəndhāš*."),
    lu(Q, "واش هديك مك؟", "Wat hoor je?", ["Is dat jouw moeder?", "Is dit mijn moeder?", "Is dat jouw zus?"], "*mmək*: jouw moeder."),
    iv(L_, "الما ف ___.", "Het water zit in het glas.", ["الكاس", "كاس", "الصاك"], "*Het* glas: met «ال».", x="كاس"),
    iv(P, "شكون ___؟ حنا طلبة من هولندا.", "Wie zijn jullie? Wij zijn studenten uit Nederland.", ["نتوما", "هوما", "حنا"], "De vraag gaat naar een groep.", x="نتوما"),
    vv(O, "Maak ontkennend:", [("عندك", "ما عندكش", "ma ʿəndəkš"), ("عندو", "ما عندوش", "ma ʿəndūš"), ("عندنا", "ما عندناش", "ma ʿəndnāš")], "«ما» … «ش»."),
    od(D, "Mijn vader is dokter en mijn moeder is lerares.", "با طبيب ومي أستاذة.", "Twee zinnen zonder *zijn*.", ["ومي أستاذة. با طبيب"]),
    an(S, "أنا ماشي مريضة، غير فيا النعاس.", "āna māši mrīḍa, ġīr fiyya n-nʿās.", ["ik ben niet ziek{,/} ik heb {alleen/alleen maar/gewoon} slaap", "ik ben niet ziek{,/} alleen maar slaperig"], "«غير» is *alleen maar*."),
    na(E, "Wij hebben een probleem.", "عندنا {مشكل/مشكلة}", "*ʿəndna muškil*.", x="مشكل"),
    na(W, "Dat is mijn opa.", "{هداك/هاداك} جدي", "*hadāk jəddi*.", x="جدي"),
]
les(1, 1, "H03", "Herhaling periode 1", "Alle stof van les 1 tot en met 12", ["mezelf en mijn familie uitgebreid voorstellen.", "de zeven uitgangen gebruiken voor naam, bezit, familie en gevoel.", "zinnen ontkennen met *māši* en *ma … š*."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 9 tot en met 12 in je flashcards. De oefeningen gebruiken alles van periode 1.")

# ───────────────────────────── PT1 ─────────────────────────────
toets = [
    # Woorden
    ko(V, "شكرا | dank je\nعافاك | alsjeblieft\nبسلامة | tot ziens\nمتشرفين | aangenaam\nسمح ليا | sorry"),
    ko(V, "سرجم | raam\nكرسي | stoel\nناموسية | bed\nخبز | brood\nزنقة | straat"),
    ko(K, "خويا | mijn broer\nمي | mijn moeder\nعمي | mijn oom (kant van vader)\nمراتي | mijn vrouw\nجدي | mijn opa"),
    mk(V, "Wat is het tegenovergestelde van «غالي»?", ["رخيص", "صعيب", "بارد"], "*ġāli* duur, *rxīṣ* goedkoop.", x="رخيص"),
    mk(V, "Wat betekent «دابا»?", ["nu", "vandaag", "daar"], "«دابا» is *nu*.", x="دابا"),
    # Groeten en kennismaken
    mk(A, "Je vraagt aan je buurvrouw hoe het gaat. Wat zeg je?", ["كي دايرة؟", "كي داير؟", "كي دايرين؟"], "Eén vrouw: *-a*.", x="كي دايرة؟"),
    mk(G, "Wat zeg je vlak voordat iemand gaat slapen?", ["تصبح على خير", "صباح الخير", "مرحبا"], "«تصبح على خير» is *welterusten*.", x="تصبح على خير"),
    mk(N, "Wat betekent «سميتو»?", ["zijn naam", "jouw naam", "mijn naam"], "*-u* is *zijn*.", x="سميتو"),
    lu(N, "شنو سميتك؟", "Wat hoor je?", ["Hoe heet je?", "Hoe gaat het?", "Wie is hij?"], "*šnu smiytək?*"),
    lu(H, "أنا من طنجة، ولكن ساكنة ف كازا", "Waar **woont** deze vrouw?", ["Casablanca", "Tanger", "Rabat"], "*sākna f kāza*; ze komt *uit* Tanger."),
    od(D, "Ik heet Salma en ik kom uit België.", "سميتي سلمى وأنا من بلجيكا.", "Twee korte zinnen met «و».", ["وأنا من بلجيكا. سميتي سلمى"]),
    na(N, "Hoe heet je?", "{شنو/آشنو} سميتك", "*šnu smiytək?*", x="سميتك"),
    na(H, "Waar kom je vandaan? (tegen een vrouw)", "منين {نتي/أنتي}", "*mnīn nti?*", x="منين"),
    # Zin zonder zijn, geslacht, meervoud
    mk(Z, "Welke zin betekent \"Nadia is lerares\"?", ["نادية أستاذة", "نادية هي من أستاذة", "نادية أستاذ"], "Geen woord voor *is*, wel *-a*.", x="أستاذة"),
    iv(P, "___ هنا؟ لا، هوما ف الدار.", "Zijn zij hier? Nee, ze zijn thuis.", ["هوما", "حنا", "نتوما"], "Meer personen over wie je praat.", x="هوما"),
    vv(F, "Geef de vorm voor een vrouw:", [("طالب", "طالبة", "ṭāliba"), ("مغربي", "مغربية", "məġribiyya"), ("ساكن", "ساكنة", "sākna")], "Met *-a*."),
    vv(M, "Geef de vorm voor een groep:", [("خدام", "خدامين", "xəddāmīn"), ("عيان", "عيانين", "ʿəyyānīn"), ("واجد", "واجدين", "wājdīn")], "Met *-īn*."),
    an(M, "حنا مشغولين بزاف اليوم.", "ḥna məšġūlīn bəzzāf l-yūm.", ["{wij/we} zijn {vandaag /}{heel/erg} druk{/ vandaag}", "{wij/we} hebben het {vandaag /}{heel/erg} druk{/ vandaag}"], "«بزاف» is *heel*.", x="مشغولين"),
    na(Z, "Hij is student.", "هو طالب", "*huwa ṭālib*.", x="طالب"),
    # Lidwoord, bijvoeglijk, aanwijzen, vragen
    mk(L_, "Bij welk woord hoor je de *l* van het lidwoord **niet**?", ["الطبلة", "الباب", "القسم"], "*ṭ-ṭəbla*.", x="طبلة"),
    mk(B, "Wat betekent «الباب الصغير»?", ["de kleine deur", "De deur is klein.", "een kleine deur"], "Twee keer «ال».", x="صغير"),
    iv(B, "الدار ___.", "Het huis is mooi.", ["زوينة", "زوين", "الزوينة"], "«دار» is vrouwelijk; geen tweede lidwoord.", x="زوين"),
    iv(W, "___ تصويرة قديمة.", "Dit is een oude foto.", ["هادي", "هادا", "هادو"], "«تصويرة» is vrouwelijk.", x="هادي"),
    lu(W, "هدوك صحابي", "Wat hoor je?", ["Dat zijn mijn vrienden.", "Dit is mijn vriend.", "Dat is mijn vriendin."], "*hadūk*: meer dan één, verder weg."),
    od(Q, "Is dit de nieuwe leraar?", "واش هادا الأستاذ الجديد؟", "«واش» + *dit* + *de leraar de nieuwe*."),
    an(Q, "شنو معنى هادي بالهولندية؟", "šnu məʿna hādi b-l-hulandiyya?", ["wat betekent {dit/deze/dat} in het nederlands?"], "De nuttigste vraag van periode 1.", x="معنى"),
    na(W, "Wat is dit?", "{شنو/آشنو} {هادا/هدا}", "*šnu hāda?*", x="هادا"),
    # Getallen
    lu(T, "صفر، ستة، سبعة، تسعود", "Welke cijfers hoor je?", ["0 6 7 9", "0 6 9 7", "0 5 7 9"], "*ṣifr, sətta, səbʿa, təsʿūd*."),
    vv(T, "Schrijf het getal voluit:", [("2", "جوج", "jūj"), ("4", "ربعة", "rəbʿa"), ("8", "تمنية", "tmənya")], "Uit het rijtje van les 9."),
    mk(T, "Hoe zeg je \"vijf dirham\"?", ["خمسة د الدراهم", "خمسة د درهم واحد", "درهم خمسة"], "Van 3 tot 10 met «د» en het meervoud.", x="درهم"),
    # Hebben en familie
    vv(E, "Geef de vorm van \"hebben\":", [("jij", "عندك", "ʿəndək"), ("hij", "عندو", "ʿəndu"), ("wij", "عندنا", "ʿəndna")], "*-ək, -u, -na*."),
    iv(E, "ليلى ___ قط صغير.", "Layla heeft een kleine kat.", ["عندها", "عندو", "عندهم"], "Eén vrouw: *-ha*.", x="عندها"),
    an(K, "بنتي عندها خمس سنين.", "bənti ʿəndha xəms snīn.", ["mijn dochter is {vijf/5}{/ jaar/ jaar oud}"], "Leeftijd met *hebben*.", x="بنتي"),
    na(E, "Heb je een vraag?", "{واش /}عندك سؤال", "*wāš ʿəndək suʾāl?*", x="سؤال"),
    na(K, "Mijn zus is getrouwd.", "{ختي/أختي} مزوجة", "*xti mzəwwja*.", x="مزوج"),
    # Ontkenning en gevoel
    mk(O, "Hoe zeg je \"Ik heb geen fiets\"?", ["ما عنديش بيسكليت", "أنا ماشي بيسكليت", "ماشي عندي بيسكليت"], "Bij *hebben*: *ma … š*.", x="ما عنديش"),
    iv(O, "الكتاب ___ ساهل.", "Het boek is niet makkelijk.", ["ماشي", "ما عندوش", "غير"], "Een zin zonder werkwoord: «ماشي».", x="ماشي"),
    lu(S, "واش فيك الجوع؟", "Wat hoor je?", ["Heb je honger?", "Heb je slaap?", "Heb je het koud?"], "*fīk j-jūʿ*."),
    od(O, "Mijn vader is niet boos, hij is alleen maar moe.", "با ماشي معصب، غير عيان.", "«ماشي» vóór *boos*, «غير» vóór *moe*."),
    na(O, "Geen probleem.", "ماشي {مشكل/مشكلة/موشكيل}", "*māši muškil*.", x="ماشي مشكل"),
]
assert len(toets) == 40, len(toets)
les(1, 1, "PT1", "Periodetoets 1", "Alle leerdoelen van periode 1 (les 1 tot en met 12)", ["**Getoetst:** begroeten, kennismaken en herkomst (L01–L03).", "**Getoetst:** zinnen zonder \"zijn\", mannelijk, vrouwelijk en groep (L04–L05).", "**Getoetst:** lidwoord, beschrijven, aanwijzen en vragen (L06–L08).", "**Getoetst:** getallen, hebben, familie en ontkennen (L09–L12).", "Geslaagd vanaf 70%. Maak eerst H03 en herhaal je flashcards."], [], [], [], toets, typ="periodetoets")
