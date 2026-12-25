"""Darija, jaar 1 periode 3 blok 7: L25 t/m L28 en H07.  Gebruik: py tools/darija/p3_blok7.py (na werkwoorden_p3.py)"""
from dlib import *
tags(da_verleden="Verleden tijd", da_niet_verleden="Verleden tijd ontkennen", da_vroeger="Vroeger: was en had", da_vertellen="Een gebeurtenis vertellen")
V, D, Q, TD = "da-woorden", "da-gesprek", "da-vragen", "da-tijd"
VT, NV, VR, VE = "da-verleden", "da-niet-verleden", "da-vroeger", "da-vertellen"

# ───────────────────────────── L25 ─────────────────────────────
wd = woorden(1, 3, "L25", """
كتبت | ktəbt | ik schreef;ik heb geschreven | werkwoord
شربت | šrəbt | ik dronk;ik heb gedronken | werkwoord
خدمت | xdəmt | ik werkte;ik heb gewerkt | werkwoord
خرجت | xrəjt | ik ging de deur uit;ik ben weggegaan | werkwoord
رجعت | rjəʿt | ik kwam terug;ik ben teruggekomen | werkwoord
فطرت | fṭərt | ik ontbeet;ik heb ontbeten | werkwoord
نعست | nʿəst | ik sliep;ik heb geslapen | werkwoord
لعبت | lʿəbt | ik speelde;ik heb gespeeld | werkwoord
سمعت | sməʿt | ik hoorde;ik heb gehoord | werkwoord
هضرت | hḍərt | ik praatte;ik heb gepraat | werkwoord
وصلت | wṣəlt | ik kwam aan;ik ben aangekomen | werkwoord
ركبت | rkəbt | ik stapte in;ik ben ingestapt | werkwoord | Ook voor opstappen, bijvoorbeeld op een fiets.
هاد الصباح | had ṣ-ṣbāḥ | vanochtend | uitdrukking
البارح ف الليل | l-bārəḥ f l-līl | gisteravond, vannacht | uitdrukking
أول البارح | uwwəl l-bārəḥ | eergisteren | bijwoord | In snelle spraak: *wəl-l-bārəḥ*. | ولبارح;اول البارح
السيمانة اللي فاتت | s-sīmāna lli fātət | vorige week | uitdrukking | Letterlijk: *de week die voorbijging*.
هادي يومين | hādi yūmayn | twee dagen geleden | uitdrukking
أول مرة | uwwəl mərra | de eerste keer | uitdrukking | | اول مرة
طوبيس | ṭūbīs | bus | zelfstandig naamwoord | | توبيس
تران | trān | trein | zelfstandig naamwoord | | قطار
رسالة | risāla | brief, bericht | zelfstandig naamwoord | Voor een appje hoor je ook «ميساج» (*mīsāj*). | ميساج
خبار | xbār | nieuws | zelfstandig naamwoord | | أخبار
""")
gr = [
    gram("Gisteren: de persoon verhuist naar achteren",
        vb("""البارح خدمت بزاف. | l-bārəḥ xdəmt bəzzāf. | Gisteren heb ik veel gewerkt.
سلمى كتبات رسالة. | Salma kətbat risāla. | Salma heeft een brief geschreven.
كريم خرج بكري. | Karīm xrəj bəkri. | Karim is vroeg weggegaan."""),
        tekst("In de verleden tijd vallen *ka-* en de persoonsletter vooraan weg. De persoon staat nu **achteraan**:"),
        tabel(["Wie", "Verleden", "Nederlands"], [
            ["ik", "كتبت|ktəbt", "ik schreef"], ["jij (man en vrouw)", "كتبتي|ktəbti", "jij schreef"], ["hij", "كتب|ktəb", "hij schreef"], ["zij", "كتبات|kətbat", "zij schreef"]], [1]),
        waarom("Je kent deze uitgangen al van «بغيت»: *bġīt, bġīti, bġa, bġāt*. Het Darija heeft twee systemen: **vooraan** bij wat bezig is (*ka-n-ktəb*) en **achteraan** bij wat af is (*ktəb-t*). Aan de plek van de persoon hoor je dus meteen of iets klaar is."),
        letop("*Hij* heeft geen uitgang: «كتب» is de kale stam. Daarom staat een werkwoord in een woordenboek altijd in de *hij*-vorm van het verleden.")),
    gram("Eén jij, en een zij met een sprong",
        vb("""فين خدمتي البارح؟ | fīn xdəmti l-bārəḥ? | Waar heb je gisteren gewerkt?
مي شربات أتاي. | mmi šərbat atāy. | Mijn moeder heeft thee gedronken."""),
        tabel(["Hij", "Zij", "Nederlands"], [
            ["شرب|šrəb", "شربات|šərbat", "drinken"], ["خرج|xrəj", "خرجات|xərjat", "weggaan"], ["نعس|nʿəs", "نعسات|nəʿsat", "slapen"], ["رجع|rjəʿ", "رجعات|rəjʿat", "terugkomen"]], [0, 1]),
        tekst("*Jij* krijgt **-ti**, of je nu tegen een man of een vrouw praat. Bij *zij* komt er **-at** achter en springt de ə naar voren."),
        waarom("In het heden maakt het Darija wel verschil: *katktəb* tegen een man, *katkətbi* tegen een vrouw. In het verleden is die *-i* voor iedereen gaan gelden. Dat is een vorm minder om te leren. De ə-sprong ken je: hij gebeurt zodra er een klinker achter komt."),
        letop("Verwar *-t* (ik) en *-ti* (jij) niet: «خدمت» is *ik werkte*, «خدمتي» *jij werkte*.")),
    gram("Wanneer was het?",
        vb("""هاد الصباح فطرت مع ختي. | had ṣ-ṣbāḥ fṭərt mʿa xti. | Vanochtend heb ik met mijn zus ontbeten.
وصلت هادي يومين. | wṣəlt hādi yūmayn. | Ik ben twee dagen geleden aangekomen."""),
        tekst("*Geleden* is «هادي» en het staat **vóór** de tijd: «هادي يومين» (*twee dagen geleden*), «هادي ساعة» (*een uur geleden*). *Vorige* zeg je met «اللي فاتت»: *die voorbijging*."),
        waarom("«هادي» is *dit is*, dezelfde die je bij de klok gebruikt. «هادي يومين» is dus *het is twee dagen (her)*. Zo begrijp je ook «شحال هادي؟»: *hoe lang geleden?*"),
        letop("Het Nederlands heeft *ik werkte* en *ik heb gewerkt*. In het Darija is dat allebei «خدمت». Je hoeft niet te kiezen.")),
    gram("Gesprek: wat deed je gisteren?",
        vb("""شنو درتي البارح؟ | šnu dərti l-bārəḥ? | Wat heb je gisteren gedaan?
خدمت حتى للستة، ومن بعد رجعت للدار. | xdəmt ḥtta l-s-sətta, u mən bəʿd rjəʿt l-d-dār. | Ik heb tot zes uur gewerkt en daarna ben ik naar huis gegaan.
وخوك؟ | u xūk? | En je broer?
خويا لعب الكورة ومن بعد نعس. ونتي؟ | xūya lʿəb l-kūra u mən bəʿd nʿəs. u nti? | Mijn broer heeft gevoetbald en is daarna gaan slapen. En jij?
خرجت مع صاحبتي. شربنا القهوة. | xrəjt mʿa ṣāḥəbti. šrəbna l-qəhwa. | Ik ben met mijn vriendin op stap geweest. We hebben koffie gedronken.
مزيان! | məzyān! | Leuk!"""),
        letop("«درتي» komt van «دار» (doen). De korte klinker leer je in les 30; onthoud nu de vraag «شنو درتي؟» als geheel.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "خدمت | ik werkte\nرجعت | ik kwam terug\nنعست | ik sliep\nوصلت | ik kwam aan\nركبت | ik stapte in"),
        ko(V, "طوبيس | bus\nتران | trein\nرسالة | brief\nخبار | nieuws\nأول مرة | de eerste keer"),
        lu(V, "أول البارح", "Wat hoor je?", ["eergisteren", "gisteren", "gisteravond"], "Je hoorde «أول البارح» (*uwwəl l-bārəḥ*)."),
        mk(V, "Wat betekent «هادي يومين»?", ["twee dagen geleden", "over twee dagen", "twee dagen lang"], "«هادي» + tijd is *geleden*.", x="هادي يومين"),
    ]),
    ("De uitgang", [
        vt(VT, "Zet «كتب» (schrijven) in de verleden tijd:", "kteb", "ana nta huwa hiya", "*-t, -ti, niets, -at*."),
        vt(VT, "Zet «خرج» (weggaan) in de verleden tijd:", "khrej", "ana nta hiya", "Bij *zij* springt de ə: *xərjat*."),
        iv(VT, "البارح أنا ___ بكري.", "Gisteren ging ik vroeg slapen.", ["نعست", "نعس", "كاننعس"], "Ik: *-t* achteraan.", x="نعست"),
        iv(VT, "مي ___ القهوة هاد الصباح.", "Mijn moeder heeft vanochtend koffie gedronken.", ["شربات", "شرب", "شربتي"], "Zij: *-at*.", x="شربت"),
        mk(VT, "Wie bedoel je met «رجعتي»?", ["jij (man of vrouw)", "alleen een vrouw", "ik"], "*-ti* is voor iedereen *jij*.", x="رجعت"),
        lu(VT, "سمع الخبار", "Wat hoor je?", ["Hij heeft het nieuws gehoord.", "Ik heb het nieuws gehoord.", "Hij hoort het nieuws."], "Geen uitgang: *hij*. Geen *ka-*: verleden."),
    ]),
    ("Nu of gisteren?", [
        mk(VT, "Welke zin gaat over gisteren?", ["لعبت الكورة", "كانلعب الكورة", "كاتلعب الكورة"], "De persoon staat achteraan.", x="لعبت"),
        iv(VT, "كل نهار ___ مع التمنية.", "Elke dag ga ik om acht uur weg.", ["كانخرج", "خرجت", "خرج"], "*Elke dag* is heden: *kan-*.", x="كانخرج"),
        iv(VT, "السيمانة اللي فاتت ___ التران.", "Vorige week heb ik de trein genomen.", ["ركبت", "كانركب", "ركبتي"], "Vorige week is voorbij.", x="ركبت"),
        od(VT, "Vanochtend ontbeet ik met mijn vader.", "هاد الصباح فطرت مع با.", "Tijd, werkwoord, met wie.", ["فطرت مع با. هاد الصباح"]),
        od(Q, "Waar heb je gisteren gewerkt?", "فين خدمتي البارح؟", "Vraagwoord, werkwoord, tijd."),
    ]),
    ("Vertalen", [
        an(VT, "ختي رجعات معطلة البارح ف الليل.", "xti rəjʿat mʿəṭṭla l-bārəḥ f l-līl.", ["mijn {zus/zusje} {kwam/is} {gisteravond/gisteren} laat {terug/thuis/teruggekomen/thuisgekomen}", "mijn {zus/zusje} is gisteravond laat thuis gekomen"], "*-at*: zij.", x="البارح ف الليل"),
        an(VT, "واش سمعتي الخبار؟", "wāš sməʿti l-xbār?", ["heb {je/jij} het nieuws gehoord?", "hoorde {je/jij} het nieuws?"], "*-ti*: jij.", x="خبار"),
        na(VT, "Ik heb thee gedronken.", "{/أنا }شربت {أتاي/الشاي}", "*šrəbt atāy*.", x="شربت"),
        na(VT, "Hij is vroeg weggegaan.", "{/هو }خرج بكري", "*xrəj bəkri*.", x="خرجت"),
        na(VT, "Ik heb een brief geschreven.", "{/أنا }كتبت {رسالة/شي رسالة/واحد الرسالة}", "*ktəbt risāla*.", x="كتبت"),
    ]),
    ("Zelf spreken", [spreek(VT, "Vertel hardop wat je gisteren deed, van opstaan tot slapen, in minstens acht zinnen. Vertel daarna drie dingen die iemand anders deed.",
        """البارح فطرت مع السبعة وخرجت مع التمنية. | l-bārəḥ fṭərt mʿa s-səbʿa u xrəjt mʿa t-tmənya. | Gisteren heb ik om zeven uur ontbeten en ben ik om acht uur weggegaan.
خدمت حتى للخمسة. ختي طيبات العشا ومن بعد نعست. | xdəmt ḥtta l-l-xəmsa. xti ṭəyybat l-ʿša u mən bəʿd nʿəst. | Ik heb tot vijf uur gewerkt. Mijn zus heeft het avondeten gekookt en daarna ben ik gaan slapen.""",
        ["Ik gebruikte zes werkwoorden met *-t*.", "Ik zei niet per ongeluk *kan-*.", "Ik gebruikte *hij* (geen uitgang) of *zij* (*-at*).", "Ik noemde minstens twee tijden."],
        "Houd een week lang elke avond een dagboek bij van drie gesproken zinnen.")]),
]
toets = [
    ko(V, "فطرت | ik ontbeet\nسمعت | ik hoorde\nهضرت | ik praatte\nخرجت | ik ging de deur uit"),
    mk(V, "Wat betekent «السيمانة اللي فاتت»?", ["vorige week", "volgende week", "elke week"], "*De week die voorbijging*.", x="السيمانة اللي فاتت"),
    mk(VT, "Hoe zeg je \"jij schreef\" tegen een vrouw?", ["كتبتي", "كاتكتبي", "كتبات"], "*-ti*, net als tegen een man.", x="كتبت"),
    mk(VT, "Welke vorm is \"zij werkte\"?", ["خدمات", "خدم", "خدمت"], "*-at* met de ə-sprong: *xədmat*.", x="خدمت"),
    mk(VT, "Waaraan herken je de verleden tijd?", ["de persoon staat achteraan", "aan *ka-*", "aan «ما»"], "*ktəb-t*, niet *ka-n-ktəb*."),
    lu(VT, "وصلتي بكري", "Wat hoor je?", ["Jij kwam vroeg aan.", "Ik kwam vroeg aan.", "Zij kwam vroeg aan."], "*-ti*: jij."),
    lu(VT, "ركبات ف الطوبيس", "Wat hoor je?", ["Zij stapte in de bus.", "Hij stapte in de bus.", "Zij stapte in de trein."], "*-at* en «الطوبيس»."),
    iv(VT, "كريم ___ مع الجيران البارح.", "Karim praatte gisteren met de buren.", ["هضر", "هضرت", "كايهضر"], "Hij: geen uitgang.", x="هضرت"),
    vt(VT, "Zet «رجع» (terugkomen) in de verleden tijd:", "rjee", "ana nta huwa hiya", "*-t, -ti, niets, -at*."),
    od(VT, "Twee dagen geleden speelde mijn broer voetbal.", "هادي يومين خويا لعب الكورة.", "«هادي» staat vóór de tijd.", ["خويا لعب الكورة. هادي يومين", "هادي يومين لعب خويا الكورة."]),
    an(VT, "البارح خدمت وختي نعسات.", "l-bārəḥ xdəmt u xti nəʿsat.", ["gisteren {werkte ik/heb ik gewerkt} en {mijn zus sliep/heeft mijn zus geslapen/sliep mijn zus/ging mijn zus slapen}"], "*-t* ik, *-at* zij.", x="نعست"),
    na(VT, "Ik heb veel gewerkt.", "{/أنا }خدمت بزاف", "*xdəmt bəzzāf*.", x="خدمت"),
    na(VT, "Hij kwam laat terug.", "{/هو }رجع معطل", "*rjəʿ mʿəṭṭəl*.", x="رجعت"),
]
les(1, 3, "L25", "Gisteren", "Vertellen wat je gisteren deed", ["vertellen wat ik gisteren deed.", "de verleden tijd maken voor *ik*, *jij*, *hij* en *zij*.", "zeggen wanneer iets gebeurde."], wd, gr, oef, toets)

