"""Darija, jaar 1 periode 2 blok 4: L13 t/m L16 en H04.  Gebruik: py tools/darija/p2_blok4.py"""
from dlib import *
tags(da_dyal="Bezit met dyāl", da_kayn="Er is, er zijn: kāyn", da_plaats="Zeggen waar iets is", da_kleuren="Kleuren")
V, D, B, L_, Q, O = "da-woorden", "da-gesprek", "da-bijvoeglijk", "da-lidwoord", "da-vragen", "da-ontkenning"
Y, KN, PL, C = "da-dyal", "da-kayn", "da-plaats", "da-kleuren"

# ───────────────────────────── L13 ─────────────────────────────
wd = woorden(1, 2, "L13", """
ديال | dyāl | van | voorzetsel | De korte vorm «د» ken je uit les 9.
ديالي | dyāli | van mij;mijn | uitdrukking
ديالك | dyālək | van jou;jouw | uitdrukking
ديالو | dyālu | van hem;zijn | uitdrukking | | دياله
ديالها | dyālha | van haar;haar (bezit) | uitdrukking
ديالنا | dyālna | van ons;ons, onze | uitdrukking
ديالكم | dyālkum | van jullie;jullie (bezit) | uitdrukking
ديالهم | dyālhum | van hen;hun | uitdrukking
ديالمن؟ | dyālmən? | van wie? | vraagwoord | | ديال من;ديال شكون
حوايج | ḥwāyj | kleren;spullen | zelfstandig naamwoord | Meervoud.
سباط | ṣəbbāṭ | schoenen, paar schoenen | zelfstandig naamwoord | In het Darija enkelvoud en mannelijk. | صباط
جاكيطة | jākīṭa | jas | zelfstandig naamwoord | Vrouwelijk. | جاكيتة
سوارت | swārət | sleutels | zelfstandig naamwoord | Eén sleutel: «ساروت».
نضاضر | nḍāḍər | bril | zelfstandig naamwoord | In het Darija een meervoud. | نظاظر;نواضر
جيب | jīb | zak (in je kleren) | zelfstandig naamwoord
پاسپور | pāspūr | paspoort | zelfstandig naamwoord | | باسبور
مگانة | magāna | horloge;klok | zelfstandig naamwoord | Vrouwelijk. | مكانة;ماكانة
بزطام | bəzṭām | portemonnee | zelfstandig naamwoord
شارجور | šarjūr | oplader | zelfstandig naamwoord | Uit het Frans (*chargeur*). | شارجور;شرجور
خاتم | xātəm | ring | zelfstandig naamwoord
""")
gr = [
    gram("Mijn telefoon: l- … dyāli",
        vb("""التيليفون ديالي جديد. | t-tilifūn dyāli jdīd. | Mijn telefoon is nieuw.
واش هادي الجاكيطة ديالك؟ | wāš hādi j-jākīṭa dyālək? | Is dit jouw jas?
هادي الدار ديال خويا. | hādi d-dār dyāl xūya. | Dit is het huis van mijn broer."""),
        tekst("Bij de meeste dingen zeg je bezit met «ديال» (*dyāl*, van). Je hebt drie blokjes nodig: **lidwoord + ding + dyāl met uitgang**. Letterlijk: *de telefoon van-mij*."),
        tabel(["Van wie?", "Darija", "Uitgang"], [
            ["van mij", "ديالي|dyāli", "-i"], ["van jou", "ديالك|dyālək", "-ək"], ["van hem", "ديالو|dyālu", "-u"], ["van haar", "ديالها|dyālha", "-ha"],
            ["van ons", "ديالنا|dyālna", "-na"], ["van jullie", "ديالكم|dyālkum", "-kum"], ["van hen", "ديالهم|dyālhum", "-hum"]], [1]),
        waarom("De uitgangen zijn precies die van «عندي». Het handige van *dyāl* is dat het ding zelf niet verandert. Leenwoorden zoals *tilifūn* of *šarjūr* passen slecht bij een vaste uitgang; met *dyāl* kun je élk woord bezitten, ook een woord dat je net geleerd hebt."),
        letop("Vergeet het lidwoord niet: «التيليفون ديالي». Zonder lidwoord klinkt het als *een telefoon van mij*.")),
    gram("dyāl of een uitgang?",
        vb("""ختي عندها الطوموبيل ديالها. | xti ʿəndha ṭ-ṭumubīl dyālha. | Mijn zus heeft haar eigen auto.
الكتاب ديال الأستاذ | l-ktāb dyāl l-ustād | het boek van de leraar
دارنا كبيرة، والجردة ديالنا صغيرة. | dārna kbīra, u j-jərda dyālna ṣġīra. | Ons huis is groot en onze tuin is klein."""),
        tabel(["Uitgang aan het woord", "Met dyāl"], [
            ["ختي|xti", "التيليفون ديالي|t-tilifūn dyāli"], ["سميتك|smiytək", "الكتاب ديالك|l-ktāb dyālək"], ["دارنا|dārna", "الطوموبيل ديالنا|ṭ-ṭumubīl dyālna"], ["صاحبو|ṣāḥbu", "الخدمة ديالو|l-xədma dyālu"]], [0, 1]),
        tekst("**Uitgang:** familie, je naam, je huis, vrienden en je lichaam. **dyāl:** bijna al het andere."),
        waarom("Wat niet van je los te maken is, plakt aan het woord. Een zus blijft je zus. Een telefoon kun je verkopen, dus die staat losser: *de telefoon van mij*."),
        letop("Twijfel je? Kies *dyāl*. Bij spullen word je dan altijd begrepen.")),
    gram("Van wie is dit?",
        vb("""ديالمن هادو؟ | dyālmən hādu? | Van wie zijn deze?
ديالي! | dyāli! | Van mij!"""),
        tekst("«ديالمن» (*dyālmən*) is *van* + *wie*. Het antwoord kan heel kort zijn: «ديالي» (*van mij*), «ديال سلمى» (*van Salma*). Ontkennen doe je met «ماشي»: «ماشي ديالي» (*niet van mij*)."),
        waarom("«هادا ديالي» is een gewone zin zonder *zijn*: *dit – van mij*. Daarom hoort er ook *māši* bij en niet *ma … š*.")),
    gram("Gesprek: gevonden voorwerpen",
        vb("""سمح ليا، ديالمن هادا؟ | sməḥ liya, dyālmən hāda? | Sorry, van wie is dit?
هادا بزطام. ماشي ديالي. | hāda bəzṭām. māši dyāli. | Dat is een portemonnee. Niet van mij.
واش ديالك، أ سلمى؟ | wāš dyālək, a Salma? | Is hij van jou, Salma?
لا، البزطام ديالي ف الجيب. يمكن ديال نادية. | la, l-bəzṭām dyāli f j-jīb. yəmkən dyāl Nādya. | Nee, mijn portemonnee zit in mijn zak. Misschien van Nadia.
إييه، ديالي! شكرا بزاف. | iyyəh, dyāli! šukran bəzzāf. | Ja, van mij! Heel erg bedankt."""),
        letop("Met «أ» (*a*) vóór een naam roep je iemand: «أ سلمى!» is *hé Salma!* «يمكن» (*yəmkən*) is *misschien*; dat woord leer je in les 24.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "حوايج | kleren\nسباط | schoenen\nجاكيطة | jas\nنضاضر | bril\nمگانة | horloge"),
        ko(V, "سوارت | sleutels\nبزطام | portemonnee\nپاسپور | paspoort\nخاتم | ring\nجيب | zak"),
        lu(V, "شارجور", "Wat hoor je?", ["oplader", "schoenen", "ring"], "Je hoorde «شارجور» (*šarjūr*)."),
        mk(V, "Je vindt een tas en vraagt van wie hij is. Wat zeg je?", ["ديالمن؟", "شكون؟", "شحال؟"], "*Van wie?* is «ديالمن؟».", x="ديالمن؟"),
    ]),
    ("De vormen van dyāl", [
        vv(Y, "Van wie? (één persoon)", [("van mij", "ديالي", "dyāli"), ("van jou", "ديالك", "dyālək"), ("van hem", "ديالو", "dyālu"), ("van haar", "ديالها", "dyālha")], "Dezelfde uitgangen als bij *ʿəndi*."),
        vv(Y, "Van wie? (groep)", [("van ons", "ديالنا", "dyālna"), ("van jullie", "ديالكم", "dyālkum"), ("van hen", "ديالهم", "dyālhum")], "*-na, -kum, -hum*."),
        iv(Y, "سلمى والتيليفون ___", "Salma en haar telefoon", ["ديالها", "ديالو", "ديالي"], "Van haar: *-ha*.", x="ديالها"),
        iv(Y, "___ ديالي قديم.", "Mijn paspoort is oud.", ["الپاسپور", "پاسپور", "المگانة"], "Met «ديالي» hoort het lidwoord erbij.", x="پاسپور"),
        lu(Y, "الجاكيطة ديالو", "Wat hoor je?", ["zijn jas", "haar jas", "mijn jas"], "*-u* is *van hem*."),
    ]),
    ("dyāl of een uitgang?", [
        mk(Y, "Hoe zeg je \"mijn zus\"?", ["ختي", "الخت ديالي", "الختي"], "Familie krijgt de uitgang.", x="ختي"),
        mk(Y, "Hoe zeg je \"mijn oplader\"?", ["الشارجور ديالي", "شارجور ديال", "ديالي الشارجور"], "Een ding: lidwoord + ding + «ديالي».", x="شارجور"),
        od(Y, "Dit is de auto van mijn oom.", "هادي الطوموبيل ديال عمي.", "Lidwoord + ding + «ديال» + bezitter."),
        od(Y, "Dit is niet van mij, dit is van Karim.", "هادا ماشي ديالي، هادا ديال كريم.", "«ماشي» vóór *dyāli*.", ["هادا ديال كريم. هادا ماشي ديالي،"]),
        iv(Y, "الكتاب ___ الأستاذة جديد.", "Het boek van de lerares is nieuw.", ["ديال", "ديالها", "من"], "Vóór een naam of persoon staat «ديال» zonder uitgang.", x="ديال"),
    ]),
    ("Vertalen", [
        an(Y, "السوارت ديالنا ف الدار.", "s-swārət dyālna f d-dār.", ["onze sleutels {zijn/liggen} {in het huis/in huis/thuis}"], "«سوارت» is het meervoud van «ساروت».", x="سوارت"),
        an(Y, "ديالمن هادي؟ ديال ختك.", "dyālmən hādi? dyāl xtək.", ["van wie is {dit/deze}? van {je/jouw} zus"], "Kort antwoorden mag.", x="ديالمن؟"),
        na(Y, "mijn telefoon", "التيليفون ديالي", "*t-tilifūn dyāli*.", x="ديالي"),
        na(Y, "Dit is niet van mij.", "{هادا/هدا/هادي} ماشي ديالي", "*hāda māši dyāli*.", x="ديالي"),
        na(Y, "het boek van Salma", "الكتاب {ديال/د} سلمى", "*l-ktāb dyāl Salma*.", x="ديال"),
    ]),
    ("Zelf spreken", [spreek(D, "Leeg je tas of zakken op tafel. Zeg hardop van minstens zes dingen van wie ze zijn en hoe ze zijn.",
        """هادا التيليفون ديالي. قديم، ولكن مزيان. | hāda t-tilifūn dyāli. qdīm, walākin məzyān. | Dit is mijn telefoon. Hij is oud, maar goed.
هادو السوارت ديال الدار. وهادا ماشي ديالي، هادا ديال ختي. | hādu s-swārət dyāl d-dār. u hāda māši dyāli, hāda dyāl xti. | Dit zijn de huissleutels. En dit is niet van mij, dit is van mijn zus.""",
        ["Ik noemde zes dingen.", "Ik gebruikte het lidwoord vóór het ding.", "Ik gebruikte *dyāli* en *dyāl* + een persoon.", "Ik zei één keer *māši dyāli*."],
        "Bij familie plak je de uitgang aan het woord, bij spullen gebruik je *dyāl*.")]),
]
toets = [
    ko(Y, "ديالي | van mij\nديالها | van haar\nديالنا | van ons\nديالهم | van hen"),
    mk(V, "Wat betekent «حوايج»?", ["kleren, spullen", "schoenen", "sleutels"], "*ḥwāyj* is een meervoud.", x="حوايج"),
    mk(Y, "Hoe zeg je \"jouw jas\"?", ["الجاكيطة ديالك", "جاكيطة ديالي", "الجاكيطة ديال"], "Lidwoord + ding + *dyālək*.", x="جاكيطة"),
    mk(Y, "Welke is juist voor \"mijn broer\"?", ["خويا", "الخو ديال", "ديالي خويا"], "Familie krijgt een uitgang.", x="خويا"),
    mk(Y, "«ديالمن هادو؟» Wat is een goed antwoord?", ["ديال جارتي", "هنا", "جوج"], "De vraag is *van wie?*", x="ديالمن؟"),
    lu(Y, "الدار ديالهم كبيرة", "Wat hoor je?", ["Hun huis is groot.", "Ons huis is groot.", "Jullie huis is groot."], "*-hum* is *van hen*."),
    lu(V, "البزطام ف الجيب", "Wat hoor je?", ["De portemonnee zit in de zak.", "De ring zit in de zak.", "De portemonnee zit in de tas."], "*l-bəzṭām f j-jīb*."),
    iv(Y, "كريم والسباط ___ الجديد", "Karim en zijn nieuwe schoenen", ["ديالو", "ديالها", "ديالك"], "Van hem: *-u*.", x="ديالو"),
    vv(Y, "Van wie?", [("van jou", "ديالك", "dyālək"), ("van haar", "ديالها", "dyālha"), ("van jullie", "ديالكم", "dyālkum")], "*-ək, -ha, -kum*."),
    od(Y, "Is dit de bril van je vader?", "واش هادو النضاضر ديال باك؟", "«نضاضر» is meervoud: «هادو»."),
    an(Y, "المگانة ديالي غالية.", "l-magāna dyāli ġālya.", ["mijn {horloge/klok} is duur"], "«مگانة» is vrouwelijk.", x="مگانة"),
    na(Y, "Van wie is dit?", "{ديالمن/ديال من/ديال شكون} {هادا/هدا/هادي}", "*dyālmən hāda?*", x="ديالمن؟"),
    na(Y, "onze auto", "الطوموبيل ديالنا", "*ṭ-ṭumubīl dyālna*.", x="ديالنا"),
]
les(1, 2, "L13", "Van wie is het?", "Bezit met dyāl", ["zeggen en vragen van wie iets is.", "*mijn*, *jouw*, *zijn* en *haar* gebruiken bij spullen.", "kiezen tussen *dyāl* en een uitgang."], wd, gr, oef, toets)

