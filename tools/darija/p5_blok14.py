"""Darija, jaar 2 periode 5 blok 14: L53 t/m L56 en H14.  Gebruik: py tools/darija/p5_blok14.py (na werkwoorden_p5.py)"""
from dlib import *
tags(da_recept="Een recept uitleggen", da_verdubbeld="Laten doen: de dubbele middelste letter", da_dubbel="Werkwoorden als ḥəll, sədd, ḥəṭṭ", da_wonen="Wonen en huren", da_lijdend="Het is gebeurd: werkwoorden met t-", da_reparatie="Een probleem laten oplossen")
V, D, LE, VE, GB, HH, KA, BI, VO, VT, SK = "da-woorden", "da-gesprek", "da-lezen", "da-vertellen", "da-gebiedend", "da-hem-haar", "da-kaal", "da-bijzin", "da-volgorde", "da-verleden", "da-souk"
RC, VD, DB, WO, LY, RP = "da-recept", "da-verdubbeld", "da-dubbel", "da-wonen", "da-lijdend", "da-reparatie"

# ───────────────────────────── L53 ─────────────────────────────
wd = woorden(2, 5, "L53", """
وصفة | wəṣfa | recept | zelfstandig naamwoord
مقادير | maqādīr | ingrediënten, hoeveelheden | zelfstandig naamwoord (meervoud)
قطع | qəṭṭəʿ | snijd | werkwoord
قشر | qəššər | schil | werkwoord
خلط | xəlləṭ | meng, roer | werkwoord
قلي | qli | bak, frituur | werkwoord
سلق | sləq | kook (in water) | werkwoord
فور | fuwwər | stoom | werkwoord | Couscous stoom je drie keer.
ذوق | dūq | proef | werkwoord | | دوق
توم | tūma | knoflook | zelfstandig naamwoord | | تومة
قزبر | qəzbur | koriander | zelfstandig naamwoord | | قصبر
معدنوس | mʿədnus | peterselie | zelfstandig naamwoord
سكينجبير | skinjbīr | gember | zelfstandig naamwoord | | سكنجبير
زعفران | zəʿfrān | saffraan | zelfstandig naamwoord
قرفة | qərfa | kaneel | zelfstandig naamwoord
دقيق | dqīq | meel | zelfstandig naamwoord | | طحين
عجين | ʿjīn | deeg | zelfstandig naamwoord | | عجينة
طنجرة | ṭənjra | kookpan | zelfstandig naamwoord
مقلة | məqla | koekenpan | zelfstandig naamwoord | | مقلى
كوكوط | kukuṭ | snelkookpan | zelfstandig naamwoord | Uit het Frans (*cocotte*).
موس | mūs | mes | zelfstandig naamwoord
فرشيطة | fəršīṭa | vork | zelfstandig naamwoord
عافية | ʿāfya | vuur | zelfstandig naamwoord | Betekent letterlijk *welzijn*: men noemt het vuur liever niet bij zijn naam.
بنة | bənna | lekkere smaak | zelfstandig naamwoord | Familie van «بنين».
""")
gr = [
    gram("Een dubbele letter in het midden",
        vb("""قطع البصلة وقشر البطاطا. | qəṭṭəʿ l-bəṣla u qəššər l-baṭāṭa. | Snijd de ui en schil de aardappelen.
خلط الدقيق مع الما. | xəlləṭ d-dqīq mʿa l-ma. | Meng het meel met het water."""),
        tekst("Veel keukenwerkwoorden hebben een **dubbele middelste letter**: *qəṭṭəʿ, qəššər, xəlləṭ, ṭəyyəb, fuwwər*. Ze vervoegen heel regelmatig:"),
        tabel(["Wie", "Heden", "Verleden"], [[a[0], a[1], b[1]] for a, b in zip(vtabel("qettee", "ana nti huwa hna huma", "heden", False), vtabel("qettee", "ana nti huwa hna huma", "verleden", False))], [1, 2]),
        waarom("De dubbele letter maakt een werkwoord **krachtiger of vaker**. Snijden is geen enkele haal, maar hak-hak-hak. Je herkent het patroon van de beroepen uit les 46: een *xəbbāz* bakt steeds weer."),
        letop("Zeg de letter echt twee keer zo lang. *Qṭəʿ* (oversteken, afbreken) is een ander werkwoord dan *qəṭṭəʿ* (in stukken snijden).")),
    gram("Een recept vertellen",
        tabel(["Manier", "Darija", "Nederlands"], [
            ["opdracht", "قطع اللحم|qəṭṭəʿ l-lḥəm", "snijd het vlees"], ["jij-vorm", "كاتقطع اللحم|kaṭqəṭṭəʿ l-lḥəm", "je snijdt het vlees"], ["wij-vorm", "كانقطعو اللحم|kanqəṭṭʿu l-lḥəm", "we snijden het vlees"]], [1]),
        tekst("Alle drie zijn goed. In een filmpje hoor je meestal de *wij*-vorm, aan de telefoon met je moeder de opdracht."),
        waarom("Een recept is niets anders dan een verhaal in volgorde. Gebruik dus je wegwijzers uit les 52: «أول حاجة», «من بعد», «حتى», «ف اللخر».")),
    gram("Erbij, eruit, erop: korte woorden met een uitgang",
        vb("""خود الطنجرة ودير فيها الزيت. | xūd ṭ-ṭənjra u dīr fīha z-zīt. | Neem de pan en doe er olie in.
زيد عليه شوية د الملحة. | zīd ʿlīh šwiyya d l-məlḥa. | Voeg er een beetje zout aan toe.
خليه يطيب نص ساعة. | xəllīh yṭīb nəṣṣ sāʿa. | Laat het een half uur koken."""),
        tekst("*Erin* is **fīh / fīha**, *erbij, erop* is **ʿlīh / ʿlīha**, *ermee* is **bīh / bīha**. Je kiest naar het geslacht van het ding."),
        waarom("Het Nederlandse *er* is een joker. Het Darija zegt precies waarin: *fīha* wijst naar de pan (vrouwelijk), *fīh* naar het deeg (mannelijk)."),
        letop("*Koken* heeft twee kanten: «كانطيب اللحم» (*ik kook het vlees*), «اللحم كايطيب» (*het vlees kookt, wordt gaar*). In het eerste is de letter dubbel, in het tweede niet. In les 54 lees je waarom.")),
    gram("Recept: kip met citroen",
        vb("""أول حاجة، قطعي البصلة وقشري التوم. | ʾuwwəl ḥāja, qəṭṭʿi l-bəṣla u qəššri t-tūma. | Snijd eerst de ui en pel de knoflook. (tegen een vrouw)
ديري الزيت ف الطنجرة، ومن بعد الدجاج. | dīri z-zīt f ṭ-ṭənjra, u mən bəʿd d-djāj. | Doe olie in de pan en daarna de kip.
زيدي عليه السكينجبير، الزعفران والقزبر. | zīdi ʿlīh s-skinjbīr, z-zəʿfrān u l-qəzbur. | Voeg er gember, saffraan en koriander aan toe.
شحال ديال الما؟ | šḥāl dyāl l-ma? | Hoeveel water?
غير كاس. خليه يطيب بشوية حتى يولي رطب. | ġīr kās. xəllīh yṭīb b-šwiyya ḥtta ywəlli rṭəb. | Maar één glas. Laat het zachtjes koken tot het mals is.
ف اللخر زيدي الزيتون والليمون. ما تنسايش تذوقي! | f l-ləxxər zīdi z-zītūn u l-līmūn. ma tənsāyš tdūqi! | Voeg op het eind de olijven en de citroen toe. Vergeet niet te proeven!"""),
        letop("Vraag nooit naar grammen. Het antwoord is altijd «شوية», «قبطة» (*qəbṭa*, een bosje) of «على حساب» (*ʿla ḥsāb*, op gevoel).")),
]
R1 = "أول حاجة كانسلقو البيض. من بعد كانقطعو المطيشة والبصلة صغار، وكانخلطوهم مع الزيت والكمون. ف اللخر كانزيدو البيض من الفوق. ما كانديروش الثوم."
R1 = R1.replace("الثوم", "التوم")
oef = [
    ("Woorden herkennen", [
        ko(RC, "توم | knoflook\nقرفة | kaneel\nمعدنوس | peterselie\nدقيق | meel\nعجين | deeg"),
        ko(RC, "طنجرة | kookpan\nموس | mes\nفرشيطة | vork\nعافية | vuur\nوصفة | recept"),
        lu(RC, "قشر البطاطا", "Wat hoor je?", ["Schil de aardappelen.", "Snijd de aardappelen.", "Kook de aardappelen."], "Je hoorde *qəššər*."),
        mk(RC, "Hoe maak je couscous gaar?", ["كاتفورو", "كاتقليه", "كاتقشرو"], "Stomen: *fuwwər*.", x="فور"),
    ]),
    ("De dubbele letter", [
        vh(RC, "Vervoeg in het heden: «قطع» (snijden)", "qettee", "ana nti huwa", "De dubbele *ṭ* blijft."),
        vt(RC, "Vervoeg in het verleden: «خلط» (mengen)", "khellet", "ana hiya hna", "*-t, -at, -na*."),
        vh(RC, "Geef de opdracht van «قطع»:", "qettee", "nta nti ntuma", "*qəṭṭəʿ, qəṭṭʿi, qəṭṭʿu*.", tijd="gebiedend"),
        iv(RC, "خود المقلة ودير ___ الزبدة.", "Neem de koekenpan en doe er boter in.", ["فيها", "فيه", "عليهم"], "«مقلة» is vrouwelijk.", x="مقلة"),
        iv(RC, "الحريرة خفيفة، زيد ___ شوية د الدقيق.", "De soep is dun, doe er wat meel bij.", ["عليها", "عليه", "منها"], "«حريرة» is vrouwelijk: *ʿlīha*.", x="دقيق"),
    ]),
    ("Een recept volgen", [
        mk(LE, "Wat kook je eerst?", ["de eieren", "de tomaten", "de uien"], "*kansəlqu l-bīḍ*.", ar=R1),
        mk(LE, "Wat gaat er **niet** in?", ["knoflook", "komijn", "olie"], "*ma kandīrūš t-tūma*.", ar=R1),
        od(RC, "Laat het vlees een uur koken.", "خلي اللحم يطيب ساعة.", "«خلي» + kaal werkwoord."),
        od(RC, "Snijd de tomaten klein en meng ze met de olie.", "قطع المطيشة صغيرة وخلطها مع الزيت.", "«مطيشة» is enkelvoud: *-ha*."),
        lu(RC, "زيد الملحة ف اللخر", "Wanneer doe je het zout erbij?", ["op het eind", "aan het begin", "halverwege"], "*f l-ləxxər*."),
    ]),
    ("Vertalen", [
        an(RC, "شنو هي المقادير ديال هاد الوصفة؟", "šnu hiya l-maqādīr dyāl had l-wəṣfa?", ["wat zijn de ingrediënten {van/voor} dit recept?"], "«مقادير»: ingrediënten.", x="مقادير"),
        an(RC, "الطاجين طاب على العافية بشوية.", "ṭ-ṭājīn ṭāb ʿla l-ʿāfya b-šwiyya.", ["de tajine {is langzaam op het vuur gaar geworden/kookte langzaam op het vuur/werd langzaam gaar op het vuur/heeft langzaam op het vuur gekookt/is langzaam gaar geworden op het vuur}"], "«طاب»: het werd gaar.", x="عافية"),
        na(RC, "Snijd de ui. (tegen een man)", "قطع {البصلة/البصل}", "*qəṭṭəʿ l-bəṣla*.", x="قطع"),
        na(RC, "Ik meng het meel met water.", "{/أنا }كانخلط {الدقيق/الطحين} {مع الما/بالما/مع ما}", "*kanxəlləṭ d-dqīq mʿa l-ma*.", x="خلط"),
        na(RC, "Proef! (tegen een vrouw)", "{ذوقي/دوقي}", "*dūqi*.", x="ذوق"),
    ]),
    ("Zelf spreken", [spreek(RC, "Leg hardop een recept uit dat je goed kent, van boodschappen tot opdienen, alsof je iemand belt. Minstens tien stappen met wegwijzers.",
        """أول حاجة غسلي الخضرة وقطعيها كبيرة. | ʾuwwəl ḥāja ġəsli l-xəḍra u qəṭṭʿīha kbīra. | Was eerst de groente en snijd die grof.
من بعد ديريها ف الطنجرة وزيدي عليها الما. خليها تطيب حتى توجد. | mən bəʿd dīrīha f ṭ-ṭənjra u zīdi ʿlīha l-ma. xəllīha ṭṭīb ḥtta tūjəd. | Doe hem daarna in de pan en voeg water toe. Laat koken tot het klaar is.""",
        ["Ik gebruikte minstens zes keukenwerkwoorden.", "Ik gebruikte *fīh / fīha* en *ʿlīh / ʿlīha*.", "Ik zei hoelang het moet koken met *xəllīh*.", "Ik gebruikte vier wegwijzers."],
        "Kook een keer met een Marokkaans filmpje zonder ondertiteling. Je ziet wat je hoort.")]),
]
toets = [
    ko(RC, "قزبر | koriander\nسكينجبير | gember\nزعفران | saffraan\nمقلة | koekenpan\nبنة | lekkere smaak"),
    mk(RC, "Wat doe je met een «موس»?", ["snijden", "roeren", "stomen"], "Een mes.", x="موس"),
    mk(RC, "Wat geeft de dubbele letter in *qəṭṭəʿ* aan?", ["krachtiger of vaker", "verleden tijd", "dat een vrouw het doet"], "Hak-hak-hak."),
    mk(RC, "Hoe zeg je \"Doe er zout in\" (in de pan, «طنجرة»)?", ["دير فيها الملحة", "دير فيه الملحة", "دير عليه الملحة"], "«طنجرة» is vrouwelijk.", x="طنجرة"),
    mk(RC, "Wat betekent «خليه يبرد»?", ["Laat het afkoelen.", "Het is afgekoeld.", "Zet het in de koelkast."], "«خلي» + kaal werkwoord.", x="خليت"),
    lu(RC, "قلي الحوت ف الزيت سخونة", "Wat doe je met de vis?", ["bakken in hete olie", "koken in water", "stomen"], "*qli … f z-zīt sxūna*."),
    lu(RC, "خاصنا نص كيلو د الدقيق وجوج بيضات", "Wat is er nodig?", ["een pond meel en twee eieren", "een kilo meel en twee eieren", "een pond meel en tien eieren"], "*nəṣṣ kīlu … jūj bīḍāt*."),
    iv(RC, "___ البطاطا قبل ما تقطعيها.", "Schil de aardappelen voordat je ze snijdt. (tegen een vrouw)", ["قشري", "قشر", "كاتقشري"], "Opdracht, vrouw.", x="قشر"),
    vh(RC, "Zet «قطع» (snijden) in de toekomst:", "qettee", "ana huwa hna", "*ġādi nqəṭṭəʿ, yqəṭṭəʿ, nqəṭṭʿu*.", tijd="toekomst"),
    od(RC, "Kook de eieren tien minuten.", "سلق البيض عشرة د الدقايق.", "3 tot en met 10: «د» + meervoud."),
    an(RC, "العجين خاصو يرتاح ساعة.", "l-ʿjīn xəṣṣu yərtāḥ sāʿa.", ["het deeg moet {een/één} uur rusten"], "Het deeg *moet hij-rust*.", x="عجين"),
    na(RC, "Heb je het recept? (tegen een man)", "{واش /}عندك الوصفة", "*wāš ʿəndək l-wəṣfa?*", x="وصفة"),
    na(RC, "We snijden het vlees.", "{/حنا }كانقطعو اللحم", "*kanqəṭṭʿu l-lḥəm*.", x="قطع"),
]
les(2, 5, "L53", "In de keuken", "Een recept uitleggen", ["een recept stap voor stap uitleggen.", "werkwoorden met een dubbele middelste letter gebruiken.", "*erin, erbij, ermee* zeggen met *fīh, ʿlīh, bīh*."], wd, gr, oef, toets)