# ───────────────────────────── L26 ─────────────────────────────
wd = woorden(1, 3, "L26", """
تفرجنا | tfərrəjna | we keken (tv, film);we hebben gekeken | werkwoord | Kijken naar: «ف» (*tfərrəjna f film*).
گلسنا | gləsna | we zaten;we gingen zitten | werkwoord | | جلسنا
سافرنا | sāfərna | we reisden;we zijn op reis geweest | werkwoord
زرنا | zərna | we bezochten;we hebben bezocht | werkwoord
عمنا | ʿəmna | we zwommen;we hebben gezwommen | werkwoord | *Hij zwom* is «عام» (*ʿām*), net als *jaar*.
شطحنا | šṭəḥna | we dansten;we hebben gedanst | werkwoord
طيبنا | ṭəyyəbna | we kookten;we hebben gekookt | werkwoord
عاوننا | ʿāwənna | we hielpen;we hebben geholpen | werkwoord
ضحكنا | ḍḥəkna | we lachten;we hebben gelachen | werkwoord
ربحنا | rbəḥna | we wonnen;we hebben gewonnen | werkwoord
خسرنا | xsərna | we verloren;we hebben verloren | werkwoord
بحر | bḥər | zee | zelfstandig naamwoord | «ف البحر» is ook *op het strand*.
جبل | jbəl | berg | zelfstandig naamwoord
سوق | sūq | markt | zelfstandig naamwoord
مطعم | məṭʿəm | restaurant | zelfstandig naamwoord | | ريسطورا
سينما | sīnima | bioscoop | zelfstandig naamwoord
ماتش | mātš | wedstrijd | zelfstandig naamwoord
عرس | ʿərs | bruiloft | zelfstandig naamwoord
عيد ميلاد | ʿīd mīlād | verjaardag | zelfstandig naamwoord | | عيد الميلاد
ضياف | ḍyāf | gasten | zelfstandig naamwoord (meervoud) | Eén gast: «ضيف» (*ḍīf*).
""")
gr = [
    gram("Wij, jullie, zij: -na, -tu, -u",
        vb("""ف الويكاند زرنا جداتي. | f l-wikānd zərna jəddāti. | In het weekend hebben we mijn oma bezocht.
واش ربحتو الماتش؟ | wāš rbəḥtu l-mātš? | Hebben jullie de wedstrijd gewonnen?
الضياف خرجو معطلين. | ḍ-ḍyāf xərju mʿəṭṭlīn. | De gasten zijn laat weggegaan."""),
        tabel(["Wie", "Verleden", "Nederlands"], [
            ["wij", "كتبنا|ktəbna", "wij schreven"], ["jullie", "كتبتو|ktəbtu", "jullie schreven"], ["zij (groep)", "كتبو|kətbu", "zij schreven"]], [1]),
        waarom("*-na* ken je van «ديالنا» en «عندنا»: het is altijd *wij* of *ons*. *Jullie* is *jij* + de *-u* van de groep: *-ti → -tu*. En *zij* heeft alleen die *-u*. Alles is dus opgebouwd uit stukjes die je al hebt."),
        letop("Bij *zij* springt de ə weer: *ktəb → kətbu*. Bij *wij* en *jullie* niet, want *-na* en *-tu* beginnen met een medeklinker.")),
    gram("Heden en verleden naast elkaar",
        tabel(["Wie", "Heden", "Verleden"], [
            ["ik", "كانلعب|kanlʿəb", "لعبت|lʿəbt"], ["jij", "كاتلعب|katlʿəb", "لعبتي|lʿəbti"], ["hij", "كايلعب|kaylʿəb", "لعب|lʿəb"], ["zij", "كاتلعب|katlʿəb", "لعبات|ləʿbat"], ["wij", "كانلعبو|kanləʿbu", "لعبنا|lʿəbna"], ["jullie", "كاتلعبو|katləʿbu", "لعبتو|lʿəbtu"], ["zij (groep)", "كايلعبو|kayləʿbu", "لعبو|ləʿbu"]], [1, 2]),
        waarom("Let op de *n*. In het heden staat hij vooraan en hoort hij bij *ik* én *wij*. In het verleden staat hij achteraan, en dan is het altijd **wij**. Hoor je *-na*, dan weet je twee dingen tegelijk: wij, en het is voorbij.")),
    gram("Vertellen: eerst, daarna, op het eind",
        vb("""مشينا للسوق، شرينا الحوت ومن بعد طيبنا. | mšīna l-s-sūq, šrīna l-ḥūt u mən bəʿd ṭəyyəbna. | We gingen naar de markt, kochten vis en daarna kookten we.
تفرجنا ف الماتش وضحكنا بزاف. | tfərrəjna f l-mātš u ḍḥəkna bəzzāf. | We keken naar de wedstrijd en hebben veel gelachen."""),
        tekst("Een verhaal is een rij korte werkwoorden achter elkaar. Je hoeft het woord *wij* niet te herhalen: de uitgang zegt het steeds opnieuw."),
        waarom("In het Nederlands moet je kiezen tussen *hebben* en *zijn* (*we **hebben** gekookt*, *we **zijn** gegaan*). Het Darija kent dat hulpwerkwoord niet. Eén woord per gebeurtenis is genoeg.")),
    gram("Gesprek: hoe was jullie weekend?",
        vb("""إوا، شنو درتو ف الويكاند؟ | iwa, šnu dərtu f l-wikānd? | En, wat hebben jullie in het weekend gedaan?
سافرنا لطنجة وعمنا ف البحر. | sāfərna l-ṭanja u ʿəmna f l-bḥər. | We zijn naar Tanger gereisd en hebben in zee gezwommen.
مزيان! والولاد؟ | məzyān! u l-wlād? | Leuk! En de kinderen?
لعبو الكورة ومن بعد كلاو ف واحد المطعم. | ləʿbu l-kūra u mən bəʿd klāw f wāḥəd l-məṭʿəm. | Ze hebben gevoetbald en daarna in een restaurant gegeten.
حنا كان عندنا العرس ديال ختي. شطحنا حتى للصباح! | ḥna kān ʿəndna l-ʿərs dyāl xti. šṭəḥna ḥtta l-ṣ-ṣbāḥ! | Wij hadden de bruiloft van mijn zus. We hebben tot de ochtend gedanst!
مبروك! | məbrūk! | Gefeliciteerd!"""),
        letop("«مبروك» (*məbrūk*) zeg je bij alles wat gevierd wordt. Het antwoord is «الله يبارك فيك» (*ḷḷāh ybārək fīk*).")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "سافرنا | we reisden\nزرنا | we bezochten\nعمنا | we zwommen\nربحنا | we wonnen\nخسرنا | we verloren"),
        ko(V, "بحر | zee\nجبل | berg\nمطعم | restaurant\nعرس | bruiloft\nضياف | gasten"),
        lu(V, "شطحنا", "Wat hoor je?", ["we dansten", "we lachten", "we zwommen"], "Je hoorde «شطحنا» (*šṭəḥna*)."),
        mk(V, "Wat is het tegenovergestelde van «ربحنا»?", ["خسرنا", "ضحكنا", "گلسنا"], "Winnen en verliezen.", x="خسرنا"),
    ]),
    ("Wij, jullie, zij", [
        vt(VT, "Zet «كتب» (schrijven) in de verleden tijd:", "kteb", "hna ntuma huma", "*-na, -tu, -u*."),
        vt(VT, "Zet «سافر» (reizen) in de verleden tijd:", "safer", "ana hna huma", "*sāfərt, sāfərna, sāfru*."),
        iv(VT, "البارح ___ ف السينما.", "Gisteren zaten we in de bioscoop.", ["گلسنا", "گلسو", "كانگلسو"], "Wij in het verleden: *-na*.", x="گلسنا"),
        iv(VT, "الجيران ___ من المغرب.", "De buren zijn uit Marokko teruggekomen.", ["رجعو", "رجع", "رجعنا"], "Zij (groep): *-u*.", x="رجعت"),
        iv(VT, "واش ___ الدار مع مك؟", "Hebben jullie het huis met je moeder schoongemaakt?", ["غسلتو", "غسلتي", "غسلو"], "Jullie: *-tu*.", x="كانغسل"),
        lu(VT, "عاونتو الواليدين", "Wat hoor je?", ["Jullie hebben de ouders geholpen.", "Wij hebben de ouders geholpen.", "Zij hebben de ouders geholpen."], "*-tu* is *jullie*."),
    ]),
    ("Vertellen", [
        mk(VT, "Wat is het verschil tussen «كانلعبو» en «لعبنا»?", ["*wij spelen* en *wij speelden*", "*wij speelden* en *wij spelen*", "*ik speel* en *wij speelden*"], "Persoon vooraan is nu, achteraan is voorbij.", x="كانلعبو"),
        od(VE, "Wij keken een film en daarna gingen we naar buiten.", "تفرجنا ف فيلم ومن بعد خرجنا.", "Twee werkwoorden met *-na*."),
        od(VE, "Mijn ouders hebben vorige week Fes bezocht.", "الواليدين زارو فاس السيمانة اللي فاتت.", "*zāru*: zij bezochten.", ["السيمانة اللي فاتت. الواليدين زارو فاس"]),
        lu(VE, "سافرنا للجبل ومن بعد رجعنا للدار", "Waar waren ze?", ["in de bergen", "aan zee", "op de markt"], "«الجبل» is *de berg, de bergen*."),
    ]),
    ("Vertalen", [
        an(VT, "الضياف وصلو مع السبعة.", "ḍ-ḍyāf wəṣlu mʿa s-səbʿa.", ["de gasten {kwamen/zijn} om {zeven/7} uur {aan/aangekomen}"], "*wəṣlu*: zij kwamen aan.", x="ضياف"),
        an(VT, "ضحكنا بزاف ف العرس.", "ḍḥəkna bəzzāf f l-ʿərs.", ["{we/wij} {lachten/hebben} veel {op/tijdens} de bruiloft", "{we/wij} hebben veel gelachen {op/tijdens} de bruiloft", "{we/wij} hebben {op/tijdens} de bruiloft veel gelachen"], "*-na*: wij.", x="عرس"),
        na(VT, "Wij hebben gewonnen.", "{/حنا }ربحنا", "*rbəḥna*.", x="ربحنا"),
        na(VT, "Zij (groep) hebben gewerkt.", "{/هوما }خدمو", "*xədmu*.", x="خدمت"),
        na(VT, "Wij zwommen in de zee.", "{/حنا }عمنا ف البحر", "*ʿəmna f l-bḥər*.", x="بحر"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop over een weekend of vakantie met anderen: waar jullie waren, wat jullie deden en wat de anderen deden. Minstens acht zinnen.",
        """ف الصيف سافرنا لأگادير. عمنا ف البحر وگلسنا ف القهوة. | f ṣ-ṣīf sāfərna l-Agādīr. ʿəmna f l-bḥər u gləsna f l-qəhwa. | In de zomer zijn we naar Agadir gereisd. We hebben in zee gezwommen en in het café gezeten.
الولاد لعبو الكورة، وحنا تفرجنا. من بعد طيبنا الحوت. | l-wlād ləʿbu l-kūra, u ḥna tfərrəjna. mən bəʿd ṭəyyəbna l-ḥūt. | De kinderen hebben gevoetbald en wij hebben gekeken. Daarna hebben we vis gekookt.""",
        ["Ik gebruikte vijf werkwoorden met *-na*.", "Ik gebruikte twee werkwoorden met *-u*.", "Ik gebruikte *mən bəʿd*.", "Ik stelde aan het eind een vraag met *-tu*."],
        "Pak drie vakantiefoto's op je telefoon en vertel bij elke foto twee zinnen.")]),
]
toets = [
    ko(V, "تفرجنا | we keken\nشطحنا | we dansten\nطيبنا | we kookten\nعاوننا | we hielpen"),
    mk(V, "Wat betekent «عيد ميلاد»?", ["verjaardag", "bruiloft", "vakantie"], "*ʿīd mīlād*.", x="عيد ميلاد"),
    mk(VT, "Welke vorm is \"jullie hebben gelachen\"?", ["ضحكتو", "ضحكتي", "ضحكو"], "*-tu*.", x="ضحكنا"),
    mk(VT, "Welke vorm is \"zij (groep) hebben gedronken\"?", ["شربو", "شربنا", "كايشربو"], "*šərbu*.", x="شربت"),
    mk(VT, "Wat hoor je aan *-na*?", ["wij, en het is voorbij", "wij, en het is nu", "ik, en het is voorbij"], "In het heden staat de *n* vooraan."),
    lu(VT, "خسرو الماتش", "Wat hoor je?", ["Zij hebben de wedstrijd verloren.", "Wij hebben de wedstrijd verloren.", "Zij hebben de wedstrijd gewonnen."], "*xəsru*: zij verloren."),
    lu(VE, "زرنا عمتي ف طنجة", "Wat hoor je?", ["We hebben mijn tante in Tanger bezocht.", "Ze hebben mijn tante in Tanger bezocht.", "We bezoeken mijn tante in Tanger."], "*zərna*: wij bezochten."),
    iv(VT, "حنا ___ ف القهوة البارح.", "Wij zaten gisteren in het café.", ["گلسنا", "گلستو", "گلسو"], "Wij: *-na*.", x="گلسنا"),
    vt(VT, "Zet «خرج» (weggaan) in de verleden tijd:", "khrej", "hna ntuma huma", "*-na, -tu, -u*."),
    od(VE, "Jullie hebben gekookt en wij hebben de borden gewassen.", "نتوما طيبتو وحنا غسلنا الطباسل.", "*-tu* en *-na*."),
    an(VE, "سافرو للمغرب ف التران؟ لا، ف الطوموبيل.", "sāfru l-l-məġrib f t-trān? la, f ṭ-ṭumubīl.", ["{zijn/reisden} {ze/zij} {met de trein /}naar marokko {gereisd/gegaan/geweest}{/ met de trein}? nee{,/} met de auto", "reisden {ze/zij} met de trein naar marokko? nee{,/} met de auto", "reisden {ze/zij} naar marokko met de trein? nee{,/} met de auto"], "*sāfru*: zij reisden.", x="سافرنا"),
    na(VT, "Wij zijn vroeg aangekomen.", "{/حنا }وصلنا بكري", "*wṣəlna bəkri*.", x="وصلت"),
    na(VT, "Hebben jullie geslapen?", "{واش /}{/نتوما }نعستو", "*wāš nʿəstu?*", x="نعست"),
]
les(1, 3, "L26", "Het weekend", "Vertellen wat jullie samen deden", ["vertellen wat wij en anderen deden.", "de verleden tijd maken voor *wij*, *jullie* en *zij*.", "een weekend in de goede volgorde navertellen."], wd, gr, oef, toets)