# ───────────────────────────── L14 ─────────────────────────────
wd = woorden(1, 2, "L14", """
كاين | kāyn | er is (mannelijk) | werkwoordsvorm
كاينة | kāyna | er is (vrouwelijk) | werkwoordsvorm
كاينين | kāynīn | er zijn | werkwoordsvorm
ما كاينش | ma kāynš | er is geen;er is niet | uitdrukking | | ماكاينش
بيت النعاس | bīt n-nʿās | slaapkamer | zelfstandig naamwoord | Letterlijk: *kamer van de slaap*.
صالون | ṣālūn | woonkamer | zelfstandig naamwoord | | سالون
حمام | ḥəmmām | badkamer;badhuis | zelfstandig naamwoord
طواليط | ṭwālīṭ | wc | zelfstandig naamwoord | | تواليت
جردة | jərda | tuin | zelfstandig naamwoord | Ook: *park*.
سطح | ṣṭəḥ | dakterras | zelfstandig naamwoord | Daar hangt de was en zit de familie 's avonds. | صطح
بالكون | bālkūn | balkon | zelfstandig naamwoord
دروج | drūj | trap | zelfstandig naamwoord
طابق | ṭābəq | verdieping | zelfstandig naamwoord | | طبقة
برطمة | bərṭma | appartement | zelfstandig naamwoord | Uit het Frans of Spaans.
تلاجة | təllāja | koelkast | zelfstandig naamwoord | Van «تلج» (*təlj*, ijs). | ثلاجة
فران | fərrān | oven | zelfstandig naamwoord | Ook de buurtoven waar je brood laat bakken.
تلفازة | təlfāza | televisie | zelfstandig naamwoord | | تلفزة
سداري | sdāri | (Marokkaanse) zitbank | zelfstandig naamwoord | De lange banken langs de muur van de *ṣālūn*.
زربية | zərbiyya | tapijt | zelfstandig naamwoord
مراية | mrāya | spiegel | zelfstandig naamwoord
مخدة | mxədda | kussen | zelfstandig naamwoord
بلاكار | plākār | kast | zelfstandig naamwoord | Uit het Frans (*placard*). | پلاكار
بيوت | byūt | kamers | zelfstandig naamwoord | Eén kamer: «بيت».
جيران | jīrān | buren | zelfstandig naamwoord | Eén buurman: «جار».
""")
gr = [
    gram("Er is, er zijn: kāyn",
        vb("""كاين السداري ف الصالون. | kāyn s-sdāri f ṣ-ṣālūn. | Er staat een bank in de woonkamer.
كاينة جردة صغيرة. | kāyna jərda ṣġīra. | Er is een kleine tuin.
كاينين جوج بيوت. | kāynīn jūj byūt. | Er zijn twee kamers."""),
        tekst("Met «كاين» zeg je dat iets **bestaat** of **aanwezig** is. Het past zich aan het ding aan, met de drie vakjes die je kent:"),
        tabel(["Mannelijk", "Vrouwelijk", "Meer dan één"], [["كاين|kāyn", "كاينة|kāyna", "كاينين|kāynīn"], ["ما كاينش|ma kāynš", "ما كايناش|ma kāynāš", "ما كاينينش|ma kāynīnš"]], [0, 1, 2]),
        waarom("«كاين» betekent letterlijk *zijnde* en gedraagt zich als een bijvoeglijk naamwoord: *sākən – sākna – sāknīn*, *kāyn – kāyna – kāynīn*. Het is dus geen nieuw systeem."),
        letop("Je hoort vaak alleen «كاين», ook bij vrouwelijke woorden en meervoud. Leer de drie vormen, maar schrik niet als een Marokkaan slordiger is.")),
    gram("Er is geen",
        vb("""ما كاينش البالكون. | ma kāynš l-bālkūn. | Er is geen balkon.
واش كاين الما؟ لا، ما كاينش. | wāš kāyn l-ma? la, ma kāynš. | Is er water? Nee, dat is er niet.
سلمى ما كايناش اليوم. | Salma ma kāynāš l-yūm. | Salma is er vandaag niet."""),
        tekst("Ontkennen doe je met de sandwich uit les 12: **«ما»** ervoor, **«ش»** erachter. Ook over mensen: *Salma is er niet*."),
        waarom("Waarom hier niet «ماشي»? «ماشي» ontkent *wat* iets is: *het is geen balkon*. «ما كاينش» ontkent *dat* het er is: *er ís geen balkon*. In het Nederlands hoor je dat verschil aan *er*."),
        letop("In een winkel is «كاين …؟» de standaardvraag: *hebt u …?* Het antwoord is «كاين» of «ما كاينش».")),
    gram("Je huis beschrijven",
        vb("""ف البرطمة ديالي كاينين تلاتة د البيوت. | f l-bərṭma dyāli kāynīn tlāta d l-byūt. | In mijn appartement zijn drie kamers.
الكوزينة فيها تلاجة وفران. | l-kuzīna fīha təllāja u fərrān. | In de keuken staan een koelkast en een oven."""),
        tekst("Er zijn twee manieren. Je begint met de plaats en zet «كاين» erachter, of je zegt letterlijk *de keuken, in haar een koelkast*: «فيها» (vrouwelijk) of «فيه» (mannelijk)."),
        waarom("«فيها» ken je uit les 12: *fiyya, fīk, fīh, fīha*. Daar zat honger *in haar*, hier een koelkast. Een ding dat op *-a* eindigt is ook *zij*.")),
    gram("Gesprek: een appartement bekijken",
        vb("""السلام عليكم. شحال د البيوت كاينين؟ | s-salāmu ʿlīkum. šḥāl d l-byūt kāynīn? | Goedendag. Hoeveel kamers zijn er?
كاينين جوج بيوت وصالون كبير. | kāynīn jūj byūt u ṣālūn kbīr. | Er zijn twee kamers en een grote woonkamer.
واش كاين البالكون؟ | wāš kāyn l-bālkūn? | Is er een balkon?
لا، ما كاينش، ولكن كاين السطح. | la, ma kāynš, walākin kāyn ṣ-ṣṭəḥ. | Nee, dat is er niet, maar er is een dakterras.
والجيران؟ | u j-jīrān? | En de buren?
الجيران ظريفين بزاف. | j-jīrān ḍrīfīn bəzzāf. | De buren zijn heel aardig.""")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "صالون | woonkamer\nبيت النعاس | slaapkamer\nحمام | badkamer\nسطح | dakterras\nجردة | tuin"),
        ko(V, "تلاجة | koelkast\nزربية | tapijt\nمراية | spiegel\nمخدة | kussen\nبلاكار | kast"),
        lu(V, "جيران", "Wat hoor je?", ["buren", "kamers", "trap"], "Je hoorde «جيران» (*jīrān*)."),
        mk(V, "Waar zit je in een Marokkaanse woonkamer op?", ["سداري", "دروج", "فران"], "Een *sdāri* is de lange bank langs de muur.", x="سداري"),
    ]),
    ("Er is, er zijn", [
        iv(KN, "___ مراية ف الحمام.", "Er is een spiegel in de badkamer.", ["كاينة", "كاين", "كاينين"], "«مراية» is vrouwelijk.", x="كاينة"),
        iv(KN, "___ فران ف الكوزينة.", "Er is een oven in de keuken.", ["كاين", "كاينة", "كاينين"], "«فران» is mannelijk.", x="كاين"),
        iv(KN, "___ ربعة د البيوت.", "Er zijn vier kamers.", ["كاينين", "كاين", "كاينة"], "Meer dan één.", x="كاينين"),
        vv(KN, "Maak ontkennend:", [("كاين", "ما كاينش", "ma kāynš"), ("كاينة", "ما كايناش", "ma kāynāš"), ("كاينين", "ما كاينينش", "ma kāynīnš")], "«ما» … «ش»."),
        lu(KN, "ما كاينش الخبز", "Wat hoor je?", ["Er is geen brood.", "Er is brood.", "Dit is geen brood."], "*ma kāynš*: er is geen."),
    ]),
    ("ma kāynš of māši?", [
        mk(KN, "Hoe zeg je \"Er is geen trap\"?", ["ما كاينش الدروج", "ماشي الدروج", "ما عنديش الدروج"], "Je ontkent dat iets er is.", x="ما كاينش"),
        mk(KN, "Hoe zeg je \"Dit is geen trap\"?", ["هادو ماشي دروج", "ما كاينش الدروج", "هادو ما كاينينش"], "Je ontkent *wat* het is: «ماشي».", x="ماشي"),
        od(KN, "Is er een televisie in de slaapkamer?", "واش كاينة التلفازة ف بيت النعاس؟", "«واش» + *er is* + ding + plaats."),
        od(KN, "Er is geen tuin, maar er is een dakterras.", "ما كايناش الجردة، ولكن كاين السطح.", "Vrouwelijk bij *tuin*, mannelijk bij *dakterras*."),
    ]),
    ("Vertalen", [
        an(KN, "كاينة زربية زوينة ف الصالون.", "kāyna zərbiyya zwīna f ṣ-ṣālūn.", ["er {is/ligt} een mooi {tapijt/kleed} in de woonkamer"], "«كاينة»: vrouwelijk.", x="زربية"),
        an(KN, "الجيران ما كاينينش اليوم.", "j-jīrān ma kāynīnš l-yūm.", ["de buren zijn er {vandaag niet/niet vandaag}", "de buren zijn {vandaag niet thuis/er niet vandaag}"], "Over mensen: *zij zijn er niet*.", x="جيران"),
        na(KN, "Is er water?", "{واش /}كاين {الما/الماء}", "*wāš kāyn l-ma?*", x="كاين"),
        na(KN, "Er is geen balkon.", "{ما كاينش/ماكاينش} {البالكون/بالكون/شي بالكون}", "*ma kāynš l-bālkūn*.", x="ما كاينش"),
        na(KN, "Er zijn twee kamers.", "{كاينين/كاين} جوج {بيوت/د البيوت}", "*kāynīn jūj byūt*.", x="بيوت"),
    ]),
    ("Zelf spreken", [spreek(D, "Geef hardop een rondleiding door je eigen huis. Zeg wat er in minstens vier kamers is en noem twee dingen die er niet zijn.",
        """ساكن ف برطمة ف الطابق التاني. كاينين تلاتة د البيوت. | sākən f bərṭma f ṭ-ṭābəq t-tāni. kāynīn tlāta d l-byūt. | Ik woon in een appartement op de tweede verdieping. Er zijn drie kamers.
ف الصالون كاين سداري وتلفازة. ما كايناش الجردة وما كاينش السطح. | f ṣ-ṣālūn kāyn sdāri u təlfāza. ma kāynāš j-jərda u ma kāynš ṣ-ṣṭəḥ. | In de woonkamer staan een bank en een televisie. Er is geen tuin en geen dakterras.""",
        ["Ik noemde vier kamers.", "Ik zei bij elke kamer wat er is met *kāyn*, *kāyna* of *kāynīn*.", "Ik noemde twee dingen die er niet zijn.", "Ik zei hoe iets eruitziet."],
        "Loop er echt bij rond, dan blijven de woorden beter hangen.")]),
]
toets = [
    ko(V, "بيوت | kamers\nدروج | trap\nفران | oven\nطابق | verdieping"),
    mk(V, "Wat is een «برطمة»?", ["een appartement", "een balkon", "een buurman"], "*bərṭma* is een appartement.", x="برطمة"),
    mk(KN, "Wat past: \"… təlfāza kbīra\"?", ["كاينة", "كاين", "كاينين"], "«تلفازة» is vrouwelijk.", x="كاينة"),
    mk(KN, "Je vraagt in een winkeltje of er melk is. Hoe begin je?", ["واش كاين…؟", "واش ماشي…؟", "شكون كاين…؟"], "*Is er…?*", x="كاين"),
    mk(KN, "Wat betekent «كريم ما كاينش»?", ["Karim is er niet.", "Hij is Karim niet.", "Karim heeft niets."], "Over mensen: niet aanwezig.", x="ما كاينش"),
    lu(KN, "كاينين تلاتة د البيوت", "Wat hoor je?", ["Er zijn drie kamers.", "Er zijn twee kamers.", "Er is geen kamer."], "*kāynīn tlāta*."),
    lu(V, "الحمام صغير", "Wat hoor je?", ["De badkamer is klein.", "De woonkamer is klein.", "De keuken is klein."], "*l-ḥəmmām*."),
    iv(KN, "الكوزينة ___ تلاجة جديدة.", "In de keuken staat een nieuwe koelkast.", ["فيها", "فيه", "كاين"], "«كوزينة» is vrouwelijk: *in haar*.", x="تلاجة"),
    vv(KN, "\"Er is / er zijn\" bij:", [("بالكون", "كاين", "kāyn"), ("جردة", "كاينة", "kāyna"), ("جيران", "كاينين", "kāynīn")], "Mannelijk, vrouwelijk, meer dan één."),
    od(KN, "In de slaapkamer is geen spiegel.", "ف بيت النعاس ما كايناش المراية.", "Eerst de plaats, dan *er is geen*.", ["ما كايناش المراية. ف بيت النعاس"]),
    an(KN, "واش كاين شي واحد هنا؟", "wāš kāyn ši wāḥəd hna?", ["is er iemand{/ hier}?", "is hier iemand?"], "«شي واحد» is *iemand*.", x="كاين"),
    na(KN, "Er is een kleine tuin.", "{كاينة/كاين} {/واحد ال/شي }جردة صغيرة", "*kāyna jərda ṣġīra*.", x="جردة"),
    na(KN, "Er is geen brood.", "{ما كاينش/ماكاينش} {الخبز/خبز}", "*ma kāynš l-xubz*.", x="ما كاينش"),
]
les(1, 2, "L14", "Het huis", "Kamers, meubels en \"er is\"", ["mijn huis en de kamers beschrijven.", "zeggen dat iets er is met *kāyn*, *kāyna* en *kāynīn*.", "zeggen dat iets of iemand er niet is."], wd, gr, oef, toets)