# ───────────────────────────── L54 ─────────────────────────────
wd = woorden(2, 5, "L54", """
فيقني | fiyyəqni | maak me wakker;hij maakte me wakker | werkwoord
ضحكني | ḍəḥḥəkni | hij liet me lachen | werkwoord
بكاني | bəkkāni | hij maakte me aan het huilen | werkwoord
خوفني | xuwwəfni | hij maakte me bang | werkwoord
فرحني | fərrəḥni | hij maakte me blij | werkwoord
فهمني | fəhhəmni | leg het me uit;hij legde me uit | werkwoord
قراني | qərrāni | hij gaf me les | werkwoord
علمني | ʿəlləmni | leer me;hij leerde me | werkwoord
خرج الزبل | xərrəj z-zbəl | zet het vuilnis buiten | uitdrukking
دخل الحوايج | dəxxəl l-ḥwāyəj | haal de spullen binnen | uitdrukking
نعس الدري | nəʿʿəs d-dərri | breng het kind naar bed | uitdrukking
لبس الدري | ləbbəs d-dərri | kleed het kind aan | uitdrukking
وكل | wəkkəl | geef te eten, voer | werkwoord
رجع الكتاب | rəjjəʿ l-ktāb | breng het boek terug | uitdrukking
سكت | səkkət | maak stil | werkwoord | Zonder dubbele *k* is het *zwijg*: «سكت» (*skət*).
ركب | rəkkəb | zet in elkaar, installeer | werkwoord
طلع الصوت | ṭəlləʿ ṣ-ṣūt | zet het geluid harder | uitdrukking
نقص الصوت | nəqqəṣ ṣ-ṣūt | zet het geluid zachter | uitdrukking
زبل | zbəl | vuilnis | zelfstandig naamwoord
دري | dərri | kind, jongetje | zelfstandig naamwoord | Meervoud: «دراري».
""")
gr = [
    gram("Zelf doen of laten doen",
        vb("""الكلب خرج. | l-kəlb xrəj. | De hond ging naar buiten.
خرجت الكلب. | xərrəjt l-kəlb. | Ik liet de hond uit.
فقت مع السبعة، ومن بعد فيقت الولاد. | fəqt mʿa s-səbʿa, u mən bəʿd fiyyəqt l-wlād. | Ik werd om zeven uur wakker en daarna maakte ik de kinderen wakker."""),
        tekst("Verdubbel de middelste letter en een werkwoord krijgt een **duwtje**: iemand *doet het niet zelf*, maar **laat het gebeuren**."),
        tabel(["Zelf", "Laten", "Nederlands"], [
            ["خرج|xrəj", "خرّج|xərrəj", "naar buiten gaan / brengen"], ["دخل|dxəl", "دخّل|dəxxəl", "binnenkomen / binnenhalen"], ["ضحك|ḍḥək", "ضحّك|ḍəḥḥək", "lachen / aan het lachen maken"], ["فهم|fhəm", "فهّم|fəhhəm", "begrijpen / uitleggen"], ["قرا|qra", "قرّى|qərra", "leren / lesgeven"], ["فاق|fāq", "فيّق|fiyyəq", "wakker worden / maken"]], [0, 1]),
        waarom("Het Nederlands had dit vroeger ook: *drinken – drenken* (laten drinken), *vallen – vellen* (laten vallen), *zitten – zetten* (laten zitten). Bij ons is het versteend, in het Darija werkt het nog bij bijna elk werkwoord. Je kunt nu dus tientallen woorden raden."),
        letop("In gewone tekst zie je het verschil niet: «خرج» kan *xrəj* of *xərrəj* zijn. Staat er iets achter wat naar buiten gaat, dan is het dubbel.")),
    gram("Wie laat wie?",
        vb("""هاد الفيلم بكاني. | had l-film bəkkāni. | Deze film maakte me aan het huilen.
ختي ضحكاتنا بزاف. | xti ḍəḥḥkātna bəzzāf. | Mijn zus liet ons erg lachen.
الحكاية ما خوفاتهاش. | l-ḥikāya ma xuwwfāthāš. | Het verhaal maakte haar niet bang."""),
        tekst("Degene bij wie het gebeurt, plak je aan het werkwoord: *-ni, -k, -u, -ha…* Je kent dat uit les 37."),
        waarom("Een gewoon werkwoord als *huilen* heeft maar één persoon nodig. Met het duwtje komen er twee: wie duwt en wie huilt. Daarom staat er bijna altijd een uitgang of een naam achter.")),
    gram("De verdubbeling van een bijvoeglijk naamwoord",
        tabel(["Hoe iets is", "Het zo maken", "Nederlands"], [
            ["كبير|kbīr", "كبّر|kəbbər", "groter maken, opvoeden"], ["نقي|nqi", "نقّى|nəqqa", "schoonmaken"], ["سخون|sxūn", "سخّن|səxxən", "opwarmen"], ["بارد|bārəd", "برّد|bərrəd", "afkoelen"], ["واجد|wājəd", "وجّد|wəjjəd", "klaarmaken"]], [0, 1]),
        waarom("Hetzelfde duwtje, maar nu op een eigenschap: *warm* → *warm maken*. Zo haal je uit één woord meteen een tweede.")),
    gram("Gesprek: een drukke ochtend",
        vb("""فيقي الدراري، راه معطلين! | fiyyqi d-drāri, rāh mʿəṭṭlīn! | Maak de kinderen wakker, ze zijn te laat!
فيقتهم. لبستي الصغير؟ | fiyyəqthum. ləbbəsti ṣ-ṣġīr? | Dat heb ik gedaan. Heb jij de kleinste aangekleed?
إييه، ووكلتو. شكون غادي يوصلهم للمدرسة؟ | iyyəh, u wəkkəltu. škun ġādi ywəṣṣəlhum l-l-mədrāsa? | Ja, en ik heb hem te eten gegeven. Wie brengt ze naar school?
أنا. غير خليني نخرج الزبل. | āna. ġīr xəllīni nxərrəj z-zbəl. | Ik. Laat me alleen het vuilnis buitenzetten.
ونقص الصوت ديال التلفازة، عافاك! | u nəqqəṣ ṣ-ṣūt dyāl t-tlfāza, ʿāfāk! | En zet de televisie zachter, alsjeblieft!
والقط؟ شكون وكلو؟ | u l-qəṭṭ? škun wəkklu? | En de kat? Wie heeft die gevoerd?"""),
        letop("Tel de duwtjes: *fiyyqi, ləbbəsti, wəkkəltu, ywəṣṣəl, nxərrəj, nəqqəṣ*. In een huis met kinderen doe je de hele dag niets anders.")),
]
oef = [
    ("Woorden herkennen", [
        ko(VD, "ضحكني | hij liet me lachen\nبكاني | hij maakte me aan het huilen\nخوفني | hij maakte me bang\nفرحني | hij maakte me blij\nقراني | hij gaf me les"),
        ko(VD, "وكل | geef te eten\nركب | zet in elkaar\nسكت | maak stil\nزبل | vuilnis\nدري | kind"),
        lu(VD, "نقص الصوت", "Wat moet je doen?", ["het geluid zachter zetten", "het geluid harder zetten", "de televisie uitzetten"], "*nəqqəṣ ṣ-ṣūt*."),
        mk(VD, "Je begrijpt iets niet en vraagt om uitleg. Wat zeg je?", ["فهمني", "فيقني", "ضحكني"], "*Laat me begrijpen.*", x="فهمني"),
    ]),
    ("Zelf of laten?", [
        mk(VD, "Wat betekent «خرجت الزبل»?", ["Ik zette het vuilnis buiten.", "Ik ging naar buiten met vuilnis.", "Het vuilnis ging naar buiten."], "Er staat iets achter: *xərrəjt*.", x="خرج الزبل"),
        mk(VD, "Hoe klinkt het werkwoord in \"Ik gaf hem les\"?", ["*qərrītu*", "*qrītu*", "*qrīt*"], "Dubbele *r*: laten leren.", x="قراني"),
        iv(VD, "الدري ناعس، ما ___!", "Het kind slaapt, maak het niet wakker!", ["تفيقوش", "تفيقش", "يفيقش"], "Verbod met *-u* (hem): *ma tfiyyqūš*.", x="فيقني"),
        iv(VD, "القهوة باردة، بغيت ___.", "De koffie is koud, ik wil hem opwarmen.", ["نسخنها", "نبردها", "نشربها"], "Van «سخون»: *səxxən*.", x="سخون"),
        vh(VD, "Vervoeg in het heden: «خرج» (naar buiten brengen)", "kherrej", "ana hiya huma", "Dubbele *r*: *kanxərrəj*."),
        vt(VD, "Vervoeg in het verleden: «فيق» (wakker maken)", "fiyeq", "ana huwa hiya", "*fiyyəqt, fiyyəq, fiyyqat*."),
    ]),
    ("Zinnen bouwen", [
        od(VD, "Mijn vader leerde me autorijden.", "با علمني نسوق.", "«علم» + *-ni* + kaal werkwoord."),
        od(VD, "Breng het boek terug naar de juf.", "رجع الكتاب للمعلمة.", "*rəjjəʿ*: laten terugkeren."),
        lu(VD, "لبسي الدري حيت الجو بارد", "Wat moet de vrouw doen?", ["het kind aankleden", "zich aankleden", "het kind naar bed brengen"], "*ləbbsi d-dərri*."),
    ]),
    ("Vertalen", [
        an(VD, "القصة ديالك ضحكاتني.", "l-qiṣṣa dyālək ḍəḥḥkātni.", ["{je/jouw} verhaal {liet me lachen/maakte me aan het lachen/heeft me laten lachen/heeft me aan het lachen gemaakt}"], "«قصة» is vrouwelijk: *-at-ni*.", x="ضحكني"),
        an(VD, "شكون علمك الدارجة؟", "škun ʿəlləmk d-dārija?", ["wie {heeft je Darija geleerd/leerde je Darija/heeft jou Darija geleerd/leerde jou Darija}?"], "*ʿəlləm*: laten weten.", x="علمني"),
        na(VD, "Maak me om zeven uur wakker. (tegen een man)", "فيقني مع السبعة", "*fiyyəqni mʿa s-səbʿa*.", x="فيقني"),
        na(VD, "Ik heb de kat eten gegeven.", "{/أنا }{وكلت/عطيت الماكلة ل}{ القط/القط}", "*wəkkəlt l-qəṭṭ*.", x="وكل"),
        na(VD, "Hij maakte me blij.", "{/هو }فرحني", "*fərrəḥni*.", x="فرحني"),
    ]),
    ("Zelf spreken", [spreek(VD, "Vertel hardop wie jou wat heeft geleerd, en wat jou aan het lachen maakt, bang maakt, blij maakt en wakker maakt. Beschrijf daarna een drukke ochtend thuis.",
        """جداتي علماتني نطيب الكسكسو. | jəddāti ʿəllmātni nṭəyyəb l-ksəksu. | Mijn oma leerde me couscous maken.
ولدي كايضحكني كل نهار، ولكن كايفيقني مع الخمسة! | wəldi kayḍəḥḥəkni kul nhār, walākin kayfiyyəqni mʿa l-xəmsa! | Mijn zoon maakt me elke dag aan het lachen, maar hij maakt me om vijf uur wakker!""",
        ["Ik gebruikte minstens acht werkwoorden met een duwtje.", "Ik plakte *-ni* of een andere uitgang eraan.", "Ik sprak de dubbele letter echt lang uit.", "Ik gebruikte verleden en heden."],
        "Neem een werkwoord dat je kent, verdubbel het midden en vraag aan een Marokkaan of het bestaat. Meestal wel.")]),
]
toets = [
    ko(VD, "فهمني | leg het me uit\nعلمني | leer me\nنعس الدري | breng het kind naar bed\nخرج الزبل | zet het vuilnis buiten\nطلع الصوت | zet het geluid harder"),
    mk(VD, "Wat doet de dubbele letter met een werkwoord?", ["je laat het een ander doen", "je doet het vroeger", "je doet het niet"], "Een duwtje."),
    mk(VD, "Wat is de *laten*-vorm van «ضحك» (lachen)?", ["*ḍəḥḥək*", "*ḍḥəkt*", "*kayḍḥək*"], "Dubbele middelste letter.", x="ضحكني"),
    mk(VD, "Wat betekent «ما تخوفنيش»?", ["Maak me niet bang.", "Ik ben niet bang.", "Wees niet bang."], "«خوفني»: hij maakte me bang.", x="خوفني"),
    mk(VD, "Welk Nederlands paar werkt net zo?", ["*drinken – drenken*", "*lopen – liep*", "*huis – huizen*"], "Drenken is laten drinken."),
    lu(VD, "المعلم فهمنا الدرس مزيان", "Wat hoor je?", ["De leraar legde ons de les goed uit.", "De leraar begreep de les goed.", "Wij begrepen de leraar goed."], "*fəhhəmna*: hij liet ons begrijpen."),
    lu(VD, "دخلي الحوايج، كاتصب الشتا", "Waarom moeten de spullen naar binnen?", ["Het regent.", "Het waait.", "Het is nacht."], "*katṣəbb š-šta*."),
    iv(VD, "البارح الفيلم ___ وما نعستش.", "Gisteren maakte de film me bang en ik sliep niet.", ["خوفني", "خفت", "خوفها"], "*-ni*: mij.", x="خوفني"),
    vh(VD, "Zet «فيق» (wakker maken) in de toekomst:", "fiyeq", "ana huwa hna", "*ġādi nfiyyəq, yfiyyəq, nfiyyqu*.", tijd="toekomst"),
    od(VD, "Ze gaf de baby te eten en bracht hem naar bed.", "وكلات الدري ونعساتو.", "Twee duwtjes; de tweede met *-u*."),
    an(VD, "سكت الكلب، الجيران ناعسين.", "səkkət l-kəlb, j-jīrān nāʿsīn.", ["{maak de hond stil/laat de hond stil zijn/laat de hond zwijgen}{,/} de buren slapen"], "*səkkət*: stil maken.", x="سكت"),
    na(VD, "Leer me koken. (tegen een man)", "علمني نطيب", "*ʿəlləmni nṭəyyəb*.", x="علمني"),
    na(VD, "Ik zette het vuilnis buiten.", "{/أنا }خرجت الزبل", "*xərrəjt z-zbəl*.", x="خرج الزبل"),
]
les(2, 5, "L54", "Laten doen", "Iemand iets laten doen of leren", ["zeggen dat ik iets laat gebeuren.", "nieuwe werkwoorden maken met een dubbele letter.", "het verschil horen tussen *xrəj* en *xərrəj*."], wd, gr, oef, toets)