# ───────────────────────────── L27 ─────────────────────────────
wd = woorden(1, 3, "L27", """
نسيت | nsīt | ik vergat;ik ben vergeten | werkwoord
لقيت | lqīt | ik vond;ik heb gevonden | werkwoord
ضيعت | ḍəyyəʿt | ik raakte kwijt;ik ben kwijtgeraakt;ik ben kwijt | werkwoord
تعطلت | tʿəṭṭəlt | ik was te laat;ik ben te laat gekomen | werkwoord | Familie van «معطل».
نجحت | njəḥt | ik slaagde;ik ben geslaagd | werkwoord
سقطت | sqəṭt | ik zakte;ik ben gezakt (examen) | werkwoord
سديت | səddīt | ik deed dicht;ik heb dichtgedaan | werkwoord
تهرس | thərrəs | het ging kapot, het brak | werkwoord | Voor glas en dingen die breken.
خاسر | xāsər | kapot, defect | bijvoeglijk naamwoord | Voor apparaten en auto's.
مسدود | məsdūd | gesloten, dicht | bijvoeglijk naamwoord
محلول | məḥlūl | open | bijvoeglijk naamwoord
كونيكسيون | kunīksyūn | internetverbinding | zelfstandig naamwoord | Uit het Frans. | كونيكسيو;ريزو
باطري | bāṭri | batterij, accu | zelfstandig naamwoord | | باتري
زحام | zḥām | drukte, file | zelfstandig naamwoord
شتا | šta | regen;winter | zelfstandig naamwoord | | الشتا
امتحان | imtiḥān | examen, toets | zelfstandig naamwoord | | إمتحان
للأسف | l-l-ʾasaf | helaas | bijwoord | | للاسف
غلط | ġalaṭ | fout, vergissing | zelfstandig naamwoord | | غلطة
ما وقع والو | ma wqəʿ wālu | er is niets gebeurd | uitdrukking
مرة أخرى | mərra xra | nog een keer, een andere keer | uitdrukking | | مرة اخرى;مرة خرى
""")
gr = [
    gram("De sandwich in het verleden",
        vb("""ما خدمتش اليوم. | ma xdəmtš l-yūm. | Ik heb vandaag niet gewerkt.
التيليفون ما خدمش. | t-tilifūn ma xdəmš. | De telefoon deed het niet.
ما لقيناش الدار. | ma lqīnāš d-dār. | We hebben het huis niet gevonden."""),
        tekst("Ook in het verleden zet je **«ما»** ervoor en **«ش»** er vast achter. De «ش» komt na de uitgang:"),
        tabel(["Wie", "Wel", "Niet"], vtabel("khdem", "ana nta huwa hiya hna ntuma huma", "verleden"), [1, 2]),
        waarom("Eén regel voor alle tijden: dat maakt het Darija zo dankbaar. De klinkers *-i, -a* en *-u* klinken lang zodra de «ش» volgt, omdat de klemtoon naar achteren schuift: *xdəmti*, maar *ma xdəmtīš*."),
        letop("*Zij* klinkt met *-š* als één geheel: «ما خدماتش», *ma xədmatš*.")),
    gram("Niets, niemand: weer zonder š",
        vb("""ما لقيت والو. | ma lqīt wālu. | Ik heb niets gevonden.
ما هضرت مع حتى واحد. | ma hḍərt mʿa ḥtta wāḥəd. | Ik heb met niemand gepraat.
ما وقع والو. | ma wqəʿ wālu. | Er is niets gebeurd."""),
        tekst("Dezelfde uitzondering als in het heden: bij «والو», «حتى واحد» en «حتى حاجة» vervalt de «ش»."),
        waarom("Je kent dit uit les 20. De plek van *iets* (*ši → š*) is al bezet door *niets*. De regel geldt dus voor de hele taal, niet per tijd.")),
    gram("Nog niet, en pech",
        vb("""مازال ما فطرتش. | māzāl ma fṭərtš. | Ik heb nog niet ontbeten.
للأسف، التران خرج. | l-l-ʾasaf, t-trān xrəj. | Helaas, de trein is vertrokken.
الحانوت مسدود. | l-ḥānūt məsdūd. | Het winkeltje is dicht."""),
        tekst("*Nog niet* is «مازال ما … ش». Voor pech heb je drie woorden: «خاسر» (kapot, bij apparaten), «مسدود» (dicht) en «تهرس» (gebroken)."),
        waarom("«مسدود» en «محلول» beginnen met *mə-* en hebben een *ū* erin: *gesloten* en *geopend*. Dat patroon maakt van een werkwoord een toestand. Zo herken je straks ook «مكتوب» (*geschreven*) en «معروف» (*bekend*).")),
    gram("Gesprek: alles gaat mis",
        vb("""علاش تعطلتي؟ | ʿlāš tʿəṭṭəlti? | Waarom ben je te laat?
سمح ليا! كان الزحام، والطوموبيل ما بغاتش تخدم. | sməḥ liya! kān z-zḥām, u ṭ-ṭumubīl ma bġātš təxdəm. | Sorry! Er was file en de auto wilde niet starten.
علاش ما عيطتيش؟ | ʿlāš ma ʿəyyəṭtīš? | Waarom heb je niet gebeld?
الباطري ديال التيليفون سالات. | l-bāṭri dyāl t-tilifūn sālāt. | De accu van mijn telefoon was leeg.
واش جبتي الكتاب؟ | wāš jəbti l-ktāb? | Heb je het boek meegenomen?
أويلي! نسيتو ف الدار. | awili! nsītu f d-dār. | O nee! Dat ben ik thuis vergeten.
ماشي مشكل. مرة أخرى! | māši muškil. mərra xra! | Geen probleem. Een andere keer!"""),
        letop("«أويلي» (*awili*) is *o nee!* Vooral vrouwen zeggen het. «سالات» (*sālāt*) is *zij is op, klaar*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "نسيت | ik vergat\nلقيت | ik vond\nضيعت | ik raakte kwijt\nنجحت | ik slaagde\nتعطلت | ik was te laat"),
        ko(V, "زحام | drukte, file\nشتا | regen\nباطري | accu\nغلط | fout\nامتحان | examen"),
        mk(V, "Wat is het tegenovergestelde van «مسدود»?", ["محلول", "خاسر", "معطل"], "Dicht en open.", x="محلول"),
        lu(V, "للأسف", "Wat hoor je?", ["helaas", "natuurlijk", "nog een keer"], "Je hoorde «للأسف» (*l-l-ʾasaf*)."),
        mk(V, "Je computer doet het niet meer. Welk woord past?", ["خاسر", "تهرس", "مسدود"], "Een apparaat is «خاسر».", x="خاسر"),
    ]),
    ("ma … š in het verleden", [
        vt(NV, "Maak ontkennend: «كتب» (schrijven)", "kteb", "ana nta huwa", "*ma ktəbtš, ma ktəbtīš, ma ktəbš*.", niet=True),
        vt(NV, "Maak ontkennend: «فهم» (begrijpen)", "fhem", "hiya hna huma", "Klinkers voor de *-š* klinken lang.", niet=True),
        iv(NV, "سلمى ___ الرسالة.", "Salma heeft de brief niet geschreven.", ["ما كتباتش", "ما كتبش", "ماشي كتبات"], "Zij: *-at* + *-š*.", x="رسالة"),
        mk(NV, "Hoe zeg je \"We hebben niet geslapen\"?", ["ما نعسناش", "ما كاننعسوش", "ماشي نعسنا"], "*-na* + *-š*: *ma nʿəsnāš*.", x="نعست"),
        lu(NV, "ما لقيتش الساروت", "Wat hoor je?", ["Ik heb de sleutel niet gevonden.", "Ik heb de sleutel gevonden.", "Jij hebt de sleutel niet gevonden."], "*ma lqītš*."),
    ]),
    ("Met of zonder š?", [
        iv(NV, "ما ___ والو البارح.", "Ik heb gisteren niets gekookt.", ["طيبت", "طيبتش", "كانطيبش"], "Bij «والو» geen «ش».", x="طيبنا"),
        mk(NV, "Welke zin is goed?", ["ما شفت حتى واحد", "ما شفتش حتى واحد", "شفت حتى واحد"], "«ما» blijft, «ش» vervalt.", x="حتى واحد"),
        od(NV, "Ik heb nog niet ontbeten.", "مازال ما فطرتش.", "«مازال» vooraan."),
        od(NV, "Helaas heeft mijn broer het examen niet gehaald.", "للأسف، خويا ما نجحش ف الامتحان.", "*Slagen voor*: «نجح ف».", ["خويا ما نجحش ف الامتحان. للأسف،"]),
    ]),
    ("Vertalen", [
        an(NV, "ما خرجناش حيت كانت الشتا.", "ma xrəjnāš ḥīt kānət š-šta.", ["{we/wij} {gingen/zijn} niet {naar buiten/weg/uit}{/ gegaan} {omdat/want} {het regende/er regen was/er was regen}"], "«كانت الشتا» is *er was regen*.", x="شتا"),
        an(V, "ضيعت السوارت ديالي!", "ḍəyyəʿt s-swārət dyāli!", ["ik ben mijn sleutels {kwijt/kwijtgeraakt/verloren}!", "ik {raakte mijn sleutels kwijt/verloor mijn sleutels/heb mijn sleutels verloren}!"], "*ḍəyyəʿt* is ook gewoon *ik ben kwijt*.", x="ضيعت"),
        na(NV, "Ik heb niet gewerkt.", "{/أنا }{ما /ما}خدمتش", "*ma xdəmtš*.", x="خدمت"),
        na(V, "Ik ben het boek vergeten.", "{/أنا }نسيت الكتاب", "*nsīt l-ktāb*.", x="نسيت"),
        na(NV, "Hij heeft niets gevonden.", "{/هو }{ما /ما}لقا والو", "*ma lqa wālu*.", x="لقيت"),
    ]),
    ("Zelf spreken", [spreek(NV, "Vertel hardop over een dag waarop alles misging. Zeg minstens zes dingen die niet lukten of die je niet deed.",
        """البارح ما سمعتش المنبه وتعطلت. ما فطرتش. | l-bārəḥ ma sməʿtš l-munəbbih u tʿəṭṭəlt. ma fṭərtš. | Gisteren heb ik de wekker niet gehoord en was ik te laat. Ik heb niet ontbeten.
نسيت التيليفون ف الدار. ما خدمت والو! | nsīt t-tilifūn f d-dār. ma xdəmt wālu! | Ik was mijn telefoon thuis vergeten. Ik heb niets gedaan!""",
        ["Ik gebruikte vier keer *ma … š* in het verleden.", "Ik gebruikte één keer *wālu* of *ḥtta wāḥəd* zonder *-š*.", "Ik gebruikte *nsīt*, *ḍəyyəʿt* of *tʿəṭṭəlt*.", "Ik zei de *-š* na de uitgang."],
        "Zeg eerst de gewone zin en pak hem dan in: *xdəmt – ma xdəmtš*.")]),
]
toets = [
    ko(V, "سديت | ik deed dicht\nسقطت | ik zakte\nمرة أخرى | nog een keer\nكونيكسيون | internetverbinding"),
    mk(V, "Wat betekent «تهرس»?", ["het ging kapot", "het is dicht", "het is te laat"], "*thərrəs*: het brak.", x="تهرس"),
    mk(NV, "Wat is de ontkenning van «كتبتي»?", ["ما كتبتيش", "ما كاتكتبش", "ما كتبتي"], "«ش» na de uitgang.", x="كتبت"),
    mk(NV, "Wat betekent «ما وقع والو»?", ["er is niets gebeurd", "er is iets gebeurd", "ik deed niets"], "«والو» zonder «ش».", x="ما وقع والو"),
    mk(NV, "Hoe zeg je \"nog niet\"?", ["مازال ما … ش", "عمري ما", "ما … گاع"], "«مازال» + de sandwich.", x="مازال"),
    lu(NV, "ما وصلوش", "Wat hoor je?", ["Zij zijn niet aangekomen.", "Hij is niet aangekomen.", "Zij zijn aangekomen."], "*-ū-š*: zij."),
    lu(V, "البنكة مسدودة", "Wat hoor je?", ["De bank is dicht.", "De bank is open.", "De bank is ver."], "«بنكة» is vrouwelijk: *məsdūda*."),
    iv(NV, "حنا ___ الماتش.", "Wij hebben de wedstrijd niet gewonnen.", ["ما ربحناش", "ما ربحتوش", "ما ربحنا"], "*-na* + *-š*.", x="ربحنا"),
    vt(NV, "Maak ontkennend: «خرج» (weggaan)", "khrej", "ana hiya ntuma", "«ش» na de uitgang.", niet=True),
    od(NV, "De gasten hebben helemaal niets gedronken.", "الضياف ما شربو والو.", "Bij «والو» geen «ش»."),
    an(NV, "علاش ما كتبتيش الجواب؟", "ʿlāš ma ktəbtīš j-jwāb?", ["waarom heb {je/jij} het antwoord niet {geschreven/opgeschreven}?", "waarom schreef {je/jij} het antwoord niet{/ op}?"], "*-ti* + *-š*.", x="جواب"),
    na(NV, "Ik heb de sleutels niet gevonden.", "{/أنا }{ما /ما}لقيتش السوارت", "*ma lqītš s-swārət*.", x="لقيت"),
    na(NV, "Hij heeft niet geslapen.", "{/هو }{ما /ما}نعسش", "*ma nʿəsš*.", x="نعست"),
]
les(1, 3, "L27", "Het is niet gelukt", "Ontkennen in de verleden tijd", ["zeggen wat er niet gebeurde.", "een verleden tijd ontkennen met *ma … š*.", "uitleggen wat er misging."], wd, gr, oef, toets)