# ───────────────────────────── L15 ─────────────────────────────
wd = woorden(1, 2, "L15", """
فين | fīn | waar | vraagwoord
على | ʿla | op;over | voorzetsel | | ع
فوق | fūq | boven, bovenop | voorzetsel
تحت | təḥt | onder | voorzetsel
حدا | ḥda | naast, vlak bij | voorzetsel | | حدى
قدام | qəddām | voor (plaats) | voorzetsel | | گدام
مورا | mūra | achter | voorzetsel | | ورا;مور
بين | bīn | tussen | voorzetsel
داخل | dāxəl | binnen, binnenin | voorzetsel
برا | bərra | buiten | bijwoord | | برّا
وسط | wəsṭ | midden, in het midden van | voorzetsel | | وسط
قريب | qrīb | dichtbij | bijvoeglijk naamwoord | *Dicht bij* iets: «قريب من» (*qrīb mən*).
بعيد | bʿīd | ver | bijvoeglijk naamwoord | *Ver van* iets: «بعيد على» (*bʿīd ʿla*).
ليمن | l-īmən | rechts | bijwoord | | اليمن;ليمين
ليسر | l-īsər | links | bijwoord | | اليسر;ليسار
جيهة | jīha | kant | zelfstandig naamwoord | | جهة
قنت | qənt | hoek | zelfstandig naamwoord
بنكة | bənka | bank (geld) | zelfstandig naamwoord
فرماسيان | fərmāsyān | apotheek | zelfstandig naamwoord | Uit het Frans (*pharmacien*). | فارماسيان;فرماسي
بوسطة | būsṭa | postkantoor | zelfstandig naamwoord | | بوصطة
محطة | məḥəṭṭa | station | zelfstandig naamwoord | Een treinstation heet meestal «لاگار» (*lā-gār*).
بلاصة | blāṣa | plek;plein | zelfstandig naamwoord
""")
gr = [
    gram("Waar? fīn",
        vb("""فين التيليفون ديالي؟ | fīn t-tilifūn dyāli? | Waar is mijn telefoon?
فين كاين الفرماسيان؟ | fīn kāyn l-fərmāsyān? | Waar is de apotheek?"""),
        tekst("«فين» zet je vooraan, met het ding of de persoon erachter. Vaak hoor je er «كاين» bij: *waar is er…* Dat is vooral gewoon als je de weg vraagt."),
        waarom("Je hebt nu twee vragen die op elkaar lijken: «منين» (*mnīn*, waarvandaan) en «فين» (*fīn*, waar). Allebei eindigen ze op *-īn*: dat stukje is het oude woord voor *waar*. *Mən + īn* is *van waar*, *f + īn* is *in waar*.")),
    gram("Op, onder, naast: de voorzetsels",
        vb("""الكتاب فوق الطبلة. | l-ktāb fūq ṭ-ṭəbla. | Het boek ligt op tafel.
القط تحت السداري. | l-qəṭṭ təḥt s-sdāri. | De kat zit onder de bank.
البنكة بين الجامع والحانوت. | l-bənka bīn j-jāməʿ u l-ḥānūt. | De bank is tussen de moskee en het winkeltje."""),
        tabel(["Darija", "Nederlands", "Darija", "Nederlands"], [
            ["فوق|fūq", "op, boven", "تحت|təḥt", "onder"], ["قدام|qəddām", "voor", "مورا|mūra", "achter"], ["داخل|dāxəl", "binnen", "برا|bərra", "buiten"], ["حدا|ḥda", "naast", "بين|bīn", "tussen"]], [0, 2]),
        tekst("Een voorzetsel staat vóór het ding, net als in het Nederlands. Er is geen woord voor *ligt, staat* of *zit*: *het boek op de tafel* is genoeg."),
        waarom("Wij kiezen steeds tussen *liggen, staan, zitten, hangen*. Dat is lastig voor wie Nederlands leert! In het Darija vervalt die keuze helemaal."),
        letop("«على» (*ʿla*) en «فوق» (*fūq*) kunnen allebei *op* zijn. Voor een plek is «فوق» het duidelijkst. «على» kom je vooral tegen in vaste combinaties, zoals «تصبح على خير».")),
    gram("Naast mij, voor jou",
        vb("""كريم حدايا. | Karīm ḥdāya. | Karim zit naast mij.
الدار ديالنا قريبة من المحطة. | d-dār dyālna qrība mən l-məḥəṭṭa. | Ons huis is dicht bij het station.
البوسطة على ليمن. | l-būsṭa ʿla l-īmən. | Het postkantoor is rechts."""),
        tekst("Ook voorzetsels krijgen de bekende uitgangen: «حدايا» (*ḥdāya*, naast mij), «حداك» (*ḥdāk*, naast jou), «قدامي» (*qəddāmi*, voor mij), «مورايا» (*mūrāya*, achter mij)."),
        waarom("Na een klinker wordt *-i* weer *-ya*, zoals bij «خويا»: *ḥda + ya → ḥdāya*. Na een medeklinker blijft het *-i*: *qəddām + i → qəddāmi*."),
        letop("«قريب» en «بعيد» zijn bijvoeglijke naamwoorden. Bij een vrouwelijk ding krijgen ze dus *-a*: «المحطة بعيدة».")),
    gram("Gesprek: de weg vragen",
        vb("""سمح ليا، فين كاين الفرماسيان؟ | sməḥ liya, fīn kāyn l-fərmāsyān? | Sorry, waar is de apotheek?
قريب بزاف. حدا البنكة. | qrīb bəzzāf. ḥda l-bənka. | Heel dichtbij. Naast de bank.
والبنكة فين؟ | u l-bənka fīn? | En waar is de bank?
قدام الجامع، على ليسر. | qəddām j-jāməʿ, ʿla l-īsər. | Voor de moskee, links.
شكرا خويا! | šukran xūya! | Dank je, broer!""")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "تحت | onder\nفوق | boven, op\nحدا | naast\nمورا | achter\nبين | tussen"),
        ko(V, "بنكة | bank (geld)\nفرماسيان | apotheek\nبوسطة | postkantoor\nمحطة | station\nقنت | hoek"),
        lu(V, "ليسر", "Wat hoor je?", ["links", "rechts", "buiten"], "Je hoorde «ليسر» (*l-īsər*)."),
        mk(V, "Wat is het tegenovergestelde van «قريب»?", ["بعيد", "برا", "وسط"], "*qrīb* dichtbij, *bʿīd* ver.", x="بعيد"),
        mk(V, "Wat is het tegenovergestelde van «داخل»?", ["برا", "فوق", "قدام"], "*dāxəl* binnen, *bərra* buiten.", x="برا"),
    ]),
    ("Waar ligt het?", [
        iv(PL, "القط ___ الطبلة.", "De kat zit onder de tafel.", ["تحت", "فوق", "بين"], "*təḥt* is *onder*.", x="تحت"),
        iv(PL, "الما ___ التلاجة والفران.", "Het water staat tussen de koelkast en de oven.", ["بين", "حدا", "داخل"], "Twee dingen met «و»: *tussen*.", x="بين"),
        iv(PL, "الأستاذ ___ الطلبة.", "De leraar staat voor de studenten.", ["قدام", "مورا", "تحت"], "*qəddām* is *voor*.", x="قدام"),
        od(PL, "De tas ligt achter de deur.", "الصاك مورا الباب.", "Ding + voorzetsel + plaats; geen werkwoord."),
        lu(PL, "الكتاب فوق الكرسي", "Wat hoor je?", ["Het boek ligt op de stoel.", "Het boek ligt onder de stoel.", "Het boek ligt naast de stoel."], "*fūq* is *op*."),
    ]),
    ("Vragen en wijzen", [
        mk(PL, "Hoe vraag je waar het station is?", ["فين كاينة المحطة؟", "منين المحطة؟", "شنو المحطة؟"], "*Waar?* is «فين».", x="فين"),
        mk(PL, "Wat is het verschil tussen «فين» en «منين»?", ["*waar* en *waarvandaan*", "*waarvandaan* en *waar*", "Er is geen verschil."], "«منين» bevat «من» (*van*).", x="فين"),
        iv(PL, "الدار ديالي ___ على المدرسة.", "Mijn huis is ver van de school.", ["بعيدة", "بعيد", "قريبة"], "«دار» is vrouwelijk; *ver van* is «بعيد على».", x="بعيد"),
        vv(PL, "Vul in:", [("naast mij", "حدايا", "ḥdāya"), ("naast jou", "حداك", "ḥdāk"), ("voor mij", "قدامي", "qəddāmi")], "Na een klinker *-ya*, na een medeklinker *-i*."),
        od(PL, "Het postkantoor is rechts, naast de apotheek.", "البوسطة على ليمن، حدا الفرماسيان.", "Eerst de richting, dan de plek ernaast."),
    ]),
    ("Vertalen", [
        an(PL, "السوارت داخل البلاكار.", "s-swārət dāxəl l-plākār.", ["de sleutels {zijn/liggen/zitten} {in/binnenin} de kast"], "«داخل» is *binnenin*.", x="داخل"),
        an(PL, "الولاد برا، ف الجردة.", "l-wlād bərra, f j-jərda.", ["de {kinderen/jongens} zijn buiten{,/} in de tuin"], "«برا» is *buiten*.", x="برا"),
        na(PL, "Waar is de bank? (geld)", "فين {/كاينة /كاين }البنكة", "*fīn l-bənka?*", x="بنكة"),
        na(PL, "Het boek ligt op tafel.", "الكتاب {فوق/على} الطبلة", "*l-ktāb fūq ṭ-ṭəbla*.", x="فوق"),
        na(PL, "Karim zit naast mij.", "كريم {حدايا/حدا مني}", "*Karīm ḥdāya*.", x="حدا"),
    ]),
    ("Zelf spreken", [spreek(PL, "Kijk om je heen en vertel hardop waar zes dingen zijn, elke keer met een ander voorzetsel. Leg daarna uit waar de dichtstbijzijnde winkel is.",
        """التيليفون فوق الطبلة والصاك تحت الكرسي. السرجم مورايا. | t-tilifūn fūq ṭ-ṭəbla u ṣ-ṣāk təḥt l-kursi. s-sərjəm mūrāya. | De telefoon ligt op tafel en de tas onder de stoel. Het raam is achter mij.
الحانوت قريب، حدا المدرسة، على ليمن. | l-ḥānūt qrīb, ḥda l-mədrāsa, ʿla l-īmən. | Het winkeltje is dichtbij, naast de school, rechts.""",
        ["Ik gebruikte zes verschillende voorzetsels.", "Ik gebruikte geen woord voor *ligt* of *staat*.", "Ik gebruikte één keer een uitgang, zoals *ḥdāya*.", "Ik zei links of rechts."],
        "Speel het ook als spel: de ander raadt welk ding je bedoelt.")]),
]
toets = [
    ko(V, "فين | waar\nقدام | voor\nليمن | rechts\nبلاصة | plek, plein"),
    mk(V, "Waar koop je medicijnen?", ["ف الفرماسيان", "ف البوسطة", "ف البنكة"], "*fərmāsyān* is de apotheek.", x="فرماسيان"),
    mk(PL, "Wat betekent «وسط المدينة»?", ["in het midden van de stad", "buiten de stad", "ver van de stad"], "*wəsṭ* is *midden*.", x="وسط"),
    mk(PL, "Hoe zeg je \"achter het huis\"?", ["مورا الدار", "قدام الدار", "حدا الدار"], "*mūra* is *achter*.", x="مورا"),
    mk(PL, "Wat betekent «قدامي»?", ["voor mij", "naast mij", "achter mij"], "*qəddām + i*.", x="قدام"),
    lu(PL, "الخبز ف الكوزينة، حدا التلاجة", "Waar is het brood?", ["naast de koelkast", "in de koelkast", "op de koelkast"], "*ḥda* is *naast*."),
    lu(PL, "المحطة بعيدة", "Wat hoor je?", ["Het station is ver.", "Het station is dichtbij.", "De bank is ver."], "*bʿīda*: ver."),
    iv(PL, "سلمى ___، ف الجردة.", "Salma is buiten, in de tuin.", ["برا", "داخل", "تحت"], "*bərra* is *buiten*.", x="برا"),
    vv(PL, "Vul in:", [("naast mij", "حدايا", "ḥdāya"), ("achter mij", "مورايا", "mūrāya"), ("voor jou", "قدامك", "qəddāmək")], "*-ya* na een klinker."),
    od(PL, "Waar zijn mijn sleutels? Ze liggen onder het kussen.", "فين السوارت ديالي؟ تحت المخدة.", "Kort antwoorden met alleen de plek."),
    an(PL, "الحانوت قريب من الدار.", "l-ḥānūt qrīb mən d-dār.", ["{het winkeltje/de winkel} is {dicht bij/dichtbij/vlak bij} {het/ons} huis"], "«قريب من» is *dicht bij*.", x="قريب"),
    na(PL, "Waar is de wc?", "فين {/كاين /كاينة }الطواليط", "*fīn ṭ-ṭwālīṭ?* Een onmisbare zin.", x="فين"),
    na(PL, "De kat zit onder de bank.", "القط تحت السداري", "*l-qəṭṭ təḥt s-sdāri*.", x="تحت"),
]
les(1, 2, "L15", "Waar ligt het?", "Plaatsen en voorzetsels", ["vragen waar iets of iemand is.", "zeggen waar iets ligt, staat of zit.", "een eenvoudige plek in de stad aanwijzen."], wd, gr, oef, toets)