# ───────────────────────────── L55 ─────────────────────────────
wd = woorden(2, 5, "L55", """
كرا | kra | huur | zelfstandig naamwoord
كاري | kāri | huurder;ik huur | deelwoord
سمسار | səmsār | makelaar, tussenpersoon | zelfstandig naamwoord
عمارة | ʿimāra | flatgebouw | zelfstandig naamwoord
صونصور | ṣunṣūr | lift | zelfstandig naamwoord | Uit het Frans (*ascenseur*).
عساس | ʿəssās | bewaker, portier | zelfstandig naamwoord
سانديك | sandīk | beheerder van het gebouw | zelfstandig naamwoord | Uit het Frans (*syndic*).
مفروش | məfrūš | gemeubileerd | bijvoeglijk naamwoord
خاوي | xāwi | leeg | bijvoeglijk naamwoord
مشمس | mšəmməs | zonnig, licht | bijvoeglijk naamwoord
هاني | hāni | rustig, stil | bijvoeglijk naamwoord
مطل على | mṭəll ʿla | met uitzicht op | uitdrukking
أڤونص | avunṣ | voorschot, aanbetaling | zelfstandig naamwoord | Uit het Frans (*avance*). | أفونص;لافونص
فاتورة | fatūra | rekening | zelfstandig naamwoord
صداع | ṣdāʿ | lawaai, herrie | zelfstandig naamwoord
رحيل | rḥīl | verhuizing | zelfstandig naamwoord
رحلت | rḥəlt | ik verhuisde | werkwoord
گاراج | garāj | garage | zelfstandig naamwoord
صباغة | ṣbāġa | verf | zelfstandig naamwoord
زليج | zəllīj | tegels, zellige | zelfstandig naamwoord
صونيط | ṣunīṭ | deurbel | zelfstandig naamwoord | Uit het Frans (*sonnette*).
متر مربع | mitr mrəbbəʿ | vierkante meter | uitdrukking
حليت | ḥəllīt | ik deed open | werkwoord
شديت | šəddīt | ik pakte vast, ik hield vast | werkwoord
""")
gr = [
    gram("Korte werkwoorden met een dubbel eind: ḥəll, sədd, ḥəṭṭ",
        vb("""حليت الباب ولقيت الدار خاوية. | ḥəllīt l-bāb u lqīt d-dār xāwya. | Ik deed de deur open en vond het huis leeg.
فين حطيتي السوارت؟ | fīn ḥəṭṭīti s-swārət? | Waar heb je de sleutels neergelegd?"""),
        tekst("Bij deze werkwoorden zijn de laatste twee letters gelijk. In het verleden schuift er een **-ī-** tussen de stam en de uitgang:"),
        tabel(["Wie", "Openen", "Neerleggen"], [[a[0], a[1], b[1]] for a, b in zip(vtabel("hell", "ana nta huwa hiya hna huma", "verleden", False), vtabel("hett", "ana nta huwa hiya hna huma", "verleden", False))], [1, 2]),
        waarom("*Ḥəll-t* zou op drie medeklinkers eindigen en dat krijgt niemand uit zijn mond. Het Darija leent de oplossing van *mšīt* en *bġīt*: een *-ī-*. Bij *hij* en *zij* is er geen botsing, dus daar gebeurt niets."),
        letop("Zo gaan ook: *sədd* (sluiten), *rədd* (teruggeven), *šədd* (vastpakken), *ḥəss* (voelen), *ḍənn* (denken), *dəqq* (kloppen).")),
    gram("Huren: twee kanten van één werkwoord",
        vb("""كاري برطمة ف الطابق التالت. | kāri bərṭma f ṭ-ṭābəq t-tālət. | Ik huur een appartement op de derde verdieping. (een man)
مول الدار كرا ليا بالشهر. | mūl d-dār kra liya b š-šhər. | De eigenaar verhuurde aan mij per maand."""),
        tekst("«كرا» is *huren* én *verhuren*. Staat er «ل» bij (*kra liya*), dan is het verhuren."),
        waarom("Voor de taal is het één handeling tussen twee mensen. Net als *lenen* bij ons: *ik leen een boek* kan ook twee kanten op. Het kleine woordje *liya* of *mən ʿənd* vertelt wie wat doet."),
        letop("Een kaart kan twee kanten hebben: «كرا» is ook het zelfstandig naamwoord *huur*. «شحال الكرا؟»: *hoeveel is de huur?*")),
    gram("Een woning bespreken",
        tabel(["Vraag", "Darija", "Nederlands"], [
            ["grootte", "شحال فيها د المتر؟|šḥāl fīha d l-mitr?", "hoeveel meter is het?"], ["kosten", "واش الما والضو داخلين؟|wāš l-ma u ḍ-ḍu dāxlīn?", "is het inclusief water en licht?"], ["ligging", "واش الحومة هانية؟|wāš l-ḥūma hānya?", "is de buurt rustig?"], ["wanneer", "فوقاش نقدر ندخل؟|fuqāš nəqdər ndxəl?", "wanneer kan ik erin?"]], [1]),
        waarom("«داخل» ken je als *binnen*. Hier is het *inbegrepen*: het zit binnen de prijs. Woorden die je al kent, krijgen in een nieuwe situatie een nieuwe betekenis. Raden mag.")),
    gram("Gesprek: een appartement bekijken",
        vb("""السلام عليكم، على البرطمة اللي للكرا. واش مازال كاينة؟ | s-salāmu ʿlīkum, ʿla l-bərṭma lli l-l-kra. wāš māzāl kāyna? | Goedendag, het gaat om het appartement dat te huur is. Is het er nog?
إييه، تفضلي. جوج بيوت وصالون، مشمسة وهانية. | iyyəh, tfəḍḍli. jūj byūt u ṣālūn, mšəmmsa u hānya. | Ja, kom binnen. Twee kamers en een woonkamer, zonnig en rustig.
زوينة. شحال الكرا؟ | zwīna. šḥāl l-kra? | Mooi. Hoeveel is de huur?
تلت آلاف درهم، وشهرين د الأڤونص. | tlət ālāf dərhəm, u šəhrayn d l-avunṣ. | Drieduizend dirham en twee maanden voorschot.
واش الجيران كايديرو الصداع؟ | wāš j-jīrān kaydīru ṣ-ṣdāʿ? | Maken de buren herrie?
لا أ لالة! العساس ما كايخلي حتى واحد. | la a lalla! l-ʿəssās ma kayxəlli ḥtta wāḥəd. | Nee mevrouw! De bewaker laat niemand toe.
خليني نفكر ونرد عليك غدا. | xəllīni nfəkkər u nrədd ʿlīk ġədda. | Laat me erover nadenken, ik laat het u morgen weten."""),
        letop("«نرد عليك» is *ik kom bij je terug, ik antwoord je*. Duizendtallen: «ألف», «ألفين», «تلت آلاف» (*tlət ālāf*).")),
]
oef = [
    ("Woorden herkennen", [
        ko(WO, "كرا | huur\nعمارة | flatgebouw\nصونصور | lift\nعساس | bewaker\nسمسار | makelaar"),
        ko(WO, "خاوي | leeg\nمفروش | gemeubileerd\nمشمس | zonnig\nهاني | rustig\nصداع | lawaai"),
        lu(WO, "الدار مطلة على البحر", "Wat is er bijzonder aan het huis?", ["uitzicht op zee", "dicht bij het station", "een grote garage"], "*mṭəlla ʿla l-bḥər*."),
        mk(WO, "Wat betaal je vooraf aan de eigenaar?", ["أڤونص", "صونصور", "رحيل"], "Een voorschot.", x="أڤونص"),
    ]),
    ("Werkwoorden als ḥəll", [
        vt(DB, "Zet «حط» (neerleggen) in de verleden tijd:", "hett", "ana huwa hiya", "Bij *ik* een *-ī-*."),
        vt(DB, "Zet «سد» (sluiten) in de verleden tijd:", "sedd", "nta hna huma", "*səddīti, səddīna, səddu*."),
        iv(DB, "شكون اللي ___ السرجم؟ أنا.", "Wie heeft het raam opengedaan? Ik.", ["حل", "حليت", "حلو"], "«شكون» + *hij*.", x="حليت"),
        iv(DB, "أنا اللي ___ السرجم.", "Ik ben degene die het raam opendeed.", ["حليت", "حل", "حلات"], "Ik: *ḥəllīt*.", x="حليت"),
        mk(DB, "Waarom zeg je *ḥəllīt* en niet *ḥəllt*?", ["drie medeklinkers op een rij zijn onuitspreekbaar", "omdat het een vrouw is", "omdat het vaker gebeurde"], "De *-ī-* maakt ruimte."),
        lu(DB, "ردينا الفلوس لمول الدار", "Wat deden ze?", ["het geld teruggeven", "het geld vragen", "de sleutel teruggeven"], "*rəddīna*: wij gaven terug."),
    ]),
    ("Een huis zoeken", [
        iv(WO, "واش الدار ___ ولا خاوية؟", "Is het huis gemeubileerd of leeg?", ["مفروشة", "مفروش", "مشمسة"], "«دار» is vrouwelijk.", x="مفروش"),
        od(WO, "Ik zoek een huis dat dicht bij mijn werk is.", "كانقلب على دار اللي تكون قريبة من الخدمة.", "Iets wat je nog zoekt: *lli tkūn* (*die zou zijn*).", ["كانقلب على دار قريبة من الخدمة. اللي تكون"]),
        od(WO, "We verhuisden omdat de buren veel herrie maakten.", "رحلنا حيت الجيران كانو كايديرو الصداع بزاف.", "Achtergrond: *kānu kay-*."),
    ]),
    ("Vertalen", [
        an(WO, "الكرا غالي ولكن الما والضو داخلين.", "l-kra ġāli walākin l-ma u ḍ-ḍu dāxlīn.", ["de huur is {hoog/duur}{,/} maar {water en licht/water en stroom/water en elektriciteit} zijn {inbegrepen/inclusief/erbij inbegrepen}"], "«داخلين»: inbegrepen.", x="كرا"),
        an(WO, "دق ف الباب، الصونيط خاسرة.", "dəqq f l-bāb, ṣ-ṣunīṭ xāsra.", ["klop op de deur{,/} de {bel/deurbel} is {kapot/stuk}"], "*dəqq f*: kloppen op.", x="صونيط"),
        na(WO, "Hoeveel is de huur?", "{شحال/بشحال} {/هو }الكرا", "*šḥāl l-kra?*", x="كرا"),
        na(DB, "Ik deed het raam dicht.", "{/أنا }سديت السرجم", "*səddīt s-sərjəm*.", x="سديت"),
        na(DB, "Ik legde de sleutel op tafel.", "{/أنا }حطيت الساروت {فوق/على} الطبلة", "*ḥəṭṭīt s-sārūt fūq ṭ-ṭəbla*.", x="حطيت"),
    ]),
    ("Zelf spreken", [spreek(WO, "Speel hardop een bezichtiging: vraag naar grootte, huur, inbegrepen kosten, buren en vervoer. Beschrijf daarna je eigen huis alsof je het wilt verhuren.",
        """عندي برطمة للكرا، ف الطابق الرابع، مع الصونصور. فيها تسعين متر. | ʿəndi bərṭma l-l-kra, f ṭ-ṭābəq r-rābəʿ, mʿa ṣ-ṣunṣūr. fīha təsʿīn mitr. | Ik heb een appartement te huur, op de vierde verdieping, met lift. Het is negentig meter.
واش كاين گاراج؟ — لا، ولكن المحطة قريبة. | wāš kāyn garāj? — la, walākin l-məḥəṭṭa qrība. | Is er een garage? — Nee, maar het station is dichtbij.""",
        ["Ik stelde vijf vragen over de woning.", "Ik noemde de huur en het voorschot.", "Ik gebruikte *ḥəllīt, səddīt* of *ḥəṭṭīt*.", "Ik beschreef mijn huis met minstens vijf eigenschappen."],
        "Zoek op een Marokkaanse advertentiesite naar «شقة للكراء» en probeer de eerste tien woorden te lezen.")]),
]
toets = [
    ko(WO, "فاتورة | rekening\nرحيل | verhuizing\nزليج | tegels\nصباغة | verf\nسانديك | beheerder van het gebouw"),
    mk(WO, "Wat doet een «عساس»?", ["het gebouw bewaken", "huizen verkopen", "de lift repareren"], "Bewaker, portier.", x="عساس"),
    mk(DB, "Hoe zeg je \"wij deden open\"?", ["حلينا", "حلنا", "حلو"], "Met *-ī-*.", x="حليت"),
    mk(DB, "Welk werkwoord werkt **niet** als «حل»?", ["كتب", "سد", "رد"], "«كتب» heeft drie verschillende letters.", x="كتبت"),
    mk(WO, "Wat betekent «كرا لينا الدار»?", ["Hij verhuurde het huis aan ons.", "Hij huurde het huis van ons.", "Wij huren het huis."], "*līna*: aan ons.", x="كاري"),
    lu(WO, "البرطمة ف الطابق الخامس وما كاينش الصونصور", "Wat is het nadeel?", ["vijfde verdieping zonder lift", "vierde verdieping zonder lift", "geen licht in huis"], "*l-xāməs*: de vijfde."),
    lu(WO, "الكرا ألفين وخمسمية درهم ف الشهر", "Hoeveel is de huur per maand?", ["2500 dirham", "2050 dirham", "1500 dirham"], "*ʾalfayn u xəmsmyya*."),
    iv(DB, "فين ___ الفاتورة؟", "Waar heb je de rekening neergelegd?", ["حطيتي", "حطيت", "حطو"], "Jij: *ḥəṭṭīti*.", x="فاتورة"),
    vt(DB, "Zet «رد» (teruggeven) in de verleden tijd:", "redd", "ana hiya hna", "*rəddīt, rəddat, rəddīna*."),
    od(WO, "De huurder die boven ons woont, is rustig.", "الكاري اللي ساكن الفوق منا هاني.", "«الفوق منا»: boven ons."),
    an(DB, "شديت الدري من يدو باش ما يطيحش.", "šəddīt d-dərri mən yəddu bāš ma yṭīḥš.", ["ik {hield/pakte} het {kind/jongetje} bij {zijn/de} hand {vast/} {zodat hij niet zou vallen/zodat hij niet viel/opdat hij niet zou vallen/zodat het niet zou vallen/zodat het niet viel}"], "«باش ما … ش»: zodat niet.", x="شديت"),
    na(WO, "Is de buurt rustig?", "{واش /}الحومة {هانية/مهدنة/هادئة}", "*wāš l-ḥūma hānya?*", x="هاني"),
    na(WO, "Het huis is leeg.", "الدار خاوية", "*d-dār xāwya*.", x="خاوي"),
]
les(2, 5, "L55", "Wonen en buren", "Een woning zoeken en bespreken", ["een woning bekijken en erover onderhandelen.", "werkwoorden als *ḥəll, sədd, ḥəṭṭ* vervoegen.", "over buren en overlast praten."], wd, gr, oef, toets)