# ───────────────────────────── L28 ─────────────────────────────
wd = woorden(1, 3, "L28", """
كنت | kunt | ik was | werkwoord
كان | kān | hij was;er was | werkwoord
كانت | kānət | zij was | werkwoord | | كانات
كنا | kunna | wij waren | werkwoord
كانو | kānu | zij waren | werkwoord
كان عندي | kān ʿəndi | ik had | uitdrukking
ما كانش | ma kānš | er was geen;hij was niet | uitdrukking | | ماكانش
ملي | məlli | toen (op het moment dat) | voegwoord | | منلي;فاش
زمان | zmān | vroeger, lang geleden | bijwoord
هادي شحال | hādi šḥāl | al lang, lang geleden | uitdrukking
حياة | ḥyāt | leven | zelfstandig naamwoord | Vrouwelijk. | الحياة
تبدل | tbəddəl | het is veranderd, het veranderde | werkwoord
دوار | duwwār | dorp | zelfstandig naamwoord
بادية | bādya | platteland | zelfstandig naamwoord | «ف البادية» is *op het platteland*.
حومة | ḥūma | wijk, buurt | zelfstandig naamwoord
معلم | mʿəlləm | meester, onderwijzer | zelfstandig naamwoord | Ook: vakman, baas.
لعبة | ləʿba | spel, speelgoed | zelfstandig naamwoord
حكاية | ḥkāya | verhaal | zelfstandig naamwoord
حمار | ḥmār | ezel | zelfstandig naamwoord
بير | bīr | waterput | zelfstandig naamwoord
""")
gr = [
    gram("Was en waren: kān",
        vb("""الجو كان زوين. | j-jəww kān zwīn. | Het weer was mooi.
كنت عيان بزاف. | kunt ʿəyyān bəzzāf. | Ik was heel moe.
جداتي كانت أستاذة. | jəddāti kānət ʾustāda. | Mijn oma was lerares."""),
        tekst("In het heden heeft het Darija geen woord voor *is*. In het verleden wel: «كان» (*kān*). Je zet het ervoor en de rest van de zin blijft gelijk."),
        tabel(["Wie", "Was / waren", "Niet"], vtabel("kan", "ana nta huwa hiya hna ntuma huma", "verleden"), [1, 2]),
        waarom("*Āna ʿəyyān* is *ik moe*: zonder werkwoord is het vanzelf **nu**. Wil je zeggen dat het vroeger was, dan moet er iets komen dat de tijd aangeeft. Dat is de taak van «كان»."),
        letop("De ontkenning is nu de gewone sandwich: «ما كنتش عيان» (*ik was niet moe*). «ماشي» gebruik je alleen in het heden.")),
    gram("Ik had, er was",
        vb("""كان عندي قط صغير. | kān ʿəndi qəṭṭ ṣġīr. | Ik had een kleine kat.
ما كانش عندنا التلفازة. | ma kānš ʿəndna t-tlfāza. | We hadden geen televisie.
كان واحد البير ف الدوار. | kān wāḥəd l-bīr f d-duwwār. | Er was een put in het dorp."""),
        tekst("*Hebben* in het verleden is **«كان» + «عندي»**. Alleen «عند» krijgt de persoon, «كان» blijft meestal zoals het is. Ontkennen doe je bij «كان»: «ما كانش عندي»."),
        waarom("*ʿəndi* is letterlijk *bij mij*. *Kān ʿəndi qəṭṭ* is dus *er was bij mij een kat*. Niet jij *was*, maar de kat. Daarom zegt niemand *kunt ʿəndi*."),
        letop("Is het ding vrouwelijk, dan hoor je ook «كانت»: «كانت عندي طوموبيل». «كان عندي» is altijd te begrijpen.")),
    gram("Vroeger deed ik altijd…",
        vb("""ملي كنت صغير، كنت كانلعب ف الزنقة. | məlli kunt ṣġīr, kunt kanlʿəb f z-zənqa. | Toen ik klein was, speelde ik altijd op straat.
جدي كان كايخدم ف البادية. | jəddi kān kayxdəm f l-bādya. | Mijn opa werkte op het platteland."""),
        tekst("Iets wat je vroeger **vaak** deed, zeg je met «كان» + het heden: *kunt kanlʿəb*. Beide woorden krijgen de persoon. «ملي» is *toen*."),
        waarom("Je zet het hele heden een stap terug in de tijd: *ik was: ik speel*. Eén keer gespeeld is «لعبت». Een gewoonte is «كنت كانلعب». Het Engels doet hetzelfde met *I played* en *I used to play*.")),
    gram("Gesprek: toen opa klein was",
        vb("""جدي، كيفاش كانت الحياة زمان؟ | jəddi, kīfāš kānət l-ḥyāt zmān? | Opa, hoe was het leven vroeger?
كنا ساكنين ف دوار صغير. ما كانش الضو. | kunna sāknīn f duwwār ṣġīr. ma kānš ḍ-ḍəww. | We woonden in een klein dorp. Er was geen elektriciteit.
وفين كنتي كاتقرا؟ | u fīn kunti katqra? | En waar ging je naar school?
كانت المدرسة بعيدة. كنت كانمشي على رجلي. | kānət l-mədrāsa bʿīda. kunt kanmši ʿla rəjli. | De school was ver. Ik ging te voet.
واش كان عندكم طوموبيل؟ | wāš kān ʿəndkum ṭumubīl? | Hadden jullie een auto?
لا! كان عندنا حمار. | la! kān ʿəndna ḥmār. | Nee! We hadden een ezel.
كلشي تبدل! | kulši tbəddəl! | Alles is veranderd!"""),
        letop("«على رجلي» (*ʿla rəjli*) is *op mijn benen*: te voet.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "دوار | dorp\nبادية | platteland\nحومة | wijk\nحمار | ezel\nبير | waterput"),
        ko(V, "زمان | vroeger\nملي | toen\nحياة | leven\nحكاية | verhaal\nلعبة | spel"),
        lu(V, "هادي شحال", "Wat hoor je?", ["lang geleden", "hoeveel kost het", "hoe laat"], "«هادي شحال» is een uitspraak, geen vraag: *al lang*."),
        mk(V, "Wie is «معلم» op een school?", ["de meester", "de leerling", "de dokter"], "*mʿəlləm*.", x="معلم"),
    ]),
    ("Was en waren", [
        vt(VR, "Geef de vorm van \"was / waren\":", "kan", "ana nta huwa hiya", "*kunt, kunti, kān, kānət*."),
        vt(VR, "Geef de vorm van \"waren\":", "kan", "hna ntuma huma", "*kunna, kuntu, kānu*."),
        iv(VR, "الدار ___ كبيرة.", "Het huis was groot.", ["كانت", "كان", "كنت"], "«دار» is vrouwelijk.", x="كانت"),
        iv(VR, "البارح أنا ___ مريض.", "Gisteren was ik ziek.", ["كنت", "كان", "كنا"], "Ik: *kunt*.", x="كنت"),
        mk(VR, "Hoe zeg je \"Ik was niet moe\"?", ["ما كنتش عيان", "كنت ماشي عيان", "ما كانش عيان"], "De sandwich om «كنت».", x="كنت"),
        lu(VR, "كنا فرحانين", "Wat hoor je?", ["Wij waren blij.", "Zij waren blij.", "Ik was blij."], "*kunna*: wij waren."),
    ]),
    ("Had en deed altijd", [
        iv(VR, "ملي كنت صغيرة، ___ عندي قط.", "Toen ik klein was, had ik een kat.", ["كان", "كنت", "كانو"], "*Er was bij mij*: «كان عندي».", x="كان عندي"),
        mk(VR, "Hoe zeg je \"We hadden geen auto\"?", ["ما كانش عندنا طوموبيل", "ما عندناش كان طوموبيل", "ما كناش عندنا طوموبيل"], "«كان» krijgt de sandwich.", x="ما كانش"),
        mk(VR, "Wat is het verschil tussen «لعبت» en «كنت كانلعب»?", ["één keer en vaak", "vaak en één keer", "nu en vroeger"], "«كان» + heden is een gewoonte.", x="لعبت"),
        od(VR, "Toen ik klein was, woonden we in een dorp.", "ملي كنت صغير، كنا ساكنين ف دوار.", "«ملي» + *was*, dan de hoofdzin.", ["كنا ساكنين ف دوار. ملي كنت صغير،"]),
        od(VR, "Mijn opa dronk elke dag koffie.", "جدي كان كايشرب القهوة كل نهار.", "Gewoonte: *kān* + *kay-*.", ["كل نهار. جدي كان كايشرب القهوة"]),
    ]),
    ("Vertalen", [
        an(VR, "كانت الحومة زوينة، ولكن تبدلات.", "kānət l-ḥūma zwīna, walākin tbəddlat.", ["de {wijk/buurt} was mooi{,/} maar {ze/hij/die/zij} is veranderd", "de {wijk/buurt} was mooi{,/} maar is veranderd"], "*tbəddlat*: zij is veranderd.", x="حومة"),
        an(VR, "ما كانش الما ف الدار، كان بير.", "ma kānš l-ma f d-dār, kān bīr.", ["er was geen water {in huis/in het huis/thuis}{,/} er was een {put/waterput}"], "«كان» is ook *er was*.", x="بير"),
        na(VR, "Ik was moe.", "{/أنا }كنت {عيان/عيانة}", "*kunt ʿəyyān*.", x="كنت"),
        na(VR, "Zij (één vrouw) was dokter.", "{/هي }{كانت/كانات} طبيبة", "*kānət ṭbība*.", x="كانت"),
        na(VR, "Ik had een fiets.", "{كان/كانت} عندي {بيسكليت/بيسكليتة/بشكليت/واحد البيسكليت}", "*kān ʿəndi bisklīt*.", x="كان عندي"),
    ]),
    ("Zelf spreken", [spreek(VR, "Vertel hardop over vroeger: waar je woonde, wat je had en niet had, en drie dingen die je altijd deed.",
        """ملي كنت صغير، كنا ساكنين ف حومة هادية. كان عندي كلب. | məlli kunt ṣġīr, kunna sāknīn f ḥūma hādya. kān ʿəndi kəlb. | Toen ik klein was, woonden we in een rustige buurt. Ik had een hond.
ما كانش عندنا البيسي. كنت كانلعب ف الجردة مع خوتي. | ma kānš ʿəndna l-pīsi. kunt kanlʿəb f j-jərda mʿa xūti. | We hadden geen computer. Ik speelde altijd in de tuin met mijn broers en zussen.""",
        ["Ik gebruikte *məlli kunt ṣġīr/ṣġīra*.", "Ik gebruikte *kān ʿəndi* en *ma kānš ʿəndi*.", "Ik vertelde twee gewoontes met *kunt kan-*.", "Ik beschreef iets met *kān* of *kānət*."],
        "Vraag een ouder familielid of iemand uit de buurt: *kīfāš kānət l-ḥyāt zmān?*")]),
]
toets = [
    ko(V, "كنا | wij waren\nكانو | zij waren\nتبدل | het is veranderd\nلعبة | speelgoed"),
    mk(V, "Wat betekent «ملي»?", ["toen", "nu", "altijd"], "*məlli kunt ṣġīr*: toen ik klein was.", x="ملي"),
    mk(VR, "Welke vorm is \"jullie waren\"?", ["كنتو", "كنتي", "كانو"], "*-tu*.", x="كنا"),
    mk(VR, "Hoe zeg je \"Hij had geld\"?", ["كان عندو الفلوس", "كان الفلوس", "كنت عندو الفلوس"], "«كان» + «عندو».", x="كان عندي"),
    mk(VR, "Welke zin is een gewoonte van vroeger?", ["كنت كانشرب الحليب", "شربت الحليب", "كانشرب الحليب"], "«كان» + heden.", x="كنت"),
    lu(VR, "كانو ساكنين ف البادية", "Wat hoor je?", ["Zij woonden op het platteland.", "Wij woonden op het platteland.", "Zij wonen op het platteland."], "*kānu*: zij waren."),
    lu(VR, "ما كانش عندي الوقت", "Wat hoor je?", ["Ik had geen tijd.", "Ik heb geen tijd.", "Hij had geen tijd."], "*ma kānš ʿəndi*."),
    iv(VR, "الماكلة ___ بنينة.", "Het eten was lekker.", ["كانت", "كان", "كانو"], "«ماكلة» is vrouwelijk.", x="ماكلة"),
    vt(VR, "Maak ontkennend: \"was / waren\"", "kan", "ana huwa hna", "*ma kuntš, ma kānš, ma kunnāš*.", niet=True),
    od(VR, "Vroeger was er geen telefoon in het dorp.", "زمان ما كانش التيليفون ف الدوار.", "*Er was geen*: «ما كانش».", ["ما كانش التيليفون ف الدوار. زمان"]),
    an(VR, "جداتي كانت كاتحكي ليا حكاية كل ليلة.", "jəddāti kānət katḥki liya ḥkāya kul līla.", ["mijn oma vertelde {me/mij} elke {avond/nacht} een verhaal", "elke {avond/nacht} vertelde mijn oma {me/mij} een verhaal", "mijn oma vertelde {me/mij} altijd elke avond een verhaal"], "Een gewoonte: *kānət kat-*. «حكى» is *vertellen*.", x="حكاية"),
    na(VR, "Wij waren blij.", "{/حنا }كنا فرحانين", "*kunna fərḥānīn*.", x="كنا"),
    na(VR, "Er was geen brood.", "{ما كانش/ماكانش} {الخبز/خبز}", "*ma kānš l-xubz*.", x="ما كانش"),
]
les(1, 3, "L28", "Vroeger", "Vertellen hoe het was", ["zeggen hoe iets was.", "zeggen wat ik vroeger had en niet had.", "vertellen wat ik vroeger altijd deed."], wd, gr, oef, toets)