# ───────────────────────────── L16 ─────────────────────────────
wd = woorden(1, 2, "L16", """
لون | lūn | kleur | zelfstandig naamwoord | Meer kleuren: «ألوان» (*alwān*).
حمر | ḥmər | rood | bijvoeglijk naamwoord | Vrouwelijk: «حمرة» (*ḥəmra*). | أحمر
زرق | zrəq | blauw | bijvoeglijk naamwoord | Vrouwelijk: «زرقة» (*zərqa*). | أزرق
خضر | xḍər | groen | bijvoeglijk naamwoord | Vrouwelijk: «خضرة» (*xəḍra*). | أخضر
صفرة | ṣəfra | geel (vrouwelijk) | bijvoeglijk naamwoord | Mannelijk: «صفر» (*ṣfər*), geschreven als het getal nul. | صفراء
كحل | kḥəl | zwart | bijvoeglijk naamwoord | Vrouwelijk: «كحلة» (*kəḥla*). | أكحل
بيض | byəḍ | wit | bijvoeglijk naamwoord | Vrouwelijk: «بيضة» (*bīḍa*). | أبيض
قهوي | qəhwi | bruin | bijvoeglijk naamwoord | Letterlijk: *koffie-achtig*.
رمادي | rmādi | grijs | bijvoeglijk naamwoord | Van *as*. | گري
ليموني | līmūni | oranje | bijvoeglijk naamwoord | Van *sinaasappel*. | ليمونى
وردي | wərdi | roze | bijvoeglijk naamwoord | Van *roos*. | روز
بنفسجي | bənfsəji | paars | bijvoeglijk naamwoord | Van *viooltje*. | موڤ
فاتح | fātəḥ | licht (van kleur) | bijvoeglijk naamwoord
غامق | ġāməq | donker (van kleur) | bijvoeglijk naamwoord | | مغلوق
ملون | mləwwən | gekleurd, kleurig | bijvoeglijk naamwoord
وردة | wərda | roos;bloem | zelfstandig naamwoord
سما | sma | lucht, hemel | zelfstandig naamwoord | Vrouwelijk. | سماء
شجرة | šəjra | boom | zelfstandig naamwoord | | سجرة
قهوة | qəhwa | koffie;café | zelfstandig naamwoord
ليمون | līmūn | sinaasappels | zelfstandig naamwoord | Let op: geen citroenen! Die heten «حامض» (*ḥāməḍ*).
""")
gr = [
    gram("De zes basiskleuren",
        vb("""الباب حمر. | l-bāb ḥmər. | De deur is rood.
الطوموبيل حمرة. | ṭ-ṭumubīl ḥəmra. | De auto is rood.
السما زرقة اليوم. | s-sma zərqa l-yūm. | De lucht is vandaag blauw."""),
        tekst("De zes basiskleuren hebben allemaal hetzelfde ritme: twee medeklinkers, ə, medeklinker. Bij een vrouwelijk ding verspringt de ə naar voren:"),
        tabel(["Mannelijk", "Vrouwelijk", "Nederlands"], [
            ["حمر|ḥmər", "حمرة|ḥəmra", "rood"], ["زرق|zrəq", "زرقة|zərqa", "blauw"], ["خضر|xḍər", "خضرة|xəḍra", "groen"], ["صفر|ṣfər", "صفرة|ṣəfra", "geel"], ["كحل|kḥəl", "كحلة|kəḥla", "zwart"], ["بيض|byəḍ", "بيضة|bīḍa", "wit"]], [0, 1]),
        waarom("Zeg *ḥmər* en daarna *ḥmər-a*. Drie medeklinkers op een kluitje, *ḥmra*, krijg je niet uitgesproken, dus springt de ə een plek naar voren: *ḥəm-ra*. Straks, bij werkwoorden, gebeurt precies hetzelfde: *ktəb → kətbi*."),
        letop("*Wit* wijkt af: «بيضة» is *bīḍa* met een lange ī. «بيضة» kan ook *een ei* betekenen; de zin maakt het duidelijk.")),
    gram("Koffiebruin en sinaasappeloranje",
        vb("""الشعر ديالها قهوي. | š-šʿər dyālha qəhwi. | Haar haar is bruin.
جاكيطة وردية | jākīṭa wərdiyya | een roze jas
زرق فاتح، زرق غامق | zrəq fātəḥ, zrəq ġāməq | lichtblauw, donkerblauw"""),
        tekst("De andere kleuren zijn genoemd naar een **ding** met die kleur, met de *-i* die je kent van «مغربي»:"),
        tabel(["Ding", "Kleur", "Nederlands"], [["قهوة|qəhwa", "قهوي|qəhwi", "bruin (koffie)"], ["ليمون|līmūn", "ليموني|līmūni", "oranje (sinaasappel)"], ["وردة|wərda", "وردي|wərdi", "roze (roos)"]], [0, 1]),
        waarom("Het Nederlands doet dit ook: *oranje, roze, violet*. Omdat het herkomstwoorden zijn, volgen ze de regel van les 3: vrouwelijk op *-iyya*: *qəhwiyya*, *wərdiyya*. In snelle spraak blijft de *-i* vaak ook bij vrouwelijke dingen staan."),
        letop("*Licht* en *donker* zet je achter de kleur: «خضر غامق» is *donkergroen*.")),
    gram("Vragen naar een kleur",
        vb("""شنو اللون ديال الطوموبيل؟ | šnu l-lūn dyāl ṭ-ṭumubīl? | Welke kleur heeft de auto?
الجاكيطة الكحلة ديالي. | j-jākīṭa l-kəḥla dyāli. | De zwarte jas is van mij."""),
        tekst("Je vraagt letterlijk *wat is de kleur van…* Wil je zeggen *de zwarte jas*, dan krijgen beide woorden een lidwoord, precies zoals bij «الدار الكبيرة»."),
        waarom("Een kleur is gewoon een bijvoeglijk naamwoord. Alles uit les 7 geldt dus: achter het woord, *-a* bij vrouwelijk, en twee keer *l-* bij *de … -e*.")),
    gram("Gesprek: een jas kopen",
        vb("""واش كاينة هادي ب لون آخر؟ | wāš kāyna hādi b lūn āxur? | Is deze er in een andere kleur?
إييه، كاينة الحمرة والكحلة. | iyyəh, kāyna l-ḥəmra u l-kəḥla. | Ja, er is een rode en een zwarte.
والزرقة؟ | u z-zərqa? | En de blauwe?
الزرقة ما كايناش. | z-zərqa ma kāynāš. | De blauwe is er niet.
ماشي مشكل. الحمرة زوينة بزاف. | māši muškil. l-ḥəmra zwīna bəzzāf. | Geen probleem. De rode is heel mooi."""),
        letop("«الحمرة» alleen is al *de rode*. Je hoeft *jas* niet te herhalen. «آخر» (*āxur*) is *andere*.")),
]
oef = [
    ("Kleuren herkennen", [
        ko(C, "حمر | rood\nزرق | blauw\nخضر | groen\nكحل | zwart\nبيض | wit"),
        ko(C, "قهوي | bruin\nرمادي | grijs\nليموني | oranje\nوردي | roze\nبنفسجي | paars"),
        mk(C, "Welke kleur heeft de zon op een kindertekening?", ["صفرة", "زرقة", "كحلة"], "«شمس» is vrouwelijk: *ṣəfra*, geel.", x="صفرة"),
        mk(V, "Wat koop je als je «ليمون» koopt?", ["sinaasappels", "citroenen", "bloemen"], "Citroenen heten *ḥāməḍ*.", x="ليمون"),
        lu(C, "رمادي", "Wat hoor je?", ["grijs", "roze", "oranje"], "Je hoorde «رمادي» (*rmādi*)."),
    ]),
    ("Mannelijk en vrouwelijk", [
        vv(C, "Geef de vrouwelijke vorm:", [("حمر", "حمرة", "ḥəmra"), ("زرق", "زرقة", "zərqa"), ("كحل", "كحلة", "kəḥla"), ("خضر", "خضرة", "xəḍra")], "De ə springt naar voren en er komt *-a* achter."),
        iv(C, "الشجرة ___.", "De boom is groen.", ["خضرة", "خضر", "الخضرة"], "«شجرة» is vrouwelijk.", x="شجرة"),
        iv(C, "السباط ديالي ___.", "Mijn schoenen zijn zwart.", ["كحل", "كحلة", "بيض"], "«سباط» is in het Darija mannelijk enkelvoud.", x="كحل"),
        iv(C, "عندي طوموبيل ___.", "Ik heb een witte auto.", ["بيضة", "بيض", "صفر"], "«طوموبيل» is vrouwelijk: *bīḍa*.", x="بيض"),
        mk(C, "Waarom heet bruin «قهوي»?", ["Het komt van *koffie*.", "Het komt van *hout*.", "Het komt van *brood*."], "«قهوة» + *-i*.", x="قهوي"),
    ]),
    ("Zinnen bouwen", [
        od(C, "De blauwe jas is van mijn zus.", "الجاكيطة الزرقة ديال ختي.", "Twee keer het lidwoord, dan de bezitter."),
        od(C, "Welke kleur heeft jouw huis?", "شنو اللون ديال دارك؟", "*Wat is de kleur van…*"),
        mk(C, "Hoe zeg je \"donkergroen\"?", ["خضر غامق", "غامق خضر", "خضر فاتح"], "*ġāməq* (donker) staat achter de kleur.", x="غامق"),
        lu(C, "الوردة الحمرة", "Wat hoor je?", ["de rode roos", "De roos is rood.", "de roze roos"], "Twee keer het lidwoord: *de rode*."),
    ]),
    ("Vertalen", [
        an(C, "الباب بيض والسرجم زرق.", "l-bāb byəḍ u s-sərjəm zrəq.", ["de deur is wit en het raam is blauw", "de deur is wit en het raam blauw"], "Beide woorden zijn mannelijk.", x="زرق"),
        an(C, "عندها جاكيطة ملونة.", "ʿəndha jākīṭa mləwwna.", ["{zij/ze} heeft een {gekleurde/kleurige/kleurrijke} jas"], "*mləwwən → mləwwna*.", x="ملون"),
        na(C, "De lucht is blauw.", "السما زرقة", "*s-sma zərqa*.", x="سما"),
        na(C, "de rode deur", "الباب الحمر", "*l-bāb l-ḥmər*.", x="حمر"),
        na(C, "Mijn telefoon is zwart.", "التيليفون ديالي كحل", "*t-tilifūn dyāli kḥəl*.", x="كحل"),
    ]),
    ("Zelf spreken", [spreek(C, "Beschrijf hardop wat je vandaag draagt en noem de kleur van minstens vijf dingen in je kamer.",
        """السباط ديالي بيض والجاكيطة ديالي زرقة. | ṣ-ṣəbbāṭ dyāli byəḍ u j-jākīṭa dyāli zərqa. | Mijn schoenen zijn wit en mijn jas is blauw.
الطبلة قهوية، الحيط بيض، والمخدة ليمونية. | ṭ-ṭəbla qəhwiyya, l-ḥīṭ byəḍ, u l-mxədda līmūniyya. | De tafel is bruin, de muur is wit en het kussen is oranje.""",
        ["Ik noemde de kleur van wat ik draag.", "Ik noemde vijf dingen in de kamer.", "Ik gebruikte *-a* bij vrouwelijke dingen.", "Ik gebruikte minstens één kleur op *-i*."],
        "Kijk bij elk ding eerst of het op *-a* eindigt.")]),
]
toets = [
    ko(C, "زرق | blauw\nخضر | groen\nقهوي | bruin\nرمادي | grijs\nوردي | roze"),
    mk(V, "Wat betekent «لون»?", ["kleur", "lucht", "bloem"], "*lūn*, meervoud *alwān*.", x="لون"),
    mk(C, "Wat past: \"l-qəhwa …\" (zwart)?", ["كحلة", "كحل", "كحلي"], "«قهوة» is vrouwelijk: *zwarte koffie*.", x="قهوة"),
    mk(C, "Wat betekent «زرق فاتح»?", ["lichtblauw", "donkerblauw", "blauw en wit"], "*fātəḥ* is *licht*.", x="فاتح"),
    mk(C, "Van welk ding komt de kleur «ليموني»?", ["sinaasappel", "roos", "koffie"], "*līmūn* + *-i*.", x="ليموني"),
    lu(C, "الجاكيطة ديالو خضرة", "Wat hoor je?", ["Zijn jas is groen.", "Haar jas is groen.", "Zijn jas is geel."], "*dyālu … xəḍra*."),
    lu(C, "كلب بيض", "Wat hoor je?", ["een witte hond", "een zwarte hond", "De hond is klein."], "*byəḍ* is *wit*."),
    iv(C, "الشمس ___.", "De zon is geel.", ["صفرة", "صفر", "بيض"], "«شمس» is vrouwelijk.", x="صفرة"),
    vv(C, "Geef de vrouwelijke vorm:", [("بيض", "بيضة", "bīḍa"), ("حمر", "حمرة", "ḥəmra"), ("قهوي", "قهوية", "qəhwiyya")], "*-a*, en bij herkomstkleuren *-iyya*."),
    od(C, "Mijn vader heeft een zwarte auto.", "با عندو طوموبيل كحلة.", "Kleur achteraan, vrouwelijk."),
    an(C, "شنو اللون ديال السباط؟", "šnu l-lūn dyāl ṣ-ṣəbbāṭ?", ["{wat is/welke is} de kleur van de schoenen?", "welke kleur {hebben/zijn} de schoenen?"], "*Wat is de kleur van…*", x="لون"),
    na(C, "een rode bloem", "وردة حمرة", "*wərda ḥəmra*.", x="وردة"),
    na(C, "De deur is groen.", "الباب خضر", "*l-bāb xḍər*.", x="خضر"),
]
les(1, 2, "L16", "Kleuren", "Dingen op kleur beschrijven", ["de kleuren noemen en verstaan.", "een kleur laten passen bij een mannelijk of vrouwelijk ding.", "vragen welke kleur iets heeft."], wd, gr, oef, toets)