# ───────────────────────────── L56 ─────────────────────────────
wd = woorden(2, 5, "L56", """
تسد | ttsədd | het ging dicht, het werd gesloten | werkwoord
تقطع | tqəṭṭəʿ | het scheurde, het brak af | werkwoord
تكتب | ttəktəb | het werd geschreven | werkwoord
تخسر | txəssər | het ging kapot | werkwoord
تصلح | tṣəlləḥ | het werd gemaakt, gerepareerd | werkwoord | | تصاوب
تسرق | ttəsrəq | het werd gestolen | werkwoord
تباع | ttbāʿ | het werd verkocht | werkwoord
ما كايخدمش | ma kayxdəmš | het doet het niet | uitdrukking | | ماكايخدمش
مشا الضو | mša ḍ-ḍu | de stroom is uitgevallen | uitdrukking | Letterlijk: *het licht ging weg*. | تقطع الضو
كايسيل | kaysīl | het lekt, het stroomt | werkwoord
پلومبي | plumbi | loodgieter | zelfstandig naamwoord | Uit het Frans (*plombier*). | بلومبي
تريسيان | trisyān | elektricien | zelfstandig naamwoord | Uit het Frans (*électricien*).
ميكانيسيان | mikanisyān | monteur | zelfstandig naamwoord | Uit het Frans.
روبيني | rubini | kraan | zelfstandig naamwoord | Uit het Frans (*robinet*).
قادوس | qādūs | afvoerpijp | zelfstandig naamwoord
ماكينة | mākina | machine | zelfstandig naamwoord | «ماكينة د الصابون»: wasmachine.
شوفو | šufu | boiler, geiser | zelfstandig naamwoord | Uit het Frans (*chauffe-eau*).
پانة | pāna | pech, storing | zelfstandig naamwoord | Uit het Frans (*panne*). | بانة
پياس | pyās | onderdeel | zelfstandig naamwoord | Uit het Frans (*pièce*). | بياس
گارانتي | garānti | garantie | zelfstandig naamwoord | | كارانتي
صلح | ṣəlləḥ | maak, repareer | werkwoord | | صاوب
مستعجل | mstəʿjəl | dringend;gehaast | bijvoeglijk naamwoord | | مزروب
""")
gr = [
    gram("Niemand deed het: de t- ervoor",
        vb("""الكاس تهرس. | l-kās thərrəs. | Het glas is gebroken.
الباب تسد. | l-bāb ttsədd. | De deur is dichtgegaan.
الطوموبيل تسرقات! | ṭ-ṭumubīl ttsərqat! | De auto is gestolen!"""),
        tekst("Weet je niet wie het deed, of wil je het niet zeggen? Zet dan een **t-** voor het werkwoord. Het ding waarmee iets gebeurt, wordt de hoofdpersoon:"),
        tabel(["Iemand doet het", "Het gebeurt", "Nederlands"], [
            ["هرس|hərrəs", "تهرس|thərrəs", "breken"], ["سد|sədd", "تسد|ttsədd", "dichtdoen / dichtgaan"], ["قطع|qəṭṭəʿ", "تقطع|tqəṭṭəʿ", "snijden / afbreken"], ["كتب|ktəb", "تكتب|ttəktəb", "schrijven / geschreven worden"], ["باع|bāʿ", "تباع|ttbāʿ", "verkopen / verkocht worden"]], [0, 1]),
        waarom("Het Nederlands heeft er een extra werkwoord voor nodig: *worden* (*het wordt verkocht*) of *is* (*het is gestolen*). Het Darija plakt er één letter voor. En het is een redder in nood: *l-kās thərrəs* betekent dat **niemand** iets fout deed. Kinderen leren het snel."),
        letop("Voor een korte stam hoor je de *t* lang: *ttsədd, ttbāʿ*. Geschreven wordt er maar één.")),
    gram("De t- vervoegt gewoon mee",
        tabel(["Wat", "Verleden", "Heden"], [
            ["het glas", "تهرس|thərrəs", "كايتهرس|kaythərrəs"], ["de deur (m)", "تسد|ttsədd", "كايتسد|kayttsədd"], ["de auto (v)", "تباعت|ttbāʿət", "كاتتباع|kattəttbāʿ"], ["de borden", "تهرسو|thərrsu", "كايتهرسو|kaythərrsu"]], [1, 2]),
        vb("""هاد الباب ما كايتسدش. | had l-bāb ma kayttsəddš. | Deze deur gaat niet dicht.
هادشي ما كايتاكلش! | hādši ma kayttākəlš! | Dit is niet te eten!"""),
        waarom("In het heden krijgt het er een betekenis bij: **het kan (niet)**. *Ma kayttākəlš* is *het wordt niet gegeten*, dus *het is niet te eten*. Hetzelfde trucje als *dat eet niet* in het Vlaams."),
        letop("Noem je de dader toch, gebruik dan gewoon de actieve zin: «الشفار سرق الطوموبيل».")),
    gram("Hulp regelen",
        tabel(["Stap", "Darija", "Nederlands"], [
            ["wat is er?", "الشوفو ما كايخدمش|š-šufu ma kayxdəmš", "de boiler doet het niet"], ["sinds wanneer?", "من البارح|mən l-bārəḥ", "sinds gisteren"], ["kan het gemaakt?", "واش كايتصلح؟|wāš kaytṣəlləḥ?", "is het te repareren?"], ["hoelang?", "شحال غادي ياخد؟|šḥāl ġādi yāxud?", "hoelang duurt het?"], ["hoe duur?", "شحال غادي تحسب عليا؟|šḥāl ġādi təḥsəb ʿliya?", "wat gaat u rekenen?"]], [1]),
        waarom("«ما كايخدمش» is letterlijk *hij werkt niet*. Net als bij ons kan een machine werken én kapot zijn. Met deze ene zin meld je elke storing.")),
    gram("Gesprek: water op de vloer",
        vb("""ألو، المعلم؟ عندي مشكل ف الكوزينة. الروبيني كايسيل. | ʾalu, l-mʿəlləm? ʿəndi muškil f l-kuzīna. r-rubini kaysīl. | Hallo, bent u de vakman? Ik heb een probleem in de keuken. De kraan lekt.
من فوقاش؟ | mən fuqāš? | Sinds wanneer?
من البارح. واليوم تقطع القادوس! الما ف كل بلاصة. | mən l-bārəḥ. u l-yūm tqəṭṭəʿ l-qādūs! l-ma f kul blāṣa. | Sinds gisteren. En vandaag brak de afvoerpijp! Er ligt overal water.
سد الما. أنا جاي من دابا نص ساعة. | sədd l-ma. āna jāy mən dāba nəṣṣ sāʿa. | Draai het water dicht. Ik kom over een half uur.
واش كايتصلح ولا خاصو يتبدل؟ | wāš kaytṣəlləḥ wəlla xəṣṣu yttbəddəl? | Is hij te maken of moet hij vervangen worden?
خاصني نشوفو. ما تخافش، كلشي كايتصلح! | xəṣṣni nšūfu. ma txāfš, kulši kaytṣəlləḥ! | Ik moet hem zien. Wees niet bang, alles is te maken!"""),
        letop("Een vakman spreek je aan met «المعلم» (*l-mʿəlləm*): meester. Het klinkt vol respect en helpt bij de prijs.")),
]
oef = [
    ("Woorden herkennen", [
        ko(RP, "پلومبي | loodgieter\nتريسيان | elektricien\nميكانيسيان | monteur\nروبيني | kraan\nماكينة | machine"),
        ko(LY, "تخسر | het ging kapot\nتسرق | het werd gestolen\nتباع | het werd verkocht\nتصلح | het werd gemaakt\nتسد | het ging dicht"),
        lu(RP, "مشا الضو", "Wat is er gebeurd?", ["De stroom is uitgevallen.", "Het licht ging aan.", "Het water is afgesloten."], "*mša ḍ-ḍu*."),
        mk(RP, "De kraan lekt. Wie bel je?", ["الپلومبي", "الميكانيسيان", "التريسيان"], "De loodgieter.", x="پلومبي"),
    ]),
    ("Met t-", [
        mk(LY, "Wat betekent «الكاس تهرس»?", ["Het glas is gebroken.", "Hij brak het glas.", "Breek het glas."], "Niemand is de dader.", x="تهرس"),
        iv(LY, "البيسكليت ديالي ___ البارح.", "Mijn fiets is gisteren gestolen.", ["تسرقات", "تسرق", "سرقات"], "«بيسكليت» is vrouwelijk.", x="تسرق"),
        iv(LY, "هاد السرجم ما ___.", "Dit raam gaat niet dicht.", ["كايتسدش", "كايسدش", "تسدش"], "Heden met *t-*: het kan niet.", x="تسد"),
        vt(LY, "Zet «تهرس» (breken) in de verleden tijd:", "therres", "huwa hiya huma", "*thərrəs, thərrsat, thərrsu*."),
        vv(LY, "Maak \"het gebeurt vanzelf\" (verleden, hij):", [("كتب", "تكتب", "ttəktəb"), ("باع", "تباع", "ttbāʿ"), ("قطع", "تقطع", "tqəṭṭəʿ")], "Zet er *t-* voor."),
        lu(LY, "الدار تباعت الشهر اللي فات", "Wat hoor je?", ["Het huis is vorige maand verkocht.", "Hij verkocht vorige maand huizen.", "Het huis is vorige maand gekocht."], "*d-dār ttbāʿət*."),
    ]),
    ("Een probleem oplossen", [
        iv(RP, "الماكينة ما ___ من البارح.", "De machine doet het sinds gisteren niet.", ["كاتخدمش", "كايخدمش", "كاينش"], "«ماكينة» is vrouwelijk.", x="ما كايخدمش"),
        od(RP, "Is de telefoon te repareren of moet ik een nieuwe kopen?", "واش التيليفون كايتصلح ولا خاصني نشري واحد جديد؟", "«ولا»: of."),
        od(RP, "De boiler is kapot, kunt u vandaag komen?", "الشوفو خاسر، واش تقدر تجي اليوم؟", "Probleem, dan de vraag.", ["الشوفو خاسر، واش اليوم؟ تقدر تجي"]),
        lu(RP, "خاصنا نبدلو هاد الپياس، غادي ياخد يومين", "Hoelang gaat het duren?", ["twee dagen", "twee uur", "twee weken"], "*ġādi yāxud yūmayn*."),
    ]),
    ("Vertalen", [
        an(LY, "هاد الكلمة كاتكتب بالقاف.", "had l-kəlma kattəktəb b l-qāf.", ["dit woord {schrijf je/wordt geschreven/wordt} met {een /de /}qaf{/ geschreven}", "dit woord wordt met {een /de /}qaf geschreven"], "Het Nederlands zegt hier vaak *je*.", x="تكتب"),
        an(RP, "الطوموبيل وقفات بيا ف الطريق، فيها پانة.", "ṭ-ṭumubīl wəqfat biya f ṭ-ṭrīq, fīha pāna.", ["{de/mijn} auto {hield er onderweg mee op/stopte onderweg/is onderweg gestopt/bleef onderweg stilstaan}{,/} {hij heeft pech/er is een storing/hij heeft een storing}"], "«وقفات بيا»: hij liet me staan.", x="پانة"),
        na(LY, "Het glas is gebroken.", "الكاس {تهرس/تكسر}", "*l-kās thərrəs*.", x="تهرس"),
        na(RP, "De kraan lekt.", "الروبيني كايسيل", "*r-rubini kaysīl*.", x="كايسيل"),
        na(RP, "Hij doet het niet.", "{/هو }{ما /ما}كايخدمش", "*ma kayxdəmš*.", x="ما كايخدمش"),
    ]),
    ("Zelf spreken", [spreek(RP, "Bel hardop drie vakmensen: loodgieter, elektricien en monteur. Leg elk keer uit wat er kapot is, sinds wanneer, vraag naar tijd en prijs en maak een afspraak.",
        """ألو، المعلم؟ الماكينة د الصابون تخسرات. ما بغاتش تدور. | ʾalu, l-mʿəlləm? l-mākina d ṣ-ṣābūn txəssrat. ma bġātš ddūr. | Hallo, vakman? De wasmachine is kapot. Hij wil niet draaien.
واش كاتتصلح؟ وشحال غادي تحسب عليا؟ | wāš kattṣəlləḥ? u šḥāl ġādi təḥsəb ʿliya? | Is hij te maken? En wat gaat u me rekenen?""",
        ["Ik legde drie problemen uit.", "Ik gebruikte minstens drie werkwoorden met *t-*.", "Ik zei sinds wanneer met *mən*.", "Ik vroeg naar de prijs en maakte een afspraak."],
        "Kijk thuis rond: wat gaat niet open, niet dicht of niet aan? Zeg bij elk ding één zin.")]),
]
toets = [
    ko(RP, "قادوس | afvoerpijp\nشوفو | boiler\nپياس | onderdeel\nگارانتي | garantie\nمستعجل | dringend"),
    mk(LY, "Wat vertelt de *t-* je?", ["dat het gebeurt zonder dader", "dat het in de toekomst is", "dat een vrouw het doet"], "Het ding wordt de hoofdpersoon."),
    mk(LY, "Welke zin noemt **geen** dader?", ["التيليفون تسرق", "الشفار سرق التيليفون", "سرقو التيليفون ديالي"], "«تسرق»: het is gestolen.", x="تسرق"),
    mk(LY, "Wat betekent «هاد الما ما كايتشربش»?", ["Dit water is niet te drinken.", "Hij drinkt dit water niet.", "Drink dit water niet."], "Heden + *t-*: het kan niet."),
    mk(RP, "Hoe spreek je een vakman aan?", ["المعلم", "الشيباني", "الدري"], "Meester.", x="معلم"),
    lu(RP, "الروبيني د الحمام كايسيل من الصباح", "Wat is het probleem?", ["een lekkende kraan in de badkamer", "een lekkende kraan in de keuken", "geen water in de badkamer"], "*r-rubini d l-ḥəmmām*."),
    lu(LY, "الطباسل تهرسو ف الرحيل", "Wanneer gingen de borden stuk?", ["bij de verhuizing", "bij de afwas", "op het feest"], "*f r-rḥīl*."),
    iv(LY, "الباب ___ وأنا برا!", "De deur is dichtgevallen en ik sta buiten!", ["تسد", "سد", "تسدات"], "«باب» is mannelijk.", x="تسد"),
    vh(RP, "Zet «تهرس» (breken) in het heden:", "therres", "huwa hiya huma", "*kaythərrəs, katthərrəs, kaythərrsu*."),
    od(RP, "De elektricien komt morgen om de lamp te maken.", "التريسيان غادي يجي غدا باش يصلح الضو.", "Doel: «باش» + kaal werkwoord.", ["غدا التريسيان غادي يجي باش يصلح الضو."]),
    an(RP, "ما تخلصش، مازال ف الگارانتي.", "ma txəlləṣš, māzāl f l-garānti.", ["{betaal niet/je hoeft niet te betalen/niet betalen}{,/} {het/hij} {is/zit/valt} nog {in de garantie/onder garantie/onder de garantie}"], "Verbod: *ma txəlləṣš*.", x="گارانتي"),
    na(RP, "De stroom is uitgevallen.", "{مشا الضو/الضو مشا/تقطع الضو}", "*mša ḍ-ḍu*.", x="مشا الضو"),
    na(LY, "Mijn telefoon is gestolen.", "{التيليفون ديالي تسرق/تسرق ليا التيليفون/تسرق التيليفون ديالي}", "*t-tilifūn dyāli ttəsrəq*.", x="تسرق"),
]
les(2, 5, "L56", "Iets is kapot", "Een probleem uitleggen en hulp regelen", ["zeggen dat iets kapot, dicht of gestolen is.", "werkwoorden met *t-* gebruiken als er geen dader is.", "een vakman bellen en een afspraak maken."], wd, gr, oef, toets)