# ───────────────────────────── H07 ─────────────────────────────
gr = [
    gram("Overzicht: de verleden tijd",
        tabel(["Wie", "Wel", "Niet"], vtabel("shreb", "ana nta huwa hiya hna ntuma huma", "verleden"), [1, 2]),
        waarom("Vergelijk met het heden. Daar zit de persoon vooraan (*ka-n-šrəb*), hier achteraan (*šrəb-t*). Zeven vormen in plaats van acht, want *jij* is voor man en vrouw gelijk.")),
    gram("Overzicht: vroeger",
        tabel(["Je wilt zeggen…", "Darija", "Nederlands"], [
            ["hoe iets was", "كان زوين|kān zwīn", "het was mooi"], ["wat je had", "كان عندي|kān ʿəndi", "ik had"], ["wat er niet was", "ما كانش|ma kānš", "er was geen"], ["één keer", "لعبت|lʿəbt", "ik speelde"], ["altijd", "كنت كانلعب|kunt kanlʿəb", "ik speelde altijd"]], [1])),
    gram("Een volledig gesprek",
        vb("""فين كنتي البارح؟ ما لقيتكش ف الدار. | fīn kunti l-bārəḥ? ma lqītəkš f d-dār. | Waar was je gisteren? Je was niet thuis.
سافرت لفاس مع خويا. كان عندنا عرس. | sāfərt l-Fās mʿa xūya. kān ʿəndna ʿərs. | Ik ben met mijn broer naar Fes gereisd. We hadden een bruiloft.
وكيفاش كان؟ | u kīfāš kān? | En hoe was het?
زوين بزاف! شطحنا، ضحكنا وما نعسناش. | zwīn bəzzāf! šṭəḥna, ḍḥəkna u ma nʿəsnāš. | Heel mooi! We hebben gedanst, gelachen en niet geslapen.
واش رجعتو ف التران؟ | wāš rjəʿtu f t-trān? | Zijn jullie met de trein teruggekomen?
لا، تعطلنا. رجعنا ف الطوبيس. | la, tʿəṭṭəlna. rjəʿna f ṭ-ṭūbīs. | Nee, we waren te laat. We zijn met de bus teruggekomen."""),
        letop("«ما لقيتكش» is letterlijk *ik vond je niet*: *lqīt* + *-k* (jou) + *-š*. Zulke vormen hoef je nu alleen te herkennen.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "أول البارح | eergisteren\nعرس | bruiloft\nزحام | file\nزمان | vroeger\nمطعم | restaurant"),
        ko(V, "وصلت | ik kwam aan\nنسيت | ik vergat\nگلسنا | we zaten\nكانو | zij waren\nخسرنا | we verloren"),
        lu(V, "الطوبيس كان خاسر", "Wat was er met de bus?", ["Hij was kapot.", "Hij was te laat.", "Hij was vol."], "«خاسر» is *kapot*."),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["ضياف", "بحر", "جبل"], "«ضياف» zijn gasten; de andere twee zijn plekken.", x="ضياف"),
    ]),
    ("De juiste vorm", [
        vt(VT, "Zet «سمع» (horen) in de verleden tijd:", "smee", "ana nta hiya hna huma", "*-t, -ti, -at, -na, -u*."),
        vt(NV, "Maak ontkennend: «وصل» (aankomen)", "wsel", "ana huwa huma", "«ش» na de uitgang.", niet=True),
        iv(VR, "مي وبا ___ ساكنين ف الدوار.", "Mijn moeder en vader woonden in het dorp.", ["كانو", "كان", "كنا"], "Twee personen: *kānu*.", x="كانو"),
        iv(VT, "نتوما ___ معطلين!", "Jullie zijn laat teruggekomen!", ["رجعتو", "رجعتي", "رجعو"], "Jullie: *-tu*.", x="رجعت"),
    ]),
    ("Nu, gisteren of vroeger", [
        mk(VT, "Welke zin betekent \"Zij werkt\"?", ["كاتخدم", "خدمات", "كانت كاتخدم"], "Heden: *ka-*.", x="كانخدم"),
        mk(VR, "Welke zin betekent \"Zij werkte altijd in Rabat\"?", ["كانت كاتخدم ف الرباط", "خدمات ف الرباط هاد الصباح", "كاتخدم ف الرباط"], "Gewoonte van vroeger.", x="كانت"),
        od(VE, "Gisteren werkte de internetverbinding niet.", "البارح ما خدماتش الكونيكسيون.", "«كونيكسيون» is vrouwelijk: *-at*.", ["الكونيكسيون ما خدماتش البارح.", "البارح الكونيكسيون ما خدماتش."]),
        od(VE, "We stapten in de trein en kwamen om negen uur aan.", "ركبنا ف التران ووصلنا مع التسعود.", "Twee keer *-na*."),
    ]),
    ("Vertalen", [
        an(NV, "ما هضرت مع حتى واحد.", "ma hḍərt mʿa ḥtta wāḥəd.", ["ik heb met niemand {gepraat/gesproken}", "ik {praatte/sprak} met niemand"], "Bij *niemand* geen «ش».", x="هضرت"),
        an(VR, "ملي كنا صغار، كنا كانعومو ف البحر.", "məlli kunna ṣġār, kunna kanʿūmu f l-bḥər.", ["toen {we/wij} klein waren{,/} zwommen {we/wij} {/altijd }in {de /}zee"], "«صغار» is het meervoud van «صغير».", x="ملي"),
        na(VT, "Ik ben gisteren vroeg teruggekomen.", ["{/أنا }رجعت بكري البارح", "البارح {/أنا }رجعت بكري", "{/أنا }رجعت البارح بكري"], "*l-bārəḥ rjəʿt bəkri*.", x="رجعت"),
        na(NV, "Wij hebben niet verloren.", "{/حنا }{ما /ما}خسرناش", "*ma xsərnāš*.", x="خسرنا"),
        na(VR, "Het was mooi.", "كان زوين", "*kān zwīn*.", x="كان"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop een verhaal van minstens tien zinnen over een bijzondere dag. Begin met hoe het was, vertel wat er gebeurde en ook wat er níet gebeurde.",
        """كان نهار السبت والجو كان سخون. خرجنا بكري. | kān nhār s-səbt u j-jəww kān sxūn. xrəjna bəkri. | Het was zaterdag en het weer was warm. We gingen vroeg weg.
وصلنا للبحر، ولكن ما لقيناش البلاصة. من بعد رجعنا وضحكنا! | wṣəlna l-l-bḥər, walākin ma lqīnāš l-blāṣa. mən bəʿd rjəʿna u ḍḥəkna! | We kwamen bij de zee aan, maar vonden geen plek. Daarna gingen we terug en hebben we gelachen!""",
        ["Ik begon met *kān*.", "Ik gebruikte zes werkwoorden in de verleden tijd.", "Ik ontkende twee keer met *ma … š*.", "Ik gebruikte minstens drie verschillende personen."],
        "Vertel het verhaal nog eens zonder te kijken. De tweede keer gaat het altijd vloeiender.")]),
]
toets = [
    ko(V, "لقيت | ik vond\nطوبيس | bus\nمحلول | open\nحكاية | verhaal\nسوق | markt"),
    mk(VT, "Welke vorm is \"ik ben ingestapt\"?", ["ركبت", "ركب", "كانركب"], "*-t* achteraan.", x="ركبت"),
    mk(VT, "Wat betekent «لعبو»?", ["zij speelden", "wij spelen", "zij spelen"], "*-u* zonder *ka-*: verleden.", x="لعبت"),
    mk(NV, "Welke zin is goed?", ["ما كلينا والو", "ما كليناش والو", "كلينا والو"], "Bij «والو» geen «ش».", x="ما وقع والو"),
    mk(VR, "Hoe zeg je \"Er was geen licht\"?", ["ما كانش الضو", "ماشي الضو", "ما كاينش الضو"], "*Er was geen*: *ma kānš*.", x="ما كانش"),
    lu(VT, "نجحات ف الامتحان", "Wat hoor je?", ["Zij is voor het examen geslaagd.", "Hij is voor het examen geslaagd.", "Zij is voor het examen gezakt."], "*nəjḥat*: zij slaagde."),
    lu(TD, "رجعو هادي ساعة", "Wanneer kwamen ze terug?", ["een uur geleden", "om één uur", "over een uur"], "«هادي ساعة»: een uur geleden."),
    iv(VR, "الكتاب ___ غالي.", "Het boek was duur.", ["كان", "كانت", "كنت"], "«كتاب» is mannelijk.", x="كان"),
    iv(NV, "ختي ___ القهوة هاد الصباح.", "Mijn zus heeft vanochtend geen koffie gedronken.", ["ما شرباتش", "ما شربش", "ما كاتشربش"], "Zij, voorbij: *ma šərbatš*.", x="هاد الصباح"),
    vt(VT, "Zet «نعس» (slapen) in de verleden tijd:", "naes", "nta hiya hna", "*-ti, -at, -na*."),
    vt(VR, "Geef de vorm van \"was / waren\":", "kan", "ana hiya huma", "*kunt, kānət, kānu*."),
    od(VR, "Toen ik in Rabat woonde, had ik een fiets.", "ملي كنت ساكن ف الرباط، كان عندي بيسكليت.", "*məlli kunt …, kān ʿəndi …*", ["كان عندي بيسكليت. ملي كنت ساكن ف الرباط،"]),
    an(VE, "سديت الباب ونسيت السوارت!", "səddīt l-bāb u nsīt s-swārət!", ["ik {deed de deur dicht/heb de deur dichtgedaan/sloot de deur} en {ik /}{vergat de sleutels/ben de sleutels vergeten/vergat mijn sleutels}!"], "Twee keer *-t*: ik.", x="سديت"),
    na(VT, "Hebben jullie gewonnen?", "{واش /}{/نتوما }ربحتو", "*wāš rbəḥtu?*", x="ربحنا"),
]
les(1, 3, "H07", "Herhaling blok 7", "De verleden tijd en vroeger", ["vertellen wat er gisteren en vorige week gebeurde.", "zeggen wat er niet gebeurde.", "vertellen hoe het vroeger was."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 25 tot en met 28 in je flashcards; hieronder komen ze door elkaar terug.")