# ───────────────────────────── H04 ─────────────────────────────
gr = [
    gram("Overzicht: wat je nu kunt",
        tabel(["Je wilt zeggen…", "Darija", "Les"], [
            ["van wie iets is", "الكتاب ديالي|l-ktāb dyāli", "L13"], ["van wie? (vraag)", "ديالمن هادا؟|dyālmən hāda?", "L13"], ["dat iets er is", "كاين الما|kāyn l-ma", "L14"], ["dat iets er niet is", "ما كاينش الما|ma kāynš l-ma", "L14"],
            ["waar iets is", "فوق الطبلة|fūq ṭ-ṭəbla", "L15"], ["welke kleur iets heeft", "الباب حمر|l-bāb ḥmər", "L16"]], [1]),
        waarom("Je kunt nu drie soorten *niet* uit elkaar houden: «ماشي» (*het is geen…*), «ما عنديش» (*ik heb geen…*) en «ما كاينش» (*er is geen…*). De laatste twee zijn dezelfde sandwich.")),
    gram("Een volledig gesprek",
        vb("""أ يوسف، فين الجاكيطة ديالي؟ | a Yūsəf, fīn j-jākīṭa dyāli? | Youssef, waar is mijn jas?
شنو اللون ديالها؟ | šnu l-lūn dyālha? | Welke kleur heeft hij?
زرقة. ما كايناش ف البلاكار. | zərqa. ma kāynāš f l-plākār. | Blauw. Hij hangt niet in de kast.
كاينة وحدة زرقة ف الصالون، فوق السداري. | kāyna wəḥda zərqa f ṣ-ṣālūn, fūq s-sdāri. | Er ligt een blauwe in de woonkamer, op de bank.
لا، هديك ديال ختي. | la, hadīk dyāl xti. | Nee, die is van mijn zus.
واش هادي؟ مورا الباب! | wāš hādi? mūra l-bāb! | Is het deze? Achter de deur!
إييه، ديالي! شكرا. | iyyəh, dyāli! šukran. | Ja, van mij! Dank je.""")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "بزطام | portemonnee\nدروج | trap\nبوسطة | postkantoor\nشجرة | boom\nتلفازة | televisie"),
        ko(V, "نضاضر | bril\nسطح | dakterras\nقنت | hoek\nسما | lucht\nجيران | buren"),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["محطة", "تحت", "مورا"], "«محطة» is een station; de andere twee zijn voorzetsels.", x="محطة"),
        lu(V, "بيت النعاس", "Wat hoor je?", ["slaapkamer", "badkamer", "woonkamer"], "Je hoorde *bīt n-nʿās*."),
    ]),
    ("De juiste vorm", [
        vv(Y, "Van wie?", [("van mij", "ديالي", "dyāli"), ("van hem", "ديالو", "dyālu"), ("van ons", "ديالنا", "dyālna"), ("van hen", "ديالهم", "dyālhum")], "*-i, -u, -na, -hum*."),
        iv(KN, "___ محطة قريبة من هنا؟", "Is er een station dicht bij hier?", ["كاينة", "كاين", "كاينين"], "«محطة» is vrouwelijk.", x="محطة"),
        iv(C, "الزربية ___ زوينة.", "Het rode tapijt is mooi.", ["الحمرة", "حمرة", "الحمر"], "*Het rode tapijt*: twee keer het lidwoord, vrouwelijk.", x="زربية"),
        mk(KN, "Welke zin betekent \"Er is geen koffie\"?", ["ما كايناش القهوة", "ماشي قهوة", "هادي ماشي القهوة"], "*Er is geen*: *ma kāynāš* bij een vrouwelijk woord.", x="قهوة"),
    ]),
    ("Zinnen bouwen", [
        od(PL, "Jouw sleutels liggen op tafel, naast de telefoon.", "السوارت ديالك فوق الطبلة، حدا التيليفون.", "Bezit, dan twee keer een plek."),
        od(KN, "Er zijn twee stoelen in de tuin.", "كاينين جوج كراسا ف الجردة.", "*Er zijn* + aantal + ding + plaats."),
        iv(Y, "هادا الپاسپور ___ سلمى.", "Dit is het paspoort van Salma.", ["ديال", "ديالها", "عند"], "Vóór een naam: «ديال».", x="ديال"),
        iv(PL, "البنكة ___ البوسطة والفرماسيان.", "De bank is tussen het postkantoor en de apotheek.", ["بين", "تحت", "فوق"], "Twee plaatsen met «و»: *tussen*.", x="بين"),
    ]),
    ("Vertalen", [
        an(PL, "فين الشارجور ديالي؟ مورا التلفازة.", "fīn š-šarjūr dyāli? mūra t-təlfāza.", ["waar is mijn oplader? achter de {televisie/tv}"], "«مورا» is *achter*.", x="شارجور"),
        an(C, "الدار البيضة حدا الجامع ديال الجيران.", "d-dār l-bīḍa ḥda j-jāməʿ dyāl j-jīrān.", ["het witte huis naast de moskee is van de buren"], "«الدار البيضا» is ook de volledige naam van Casablanca: *het witte huis*.", x="بيض"),
        na(Y, "Is dit jouw tas?", "{واش /}{هادا/هدا} {هو /}الصاك ديالك", "*wāš hāda ṣ-ṣāk dyālək?*", x="ديالك"),
        na(KN, "Er is geen koelkast.", "{ما كايناش/ما كاينش} {التلاجة/تلاجة}", "*ma kāynāš t-təllāja*.", x="تلاجة"),
        na(PL, "Waar is het station?", "فين {/كاينة /كاين }المحطة", "*fīn l-məḥəṭṭa?*", x="محطة"),
    ]),
    ("Zelf spreken", [spreek(D, "Beschrijf hardop je favoriete kamer van minstens acht zinnen: wat er is, waar het staat, welke kleur het heeft en van wie het is.",
        """البيت ديالي صغير وزوين. كاينة ناموسية حدا السرجم. | l-bīt dyāli ṣġīr u zwīn. kāyna nāmūsiyya ḥda s-sərjəm. | Mijn kamer is klein en mooi. Er staat een bed naast het raam.
الزربية حمرة، والحيط رمادي فاتح. التلفازة ماشي ديالي، ديال خويا. | z-zərbiyya ḥəmra, u l-ḥīṭ rmādi fātəḥ. t-təlfāza māši dyāli, dyāl xūya. | Het tapijt is rood en de muur is lichtgrijs. De televisie is niet van mij, maar van mijn broer.""",
        ["Ik gebruikte *kāyn(a)* minstens drie keer.", "Ik gebruikte drie verschillende voorzetsels.", "Ik noemde drie kleuren in de juiste vorm.", "Ik zei van twee dingen van wie ze zijn."],
        "Lukt het zonder te spieken? Dan ben je klaar voor blok 5.")]),
]
toets = [
    ko(V, "حوايج | kleren\nفرماسيان | apotheek\nبرطمة | appartement\nبعيد | ver"),
    mk(Y, "Hoe zeg je \"zijn werk\"?", ["الخدمة ديالو", "خدمة ديالها", "الخدمة ديالي"], "Lidwoord + ding + *dyālu*.", x="ديالو"),
    mk(Y, "Bij welk woord gebruik je een uitgang in plaats van *dyāl*?", ["خت", "تيليفون", "مگانة"], "Familie: *xti*.", x="ختي"),
    mk(KN, "Wat past: \"… jūj ḥwānət\" (twee winkeltjes)?", ["كاينين", "كاين", "كاينة"], "Meer dan één.", x="كاينين"),
    mk(PL, "Wat betekent «على ليسر»?", ["links", "rechts", "in de hoek"], "*l-īsər* is *links*.", x="ليسر"),
    lu(C, "السباط الكحل ديالي", "Wat hoor je?", ["De zwarte schoenen zijn van mij.", "De zwarte schoenen zijn van jou.", "Mijn schoenen zijn wit."], "*l-kḥəl dyāli*."),
    lu(PL, "الصاك تحت الطبلة", "Wat hoor je?", ["De tas ligt onder de tafel.", "De tas ligt op de tafel.", "De tas ligt naast de tafel."], "*təḥt* is *onder*."),
    iv(KN, "سلمى ___ اليوم.", "Salma is er vandaag niet.", ["ما كايناش", "ما كاينش", "ماشي"], "Eén vrouw, niet aanwezig.", x="ما كاينش"),
    iv(C, "عندنا كوزينة ___.", "Wij hebben een gele keuken.", ["صفرة", "صفر", "الصفرة"], "Vrouwelijk, zonder lidwoord.", x="صفرة"),
    vv(C, "Geef de vrouwelijke vorm:", [("كحل", "كحلة", "kəḥla"), ("زرق", "زرقة", "zərqa"), ("بعيد", "بعيدة", "bʿīda")], "Met *-a*."),
    od(PL, "Het postkantoor is dicht bij de school.", "البوسطة قريبة من المدرسة.", "«قريب» past zich aan «بوسطة» aan."),
    an(Y, "واش هادو النضاضر ديالك؟", "wāš hādu n-nḍāḍər dyālək?", ["is {dit/deze/dat} {jouw/je} bril?", "is deze bril van jou?"], "«نضاضر» is meervoud in het Darija.", x="نضاضر"),
    na(KN, "Is er een balkon?", "{واش /}كاين {البالكون/بالكون/شي بالكون}", "*wāš kāyn l-bālkūn?*", x="بالكون"),
    na(Y, "Het is van mijn zus.", "{/هو /هادا /هادي /هي }ديال {ختي/أختي}", "*dyāl xti*.", x="ديال"),
]
les(1, 2, "H04", "Herhaling blok 4", "Bezit, het huis, plaats en kleur", ["zeggen van wie iets is.", "beschrijven wat er is en waar het staat.", "kleuren gebruiken in de juiste vorm."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 13 tot en met 16 in je flashcards; hieronder komen ze door elkaar terug.")