# ───────────────────────────── H14 ─────────────────────────────
gr = [
    gram("Overzicht: één stam, drie werkwoorden",
        tabel(["Zelf", "Laten (dubbel)", "Vanzelf (t-)"], [
            ["خرج|xrəj", "خرّج|xərrəj", "—"], ["كتب|ktəb", "—", "تكتب|ttəktəb"], ["بدل|bəddəl", "—", "تبدل|tbəddəl"], ["فهم|fhəm", "فهّم|fəhhəm", "تفهم|ttəfhəm"], ["خسر|xsər", "خسّر|xəssər", "تخسر|txəssər"], ["قرا|qra", "قرّى|qərra", "تقرا|ttəqra"]], [0, 1, 2]),
        waarom("Een stam is als een bouwsteen. Dubbel midden: iemand geeft een **duw**. Een *t-* ervoor: het ding **ondergaat** het. Ken je de steen, dan ken je vaak drie werkwoorden. Zo groeit je woordenschat zonder dat je extra hoeft te stampen.")),
    gram("Overzicht: het verleden van vijf soorten",
        tabel(["Soort", "ik", "hij"], [["gewoon", "|".join(vorm("khdem", "ana", "verleden")), "|".join(vorm("khdem", "huwa", "verleden"))], ["dubbel midden", "|".join(vorm("qettee", "ana", "verleden")), "|".join(vorm("qettee", "huwa", "verleden"))], ["dubbel eind", "|".join(vorm("hett", "ana", "verleden")), "|".join(vorm("hett", "huwa", "verleden"))], ["lange ā", "|".join(vorm("shaf", "ana", "verleden")), "|".join(vorm("shaf", "huwa", "verleden"))], ["op een klinker", "|".join(vorm("neqqa", "ana", "verleden")), "|".join(vorm("neqqa", "huwa", "verleden"))]], [1, 2]),
        waarom("De uitgang is altijd *-t*. Alleen de brug ernaartoe verschilt: soms niets, soms een *-ī-*, soms een kortere klinker. Alle drie lossen ze hetzelfde op: het moet makkelijk uit je mond komen.")),
    gram("Een volledig gesprek",
        vb("""شنو هاد الصداع؟ | šnu had ṣ-ṣdāʿ? | Wat is dat voor lawaai?
الطنجرة طاحت وتهرسو الطباسل! | ṭ-ṭənjra ṭāḥət u thərrsu ṭ-ṭbāsəl! | De pan viel en de borden zijn gebroken!
شكون طيحها؟ | škun ṭiyyəḥha? | Wie heeft hem laten vallen?
حتى واحد! طاحت بوحدها. | ḥtta wāḥəd! ṭāḥət b-wəḥdha. | Niemand! Hij viel vanzelf.
بوحدها؟ والقط اللي خارج كايجري؟ | b-wəḥdha? u l-qəṭṭ lli xārəj kayjri? | Vanzelf? En de kat die er rennend vandoor gaat?
واخا، دخلتو أنا… ولكن غير باش نوكلو! | wāxxa, dəxxəltu āna… walākin ġīr bāš nwəkklu! | Oké, ik heb hem binnengelaten… maar alleen om hem te voeren!"""),
        letop("*ṭāḥ* (vallen) – *ṭiyyəḥ* (laten vallen) – *b-wəḥdha* (vanzelf). Drie manieren om over schuld te praten.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "وصفة | recept\nعمارة | flatgebouw\nزبل | vuilnis\nپانة | pech\nصباغة | verf"),
        ko(V, "قشر | schil\nصلح | repareer\nوكل | geef te eten\nخلط | meng\nركب | zet in elkaar"),
        lu(RC, "زيد القرفة والسكر من الفوق", "Wat strooi je erover?", ["kaneel en suiker", "komijn en zout", "kaneel en zout"], "*l-qərfa u s-sukkər*."),
        mk(V, "Welk woord hoort **niet** in het rijtje?", ["صونصور", "توم", "معدنوس"], "«صونصور» is een lift; de andere twee eet je.", x="صونصور"),
    ]),
    ("Zelf, laten of vanzelf", [
        mk(VD, "Hoe zeg je \"Ik maakte mijn zoon wakker\"?", ["فيقت ولدي", "فقت ولدي", "تفيق ولدي"], "Laten: *fiyyəqt*.", x="فيقني"),
        mk(LY, "Hoe zeg je \"De deur ging dicht\"?", ["الباب تسد", "سد الباب", "سديت الباب"], "Vanzelf: *t-*.", x="تسد"),
        iv(VD, "المعلمة ___ الدرس.", "De juf legde ons de les uit.", ["فهماتنا", "فهمنا", "تفهمنا"], "Dubbel midden + *-na*.", x="فهمني"),
        iv(LY, "السوارت ___ ف الطوموبيل.", "De sleutels zijn in de auto vergeten.", ["تنساو", "نساو", "نسيت"], "*T-* + zij (groep): *ttənsāw*.", x="سوارت"),
        vt(DB, "Zet «حط» (neerleggen) in de verleden tijd:", "hett", "ana hiya hna", "*ḥəṭṭīt, ḥəṭṭat, ḥəṭṭīna*."),
        vt(RC, "Zet «نقى» (schoonmaken) in de verleden tijd:", "neqqa", "ana huwa hna", "*nəqqīt, nəqqa, nəqqīna*."),
    ]),
    ("In huis", [
        od(RP, "De loodgieter die gisteren kwam, heeft de kraan gemaakt.", "الپلومبي اللي جا البارح صلح الروبيني.", "Bijzin met «اللي»."),
        od(WO, "We zoeken een rustig appartement met een lift.", "كانقلبو على برطمة هانية مع الصونصور.", "«برطمة» is vrouwelijk."),
        lu(VD, "نعسي الدري وسدي الباب بشوية", "Wat moet de vrouw eerst doen?", ["het kind naar bed brengen", "de deur dichtdoen", "het kind aankleden"], "*nəʿʿsi d-dərri*."),
    ]),
    ("Vertalen", [
        an(LY, "الما تقطع ف العمارة كاملة.", "l-ma tqəṭṭəʿ f l-ʿimāra kāmla.", ["het water is {afgesloten in het hele gebouw/in het hele gebouw afgesloten/uitgevallen in het hele gebouw/in het hele gebouw uitgevallen/in de hele flat afgesloten/afgesloten in de hele flat}"], "«تقطع»: afgesneden.", x="عمارة"),
        an(RC, "خليه يطيب حتى يولي رطب.", "xəllīh yṭīb ḥtta ywəlli rṭəb.", ["laat het {koken/garen} tot het {mals/zacht} {is/wordt}"], "«رطب»: zacht, mals.", x="خليت"),
        na(DB, "Ik heb de deur opengedaan.", "{/أنا }حليت الباب", "*ḥəllīt l-bāb*.", x="حليت"),
        na(VD, "Leg het me uit. (tegen een man)", "{فهمني/شرح ليا}", "*fəhhəmni*.", x="فهمني"),
        na(RP, "De machine is kapot.", "الماكينة {خاسرة/تخسرات/ما كاتخدمش}", "*l-mākina xāsra*.", x="ماكينة"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel hardop over een dag waarop thuis alles misging: iets ging kapot, iemand liet iets vallen, je moest hulp bellen en het eten mislukte. Minstens tien zinnen.",
        """البارح مشا الضو وأنا كانطيب. ما شفت والو، وتهرس ليا الكاس. | l-bārəḥ mša ḍ-ḍu u āna kanṭəyyəb. ma šəft wālu, u thərrəs liya l-kās. | Gisteren viel de stroom uit terwijl ik kookte. Ik zag niets en mijn glas brak.
عيطت للتريسيان. على ما جا، بنتي حلات التلاجة وطيحات الحليب! | ʿəyyəṭṭ l-t-trisyān. ʿla ma ja, bənti ḥəllat t-tllāja u ṭiyyḥat l-ḥlīb! | Ik belde de elektricien. Tegen de tijd dat hij kwam, had mijn dochter de koelkast opengedaan en de melk laten vallen!""",
        ["Ik gebruikte drie werkwoorden met een dubbel midden.", "Ik gebruikte drie werkwoorden met *t-*.", "Ik vertelde in volgorde met wegwijzers.", "Ik gebruikte *liya* voor wat mij overkwam."],
        "«تهرس ليا» is een mooie vondst: *het brak voor mij*, dus *ik heb het per ongeluk gebroken*.")]),
]
toets = [
    ko(V, "سمسار | makelaar\nفرشيطة | vork\nشوفو | boiler\nأڤونص | voorschot\nعافية | vuur"),
    mk(VD, "Wat betekent «بكاتني»?", ["Zij maakte me aan het huilen.", "Zij huilde.", "Ik huilde."], "Laten + *-ni*.", x="بكاني"),
    mk(LY, "Wat betekent «تهرس ليا التيليفون»?", ["Mijn telefoon is me stukgegaan.", "Hij maakte mijn telefoon stuk.", "Repareer mijn telefoon."], "*T-* + *liya*: het overkwam mij.", x="تهرس"),
    mk(DB, "Welke vorm is goed voor *ik voelde*?", ["حسيت", "حست", "حسات"], "Dubbel eind: *-ī-*.", x="كانحس"),
    mk(RC, "Hoe zeg je \"Doe er kaneel op\" (op de «حلوة»)?", ["دير عليها القرفة", "دير عليه القرفة", "دير ليها القرفة"], "«حلوة» is vrouwelijk.", x="قرفة"),
    lu(WO, "الدار خاوية هادي عامين", "Hoelang staat het huis leeg?", ["twee jaar", "twee maanden", "een jaar"], "*hādi ʿāmayn*."),
    lu(RP, "الميكانيسيان قال ليا الپياس غالية", "Wat zei de monteur?", ["dat het onderdeel duur is", "dat het onderdeel er niet is", "dat de auto niet te maken is"], "*l-pyās ġālya*."),
    iv(VD, "عافاك ___ الصوت، ما كانسمعش.", "Zet het geluid harder, ik hoor het niet.", ["طلع", "نقص", "سد"], "*ṭəlləʿ*: omhoog laten gaan.", x="طلع الصوت"),
    iv(DB, "شكون ___ المفتاح ف جيبي؟ — أنا.", "Wie heeft de sleutel in mijn zak gestopt? — Ik.", ["حط", "حطيت", "تحط"], "«شكون» + *hij*-vorm.", x="حطيت"),
    vh(RC, "Geef de opdracht van «نقى» (schoonmaken):", "neqqa", "nta nti ntuma", "*nəqqi, nəqqi, nəqqiw*.", tijd="gebiedend"),
    vt(LY, "Zet «تهرس» in de verleden tijd:", "therres", "huwa hiya huma", "*thərrəs, thərrsat, thərrsu*."),
    od(RC, "Snijd de knoflook en laat hem in de olie bakken.", "قطع التوم وخليه يتقلى ف الزيت.", "«يتقلى»: gebakken worden."),
    an(WO, "رحلنا لدار مشمسة ومطلة على الجبل.", "rḥəlna l-dār mšəmmsa u mṭəlla ʿla j-jbəl.", ["{we/wij} {verhuisden/zijn verhuisd} naar een {zonnig/licht} huis met uitzicht op {de berg/de bergen/het gebergte}"], "*rḥəlna*: we verhuisden.", x="رحلت"),
    na(LY, "De auto is verkocht.", "الطوموبيل {تباعت/تباعات}", "*ṭ-ṭumubīl ttbāʿət*.", x="تباع"),
]
les(2, 5, "H14", "Herhaling blok 14", "Afgeleide werkwoorden: laten en vanzelf", ["uit één stam meer werkwoorden maken.", "zeggen wie iets deed, liet doen, of dat het vanzelf ging.", "koken, wonen en repareren bespreken."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 53 tot en met 56 in je flashcards.")
