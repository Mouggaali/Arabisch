"""Darija, jaar 2 periode 8 blok 22: L85 t/m L88 en H22.  Gebruik: py tools/darija/p8_blok22.py (na werkwoorden_p8.py)"""
from dlib import *
tags(da_snel="Snelle spreektaal: samentrekkingen", da_streek="Streektaal", da_toon="Beleefd of los: de goede toon", da_sociaal="Sociale media en chatspelling")
V, D, LE, LU, VE, VO, NO, BI, ZO, DI, CH, BK, LO = "da-woorden", "da-gesprek", "da-lezen", "da-luisteren", "da-vertellen", "da-volgorde", "da-nog", "da-bijzin", "da-zou", "da-discussie", "da-chat", "da-bezoek", "da-loket"
SN, ST, TN, SM, NA_, LW = "da-snel", "da-streek", "da-toon", "da-sociaal", "da-nadruk", "da-leenwoorden"

# ───────────────────────────── L85 ─────────────────────────────
wd = woorden(2, 8, "L85", """
غا | ġa | gaan, zullen (kort voor *ġādi*);alleen (kort voor *ġīr*) | tussenwoord
تا | ta | ook, tot (kort voor *ḥtta*) | tussenwoord
نشالله | nšāḷḷāh | als God het wil, hopelijk | uitdrukking | Snelle vorm van «إن شاء الله».
بلاتي | blāti | wacht even | uitdrukking
قالك | qāllək | ze zeggen dat, je zou zeggen | uitdrukking | Begin van veel roddels en moppen.
كيداير؟ | kidāyər? | hoe gaat het? (tegen een man) | uitdrukking | Tegen een vrouw: «كيدايرة؟».
آش كاين؟ | āš kāyn? | wat is er (aan de hand)? | uitdrukking
هانيا | hānya | het zit goed, geen probleem | uitdrukking
نيت | nīt | precies, juist | bijwoord
فيناهو؟ | fīnāhuwa? | waar is hij? | uitdrukking | Vrouw: «فيناهي؟».
شكونا هو؟ | škūna huwa? | wie is dat? | uitdrukking
علاه؟ | ʿlāh? | hoezo? | tussenwoord
واش بصح؟ | wāš b-ṣəḥḥ? | echt waar? | uitdrukking
دير النية | dīr n-niyya | heb vertrouwen | uitdrukking
ما كاين لاش | ma kāyn lāš | dat hoeft niet, het heeft geen zin | uitdrukking
سير تا تجي | sīr ta tji | ach kom nou! | uitdrukking | Ongeloof, met een lach. Letterlijk: *ga tot je komt*.
شوف ليا | šūf liya | regel … even voor me | uitdrukking
بحالا | bḥāla | alsof | voegwoord | | بحال إلا
ديك الساع | dīk s-sāʿ | op dat moment, dan | bijwoord
ولاه | wəḷḷāh | echt waar, ik zweer het | uitdrukking | Snelle vorm van «والله». | والله
""")
gr = [
    gram("Wat valt er weg?",
        tabel(["Rustig", "Snel", "Nederlands"], [
            ["غادي نمشي|ġādi nəmši", "غا نمشي|ġa nəmši", "ik ga"], ["حتى أنا|ḥtta āna", "تا أنا|tāna", "ik ook"], ["على الطبلة|ʿla ṭ-ṭəbla", "عالطبلة|ʿə-ṭ-ṭəbla", "op de tafel"], ["من الصباح|mən ṣ-ṣbāḥ", "مالصباح|mə-ṣ-ṣbāḥ", "sinds vanochtend"], ["قال ليا|qāl liya", "قاليا|qālliya", "hij zei tegen me"], ["بحال إلا|bḥāl īla", "بحالا|bḥāla", "alsof"]], [0, 1]),
        waarom("Snelle taal is niet slordig, maar **zuinig**. Kleine woorden die je toch wel verwacht, krimpen; het woord met de informatie blijft heel. Het Nederlands doet het net zo: *kweenie, zo'n, 'k heb 't al*. Je hoeft zo niet te praten, maar je moet het wel kunnen horen.")),
    gram("Van eiland naar eiland luisteren",
        vb("""غا نمشي عندو تا نشوف آش كاين. | ġa nəmši ʿəndu ta nšūf āš kāyn. | Ik ga naar hem toe om te kijken wat er is.
قاليا بلي غا يجي مالصباح. | qālliya bəlli ġa yji mə-ṣ-ṣbāḥ. | Hij zei me dat hij vanaf vanochtend zou komen."""),
        tekst("Luister in drie stappen: **1.** vang de dikke woorden (*nəmši, nšūf, yji*), **2.** kijk naar de persoon (*n-, t-, y-*), **3.** vul de kleine woorden zelf in."),
        waarom("Je hersenen proberen elk klankje te verstaan en struikelen over de kleine. Maar die kleine woorden kun je **voorspellen**: voor een kale vorm staat bijna altijd *gaan*, *willen* of *moeten*. Laat ze dus gerust langskomen.")),
    gram("Vaste stukjes die je als één klank hoort",
        tabel(["Je hoort", "Het is", "Betekenis"], [
            ["كيداير|kidāyər", "كي داير|ki dāyər", "hoe gaat het?"], ["قالك|qāllək", "قال ليك|qāl līk", "ze zeggen dat…"], ["نشالله|nšāḷḷāh", "إن شاء الله|in šāʾ ḷḷāh", "hopelijk"], ["فيناهو|fīnāhuwa", "فين هو|fīn huwa", "waar is hij?"]], [0, 1]),
        waarom("Wat je honderd keer per dag zegt, slijt tot één steen. Ga ze niet meer uit elkaar halen: leer «كيداير» als één woord, zoals *hoessie* voor *hoe is het*."),
        letop("«قالك» zonder dat er iemand iets zei, is *ze zeggen dat…* of het begin van een grap: «قالك واحد النهار…».")),
    gram("Gesprek: twee vrienden, hoog tempo",
        vb("""كيداير أ صاحبي؟ آش كاين؟ | kidāyər a ṣāḥbi? āš kāyn? | Hoe is het, man? Wat is er?
هانيا. غا عيان شوية، مالصباح وأنا واقف. | hānya. ġa ʿəyyān šwiyya, mə-ṣ-ṣbāḥ u āna wāqəf. | Gaat goed. Alleen wat moe, ik sta al sinds vanochtend.
أجي نشربو شي قهوة. تا كريم غا يجي. | aji nšərbu ši qəhwa. ta Karīm ġa yji. | Kom, we drinken een koffie. Karim komt ook.
بلاتي، نعيط للدار. قاليا الدري بلي ما كاينش الخبز. | blāti, nʿəyyəṭ l-d-dār. qālliya d-dərri bəlli ma kāynš l-xubz. | Wacht even, ik bel naar huis. Mijn zoontje zei dat er geen brood is.
سير تا تجي! خمس دقايق وصافي. | sīr ta tji! xəms dqāyəq u ṣāfi. | Ach kom nou! Vijf minuutjes.
ولاه تا خمس دقايق ديالك كاتولي ساعتين! | wəḷḷāh ta xəms dqāyəq dyālək katwəlli sāʿtayn! | Ik zweer het, die vijf minuten van jou worden altijd twee uur!"""),
        letop("Speel dit gesprek eerst langzaam, met alle hele woorden, en daarna snel. Zo hoor je zelf wat er wegvalt.")),
]
oef = [
    ("Woorden herkennen", [
        ko(SN, "بلاتي | wacht even\nهانيا | het zit goed\nمالك؟ | wat heb je?\nعلاه؟ | hoezo?\nنيت | precies"),
        ko(SN, "كيداير؟ | hoe gaat het?\nآش كاين؟ | wat is er?\nفيناهو؟ | waar is hij?\nدير النية | heb vertrouwen\nبحالا | alsof"),
        lu(SN, "تا أنا بغيت نمشي", "Wat hoor je?", ["Ik wil ook gaan.", "Ik wil niet gaan.", "Ik wil gaan tot het klaar is."], "*ta* = *ḥtta*: ook."),
        mk(SN, "Je vriend beweert dat hij een leeuw heeft gezien. Wat zeg je?", ["سير تا تجي!", "هانيا", "بلاتي"], "Ongeloof met een lach.", x="سير تا تجي"),
    ]),
    ("Snel en rustig", [
        mk(SN, "Wat is de rustige vorm van «غا نعيط ليك»?", ["غادي نعيط ليك", "غير عيطت ليك", "حتى نعيط ليك"], "*ġa* + kaal: gaan.", x="غا"),
        mk(SN, "Wat is de rustige vorm van «قاليا»?", ["قال ليا", "قالت ليا", "قلت ليا"], "Hij zei tegen me.", x="قالك"),
        mk(SN, "Wat betekent «شربت غا الما»?", ["Ik dronk alleen water.", "Ik ga water drinken.", "Ik dronk ook water."], "*ġa* + ding: alleen (*ġīr*).", x="غا"),
        iv(SN, "كايهضر ___ هو المدير!", "Hij praat alsof hij de directeur is!", ["بحالا", "بلاتي", "تا"], "*Alsof*.", x="بحالا"),
        vv(SN, "Schrijf de rustige vorm:", [("غا نمشي", "غادي نمشي", "ġādi nəmši"), ("تا أنا", "حتى أنا", "ḥtta āna"), ("نشالله", "إن شاء الله", "in šāʾ ḷḷāh")], "Zet de kleine woorden weer uit."),
        lu(SN, "غا نوصل مع الستة نشالله", "Wat hoor je?", ["Ik kom hopelijk om zes uur aan.", "Ik kwam om zes uur aan.", "Ik vertrek alleen om zes uur."], "*ġa nuwṣəl*: ik zal aankomen."),
    ]),
    ("Zinnen bouwen", [
        od(SN, "Wacht even, ik ga mijn telefoon halen.", "بلاتي، غا نجيب التيليفون ديالي.", "«غا» + kaal."),
        od(SN, "Dat hoeft niet, ik doe het zelf.", "ما كاين لاش، غا نديرها بوحدي.", "Beleefd afwijzen."),
        lu(SN, "فيناهو الريموت؟ ها هو عالطبلة", "Waar ligt de afstandsbediening?", ["op de tafel", "onder de tafel", "naast de tafel"], "*ʿə-ṭ-ṭəbla*: op de tafel."),
    ]),
    ("Vertalen", [
        an(SN, "مالك ساكت؟ آش كاين؟", "mālək sākət? āš kāyn?", ["{waarom ben je/wat ben je} {zo /}stil? wat is er{/ aan de hand}?", "wat heb je dat je zo stil bent? wat is er{/ aan de hand}?"], "«مالك»: wat is er met je.", x="مالك؟"),
        an(SN, "قالك الخبز غا يغلى.", "qāllək l-xubz ġa yəġla.", ["ze zeggen dat {het brood/brood} duurder {wordt/gaat worden/zal worden}", "{het schijnt dat/men zegt dat} {het brood/brood} duurder {wordt/gaat worden/zal worden}"], "«قالك»: men zegt.", x="قالك"),
        na(SN, "Ik ook!", "{حتى أنا/تا أنا/حتا أنا/حتى انا}", "*tāna*.", x="تا"),
        na(SN, "Wacht even.", "{بلاتي/تسنى/تسنى شوية}", "*blāti*.", x="بلاتي"),
        na(SN, "Hoe gaat het? (snel, tegen een man)", "{كيداير/كي داير}", "*kidāyər?*", x="كيداير؟"),
    ]),
    ("Zelf spreken", [spreek(SN, "Neem zes zinnen uit eerdere lessen met *ġādi, ḥtta, ʿla, mən* en *qāl liya*. Zeg elke zin hardop drie keer: langzaam, gewoon en snel. Speel daarna het gesprek van de twee vrienden in één adem.",
        """غادي نمشي حتى أنا. — غا نمشي تا أنا. | ġādi nəmši ḥtta āna. — ġa nəmši tāna. | Ik ga ook. (langzaam en snel)
قال ليا بلي جا من الصباح. — قاليا بلي جا مالصباح. | qāl liya bəlli ja mən ṣ-ṣbāḥ. — qālliya bəlli ja mə-ṣ-ṣbāḥ. | Hij zei me dat hij er vanaf vanochtend was. (langzaam en snel)""",
        ["Ik zei elke zin in drie snelheden.", "Bij snel bleven de dikke woorden duidelijk.", "Ik gebruikte *ġa, ta* en *qālliya*.", "Ik gebruikte *blāti* of *hānya* in het gesprek."],
        "Zet een Marokkaanse video op driekwart snelheid. Versta je het? Zet hem dan op normaal.")]),
]
toets = [
    ko(SN, "نشالله | hopelijk\nولاه | echt waar\nما كاين لاش | dat hoeft niet\nديك الساع | op dat moment\nشكونا هو؟ | wie is dat?"),
    mk(SN, "Welke woorden krimpen in snelle taal?", ["de kleine, voorspelbare woorden", "de woorden met de informatie", "de namen"], "Zuinig praten."),
    mk(SN, "«غا» kan twee dingen zijn. Welke?", ["gaan en alleen", "ook en tot", "niet en geen"], "*ġādi* en *ġīr*.", x="غا"),
    mk(SN, "Wat betekent «بقا تا الليل»?", ["Hij bleef tot de avond.", "Hij bleef ook de avond.", "Hij bleef vanaf de avond."], "*ta* = *ḥtta*: tot.", x="تا"),
    mk(SN, "Iemand zegt: «هانيا». Wat bedoelt hij?", ["Het zit goed.", "Hij is moe.", "Hij is boos."], "Geen probleem.", x="هانيا"),
    lu(SN, "غا نشوف ونرد عليك", "Wat gaat deze persoon doen?", ["kijken en dan antwoorden", "alleen kijken", "nu meteen antwoorden"], "*ġa nšūf*."),
    lu(SN, "علاه نتا ما جيتيش؟", "Wat hoor je?", ["Hoezo, ben jij niet gekomen?", "Waar was je?", "Wanneer kom je?"], "*ʿlāh*: hoezo."),
    iv(SN, "شوف ___ شي طاكسي، عافاك.", "Regel even een taxi voor me, alsjeblieft.", ["ليا", "ليك", "عليا"], "«شوف ليا».", x="شوف ليا"),
    iv(SN, "هادشي ___ اللي كنت باغي نقول!", "Dat is precies wat ik wilde zeggen!", ["نيت", "بلاتي", "علاه"], "*Precies*.", x="نيت"),
    od(SN, "Ze zeggen dat hij gaat trouwen.", "قالك غا يتزوج.", "«قالك»: men zegt."),
    an(SN, "تا واحد ما قاليا والو.", "ta wāḥəd ma qālliya wālu.", ["niemand {heeft me iets gezegd/heeft mij iets gezegd/zei me iets/zei iets tegen me/zei iets tegen mij/heeft me iets verteld/vertelde me iets/heeft iets tegen me gezegd}"], "*ta wāḥəd ma*: niemand.", x="تا"),
    na(SN, "Wat is er aan de hand?", "{آش كاين/شنو كاين/اش كاين/شنو واقع}", "*āš kāyn?*", x="آش كاين؟"),
    na(SN, "Ik ga eten. (snel of rustig)", "{غا/غادي/أنا غادي} ناكل", "*ġa nākul*.", x="غا"),
]
les(2, 8, "L85", "Snelle spreektaal", "Verstaan wat er wegvalt", ["snel gesproken Darija volgen.", "samentrekkingen herkennen en weer uitklappen.", "zelf een paar snelle vormen gebruiken."], wd, gr, oef, toets)

# ───────────────────────────── L86 ─────────────────────────────
wd = woorden(2, 8, "L86", """
لهجة | ləhja | dialect, accent | zelfstandig naamwoord
الشمال | š-šamāl | het noorden | zelfstandig naamwoord
الشرق | š-šərq | het oosten | zelfstandig naamwoord
الجنوب | l-janūb | het zuiden | zelfstandig naamwoord
الأطلس | l-ʾaṭlas | het Atlasgebergte | zelfstandig naamwoord
گال | gāl | hij zei (met g) | werkwoord | Op het platteland en in de vlakten; in de stad meestal «قال».
گلب | gəlb | hart (met g) | zelfstandig naamwoord | In de stad: «قلب». | | Regionale vorm: laat een spreker uit die streek dit controleren.
عايل | ʿāyəl | jongen (noorden) | zelfstandig naamwoord | Elders: «دري». | | Regionale vorm: laat een spreker uit die streek dit controleren.
عايلة | ʿāyla | meisje (noorden) | zelfstandig naamwoord | Elders: «درية». | | Regionale vorm: laat een spreker uit die streek dit controleren.
خاي | xāy | mijn broer, vriend (noorden) | zelfstandig naamwoord | Elders: «خويا». | | Regionale vorm: laat een spreker uit die streek dit controleren.
شني | šənni | wat? (noorden) | vraagwoord | Elders: «شنو». | | Regionale vorm: laat een spreker uit die streek dit controleren.
كانهدر | kanhdər | ik praat (oosten en noorden) | werkwoord | Elders: «كانهضر». | | Regionale vorm: laat een spreker uit die streek dit controleren.
وين | wīn | waar? (oosten) | vraagwoord | Elders: «فين». | | Regionale vorm: laat een spreker uit die streek dit controleren.
واه | wāh | ja (oosten) | tussenwoord | Elders: «إييه». | | Regionale vorm: laat een spreker uit die streek dit controleren.
دروك | dərwək | nu (oosten) | bijwoord | Elders: «دابا». | | Regionale vorm: laat een spreker uit die streek dit controleren.
غاية | ġāya | goed, prima (oosten) | bijwoord | Elders: «مزيان». | | Regionale vorm: laat een spreker uit die streek dit controleren.
الريف | r-rīf | de Rif | zelfstandig naamwoord
تاريفيت | tarīfīt | Tarifit, Riffijns | zelfstandig naamwoord
تاشلحيت | tašəlḥīt | Tasjelhit, Sjilha | zelfstandig naamwoord
منطقة | mənṭaqa | streek, regio | zelfstandig naamwoord
""")
gr = [
    gram("Q of g? Eén letter, twee werelden",
        tabel(["Nederlands", "Stad: q", "Platteland: g"], [
            ["hij zei", "قال|qāl", "گال|gāl"], ["hart", "قلب|qəlb", "گلب|gəlb"], ["ik kon", "قدرت|qdərt", "گدرت|gdərt"], ["zitten", "گلس|gləs", "گلس|gləs"], ["koe", "بگرة|bəgra", "بگرة|bəgra"]], [1, 2]),
        waarom("In oude steden als Fes, Rabat en Tetouan hoor je vaker *q*, in streken waar later Arabische herders kwamen vaker *g*. In Casablanca woont iedereen door elkaar, dus daar hoor je **allebei**. Sommige woorden (*gləs, bəgra*) hebben overal een *g*, ook in deze cursus."),
        letop("Kies één manier en blijf erbij. Niemand vindt *qāl* of *gāl* fout; halverwege wisselen valt wel op.")),
    gram("Noord, midden en oost: dezelfde zin",
        tabel(["Nederlands", "Midden", "Noorden", "Oosten"], [
            ["wat?", "شنو|šnu", "شني|šənni", "واش|wāš"], ["waar?", "فين|fīn", "فاين|fāyn", "وين|wīn"], ["nu", "دابا|dāba", "دابا|dāba", "دروك|dərwək"], ["goed", "مزيان|məzyān", "مزيان|məzyān", "غاية|ġāya"], ["jongen", "دري|dərri", "عايل|ʿāyəl", "طفل|ṭfəl"]], [1, 2, 3]),
        waarom("Het oosten ligt tegen Algerije aan, en dat hoor je: *wāh, wīn, dərwək*. Het noorden leefde eeuwen naast Spanje. Talen stoppen niet bij een grens, ze lopen langzaam in elkaar over."),
        letop("De regionale woorden in deze les staan op de controlelijst. Leer ze **herkennen**; blijf zelf de vormen van het midden gebruiken.")),
    gram("Darija is niet de enige taal van Marokko",
        vb("""ف الريف الناس كايهضرو تاريفيت. | f r-rīf n-nās kayhəḍru tarīfīt. | In de Rif spreken de mensen Tarifit.
جداتي كاتهضر غير تاشلحيت. | jəddāti kathḍər ġīr tašəlḥīt. | Mijn oma spreekt alleen Tasjelhit."""),
        waarom("Miljoenen Marokkanen hebben een **Amazigh** moedertaal: *Tarifit* in het noorden, *Tamazight* in het midden en *Tasjelhit* in het zuiden. Dat zijn geen Arabische dialecten, maar een eigen taal met een eigen schrift. Veel Marokkaanse Nederlanders komen uit de Rif. Vraag dus eerst: «واش كاتهضر الدارجة؟».")),
    gram("Gesprek: op de trein van Oujda naar Tanger",
        vb("""وين راك رايح، أ خويا؟ | wīn rāk rāyəḥ, a xūya? | Waar ga je heen, broer? (oosten)
لطنجة، عند ختي. ومنين نتا؟ | l-Ṭanja, ʿənd xti. u mnīn nta? | Naar Tanger, naar mijn zus. En waar kom jij vandaan?
من وجدة. باينة ف اللهجة، واه؟ | mən Wəjda. bāyna f l-ləhja, wāh? | Uit Oujda. Je hoort het aan het accent, hè?
شوية! وف طنجة غادي تسمع حاجة أخرى: شني بغيتي أ خاي؟ | šwiyya! u f Ṭanja ġādi tsməʿ ḥāja uxra: šənni bġīti a xāy? | Een beetje! En in Tanger hoor je weer iets anders: 'wat wil je, vriend?'
كل منطقة ولهجتها. | kul mənṭaqa u ləhjətha. | Elke streek zijn eigen dialect.
والمهم، كلنا كانفهمو بعضياتنا. | u l-muhimm, kullna kanfəhmu bəʿḍiyyātna. | En het belangrijkste: we begrijpen elkaar allemaal."""),
        letop("Versta je een woord niet? Vraag: «هاد الكلمة، شنو كاتعني عندكم؟» (*wat betekent dit woord bij jullie?*). Mensen vertellen er graag over.")),
]
oef = [
    ("Woorden herkennen", [
        ko(ST, "لهجة | dialect, accent\nمنطقة | streek\nالشمال | het noorden\nالشرق | het oosten\nالجنوب | het zuiden"),
        ko(ST, "عايل | jongen (noorden)\nوين | waar? (oosten)\nدروك | nu (oosten)\nشني | wat? (noorden)\nگال | hij zei (met g)"),
        lu(ST, "گال ليا بلي جاي", "Wat hoor je?", ["Hij zei me dat hij komt.", "Hij zat naast me.", "Hij kwam en zei niets."], "*gāl* = *qāl*."),
        mk(ST, "Iemand zegt «واه» in plaats van «إييه». Waar komt hij waarschijnlijk vandaan?", ["het oosten", "Casablanca", "het noorden"], "Oujda en omgeving.", x="واه"),
    ]),
    ("Van streek naar midden", [
        mk(ST, "Wat is «عايلة» in het midden van Marokko?", ["درية", "عائلة", "عيالات"], "Een meisje. Let op: het lijkt op *familie*.", x="عايلة"),
        mk(ST, "Iemand vraagt: «وين الدار؟». Wat zeg jij in het midden?", ["فين الدار؟", "شنو الدار؟", "شكون ف الدار؟"], "«وين»: waar.", x="وين"),
        vv(ST, "Zeg het met de woorden van het midden:", [("دروك", "دابا", "dāba"), ("وين", "فين", "fīn"), ("شني", "شنو", "šnu")], "De vormen uit deze cursus."),
        mk(ST, "Wat klopt over *q* en *g*?", ["Beide zijn goed, blijf bij één manier.", "*g* is fout.", "*q* hoor je alleen op het platteland."], "In Casablanca hoor je beide.", x="گال"),
        mk(ST, "Wat is Tarifit?", ["een Amazigh taal", "een Arabisch dialect", "een accent van het Darija"], "Een eigen taal.", x="تاريفيت"),
        lu(ST, "خاي، فاين السوق؟", "Uit welke streek komt deze persoon waarschijnlijk?", ["het noorden", "het oosten", "het zuiden"], "*xāy* en *fāyn*."),
    ]),
    ("Zinnen bouwen", [
        od(ST, "Je hoort aan zijn accent dat hij uit het noorden komt.", "باين من اللهجة ديالو بلي هو من الشمال.", "«باين … بلي»."),
        od(ST, "Mijn ouders spreken thuis Tarifit.", "الواليدين كايهضرو تاريفيت ف الدار.", "Taal zonder voorzetsel.", ["الواليدين كايهضرو ف الدار تاريفيت."]),
        lu(ST, "كبرت ف الأطلس، والبرد ما كايخلعنيش", "Waar groeide deze persoon op?", ["in de Atlas", "in de Rif", "in de Sahara"], "*f l-ʾaṭlas*."),
    ]),
    ("Vertalen", [
        an(ST, "هاد الكلمة، شنو كاتعني عندكم؟", "had l-kəlma, šnu katʿni ʿəndkum?", ["wat betekent dit woord bij jullie?", "dit woord{,/} wat betekent {het/dat} bij jullie?"], "De handigste vraag op reis.", x="لهجة"),
        an(ST, "كل منطقة ف المغرب عندها اللهجة ديالها.", "kul mənṭaqa f l-məġrib ʿəndha l-ləhja dyālha.", ["{elke/iedere} {streek/regio} {in/van} Marokko heeft {zijn/haar} eigen {dialect/accent}"], "*Ieder het zijne.*", x="منطقة"),
        na(ST, "Hij komt uit het oosten.", "{/هو }{من الشرق/جا من الشرق}", "*mən š-šərq*.", x="الشرق"),
        na(ST, "Uit welke streek kom je? (tegen een man)", "{من أينا منطقة/من أي منطقة/منين/من شمن منطقة} {/نتا/جيتي/نتا جاي}", "*mən ʾayna mənṭaqa nta?*", x="منطقة"),
        na(ST, "Spreek je Darija? (tegen een man)", "واش كاتهضر {الدارجة/دارجة/بالدارجة}", "*wāš kathḍər d-dārija?*", x="كانهدر"),
    ]),
    ("Zelf spreken", [spreek(ST, "Zeg vijf zinnen hardop, eerst met *q* en daarna met *g*. Speel daarna een ontmoeting tussen iemand uit Oujda, iemand uit Tanger en iemand uit Casablanca, en leg uit wat de verschillen zijn.",
        """قلت ليه القلب ديالي ف فاس. — گلت ليه الگلب ديالي ف فاس. | qəlt līh l-qəlb dyāli f Fās. — gəlt līh l-gəlb dyāli f Fās. | Ik zei hem dat mijn hart in Fes ligt. (met q en met g)
ف وجدة كايقولو وين، وحنا كانقولو فين. | f Wəjda kayqūlu wīn, u ḥna kanqūlu fīn. | In Oujda klinkt 'waar' anders dan bij ons.""",
        ["Ik hoorde zelf het verschil tussen *q* en *g*.", "Ik gebruikte minstens vier regionale woorden.", "Ik legde een verschil uit met *kayqūlu … u ḥna kanqūlu*.", "In mijn eigen zinnen bleef ik bij één manier."],
        "Vraag drie Marokkanen hoe zij *nu*, *wat* en *jongen* zeggen. Maak je eigen kaartje van Marokko.")]),
]
toets = [
    ko(ST, "الريف | de Rif\nالأطلس | het Atlasgebergte\nگلب | hart (met g)\nخاي | mijn broer (noorden)\nغاية | goed (oosten)"),
    mk(ST, "Waar hoor je vooral *gāl* in plaats van *qāl*?", ["op het platteland", "in de oude stad van Fes", "alleen in Tanger"], "Platteland en vlakten.", x="گال"),
    mk(ST, "Welk rijtje is typisch voor het oosten?", ["وين، دروك، واه", "شني، عايل، خاي", "فين، دابا، إييه"], "Oujda.", x="دروك"),
    mk(ST, "Welk rijtje is typisch voor het noorden?", ["شني، عايل، خاي", "وين، دروك، واه", "شنو، دري، خويا"], "Tanger en Tetouan.", x="عايل"),
    mk(ST, "Waarom versta je twee Riffijnen onderling misschien niet?", ["Ze spreken Tarifit, een andere taal.", "Ze praten te snel Darija.", "Ze gebruiken een *g*."], "Een Amazigh taal.", x="تاريفيت"),
    lu(ST, "راك غاية؟ — واه، الحمد لله", "Wat vraagt de eerste persoon?", ["of het goed gaat", "waar je bent", "of je komt"], "*ġāya*: goed."),
    lu(ST, "شني كاتعمل أ العايل؟", "Tegen wie praat deze persoon?", ["tegen een jongen", "tegen een familie", "tegen een vrouw"], "*l-ʿāyəl*: jongen."),
    iv(ST, "ف ___ كايهضرو تاشلحيت بزاف.", "In het zuiden spreken ze veel Tasjelhit.", ["الجنوب", "الشمال", "الشرق"], "Rond Agadir en Souss.", x="الجنوب"),
    iv(ST, "عندو ___ د فاس.", "Hij heeft een accent uit Fes.", ["اللهجة", "المنطقة", "الجنوب"], "Accent.", x="لهجة"),
    od(ST, "Zij zeggen het zo en wij zeggen het anders.", "هوما كايقولوها هاكا وحنا كانقولوها بطريقة أخرى.", "«بطريقة أخرى»: op een andere manier."),
    an(ST, "ما فهمتوش ف الأول حيت كايهدر بالزربة.", "ma fhəmtūš f l-ʾuwwəl ḥīt kayhdər b z-zərba.", ["ik {begreep/verstond} hem {eerst/in het begin} niet omdat hij snel {praat/spreekt/praatte/sprak}", "{in het begin/eerst} {begreep/verstond} ik hem niet omdat hij snel {praat/spreekt/praatte/sprak}"], "«كايهدر» = «كايهضر».", x="كانهدر"),
    na(ST, "In het noorden regent het veel.", "{ف الشمال /}{كاتصب الشتا/كاطيح الشتا/الشتا كاتصب} بزاف{/ ف الشمال}", "*f š-šamāl katṣəbb š-šta bəzzāf*.", x="الشمال"),
    na(ST, "Mijn moeder spreekt Tarifit.", "{مي/الوالدة/ماما} كاتهضر {/ب}تاريفيت", "*mmi kathḍər tarīfīt*.", x="تاريفيت"),
]
les(2, 8, "L86", "Streektaal", "Hetzelfde land, andere klanken", ["horen of iemand uit het noorden, oosten of midden komt.", "*q* en *g* als dezelfde letter herkennen.", "uitleggen welke talen er in Marokko gesproken worden."], wd, gr, oef, toets)

# ───────────────────────────── L87 ─────────────────────────────
wd = woorden(2, 8, "L87", """
لالة | lālla | mevrouw, juffrouw | zelfstandig naamwoord | Voor een voornaam: «لالة فاطمة».
سي | si | meneer (voor een naam) | zelfstandig naamwoord | «سي محمد».
الشريف | š-šrīf | meneer (tegen een onbekende) | aanspreking | Vrouw: «الشريفة».
الحاج | l-ḥājj | (oudere) meneer | aanspreking | Vrouw: «الحاجة».
مولاي | mūlāy | heer (traditionele titel) | aanspreking | Voor een naam: «مولاي إدريس».
حضرتك | ḥəḍərtək | u (zeer beleefd) | aanspreking
نعام أ سيدي | nʿām a sīdi | ja meneer, zegt u het maar | uitdrukking
من بعد إذنك | mən bəʿd ʾidnək | met uw toestemming | uitdrukking
ما تآخدنيش | ma tāxədnīš | neem me niet kwalijk | uitdrukking
حاشاك | ḥāšāk | met alle respect (bij iets onfris) | uitdrukking | Je zegt het na woorden als vuilnis, wc of ezel.
محترم | muḥtaram | respectvol, netjes | bijvoeglijk naamwoord
احترام | iḥtirām | respect | zelfstandig naamwoord
قليل الترابي | qlīl t-trābi | onbeleefd, onopgevoed | uitdrukking
عشيري | ʿšīri | mijn maat | aanspreking
الساط | s-sāṭ | gast, knul (straattaal) | aanspreking | Alleen onder jongeren. | الصاط
الزين | z-zīn | schoonheid, mooierd | aanspreking | Tegen een onbekende vrouw: ongepast.
حبيبي | ḥbībi | schat, lieverd | aanspreking
البنت ديالي | l-bənt dyāli | mijn dochter;meisje (van een oudere) | aanspreking
مع احترامي | mʿa ḥtirāmi | met alle respect | uitdrukking
كيفاش نعيط ليك؟ | kīfāš nʿəyyəṭ līk? | hoe mag ik u noemen? | uitdrukking
""")
gr = [
    gram("Hoe spreek je iemand aan?",
        tabel(["Wie?", "Aanspreking", "Voorbeeld"], [
            ["onbekende man", "أ الشريف|a š-šrīf", "سمح ليا أ الشريف|sməḥ liya a š-šrīf"], ["onbekende vrouw", "أ لالة|a lālla", "عافاك أ لالة|ʿāfāk a lālla"], ["ouder iemand", "أ الحاج، أ الحاجة|a l-ḥājj, a l-ḥājja", "تفضل أ الحاج|tfəḍḍəl a l-ḥājj"], ["vakman", "أ المعلم|a l-mʿəlləm", "شحال أ المعلم؟|šḥāl a l-mʿəlləm?"], ["leeftijdgenoot", "أ خويا، أ ختي|a xūya, a xti", "شكرا أ خويا|šukran a xūya"]], [1, 2]),
        waarom("Het Darija heeft geen apart woord voor *u*: «نتا» is iedereen. De beleefdheid zit daarom in de **naam** die je iemand geeft. Zonder aanspreking klinkt een vraag kaal, bijna als een bevel. Eén woordje «أ لالة» maakt hem warm.")),
    gram("Dezelfde vraag op drie tonen",
        tabel(["Toon", "Darija", "Nederlands"], [
            ["los", "عطيني الستيلو|ʿṭīni s-stīlu", "geef me die pen"], ["vriendelijk", "عافاك أ خويا، عطيني الستيلو|ʿāfāk a xūya, ʿṭīni s-stīlu", "geef me alsjeblieft de pen, broer"], ["heel netjes", "من بعد إذنك أ سيدي، واش ممكن…|mən bəʿd ʾidnək a sīdi, wāš mumkin…", "met uw toestemming, zou ik…"]], [1]),
        waarom("Hoe langer de aanloop, hoe beleefder. Dat is geen toeval: met een omweg geef je de ander **tijd en ruimte** om nee te zeggen. In een taxi is de eerste te kort, in een kantoor de tweede te los."),
        letop("Te beleefd bestaat ook. Zeg je «من بعد إذنك» tegen een vriend, dan denkt hij dat je een grap maakt of boos bent.")),
    gram("Verzachters: ḥāšāk en ma tāxədnīš",
        vb("""خرجت الزبل، حاشاك. | xərrəjt z-zbəl, ḥāšāk. | Ik heb het vuilnis buitengezet, met permissie.
ما تآخدنيش، نسيت السمية ديالك. | ma tāxədnīš, nsīt s-smiyya dyālək. | Neem me niet kwalijk, ik ben uw naam vergeten.
مع احترامي ليك، ما متافقش. | mʿa ḥtirāmi līk, ma mttāfqš. | Met alle respect, ik ben het er niet mee eens."""),
        waarom("«حاشاك» betekent: *dit vieze woord heeft niets met jou te maken*. Je zegt het na *vuilnis, wc, ezel, schoenen*. Een Nederlander merkt niets als je het vergeet, een Marokkaanse oma wel.")),
    gram("Gesprek: drie keer dezelfde vraag",
        vb("""أ الساط، فين جات لاگار؟ | a s-sāṭ, fīn jāt la-gār? | Hé gast, waar is het station? (tegen een onbekende man van zestig)
كيفاش؟ علم راسك الترابي أ ولدي! | kīfāš? ʿəlləm rāsək t-trābi a wəldi! | Pardon? Leer eerst eens manieren, jongen!
ما تآخدنيش أ الحاج. من بعد إذنك، فين جات لاگار؟ | ma tāxədnīš a l-ḥājj. mən bəʿd ʾidnək, fīn jāt la-gār? | Neem me niet kwalijk, meneer. Mag ik vragen waar het station is?
هاكا نعم! سير نيشان، ومن بعد على ليمن. | hāka nʿām! sīr nīšān, u mən bəʿd ʿla līmən. | Zo hoort het! Ga rechtdoor en daarna rechts.
الله يحفظك أ الحاج. | ḷḷāh yḥəfḍək a l-ḥājj. | Moge God u beschermen, meneer.
الله يرضي عليك أ ولدي. | ḷḷāh yərḍi ʿlīk a wəldi. | Dank je, mijn jongen."""),
        letop("«الله يرضي عليك» zegt een oudere tegen een jongere. Het is het mooiste compliment dat je op straat kunt krijgen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(TN, "لالة | mevrouw\nسي | meneer (voor een naam)\nعشيري | mijn maat\nحضرتك | u (zeer beleefd)\nاحترام | respect"),
        ko(TN, "ما تآخدنيش | neem me niet kwalijk\nمن بعد إذنك | met uw toestemming\nمع احترامي | met alle respect\nقليل الترابي | onbeleefd\nمحترم | respectvol, netjes"),
        lu(TN, "نعام أ سيدي، شنو حب الخاطر؟", "Waar hoor je dit waarschijnlijk?", ["in een winkel of restaurant", "op het voetbalveld", "thuis bij je broer"], "*Ja meneer, wat mag het zijn?*"),
        mk(TN, "Je vertelt over de wc en wilt netjes blijven. Wat voeg je toe?", ["حاشاك", "حبيبي", "الساط"], "Met permissie.", x="حاشاك"),
    ]),
    ("De goede toon", [
        mk(TN, "Je spreekt een onbekende man van zeventig aan.", ["أ الحاج", "أ عشيري", "أ الساط"], "Respect voor ouderen.", x="الحاج"),
        mk(TN, "Je wilt iets vragen aan een onbekende vrouw op straat.", ["عافاك أ لالة", "أ الزين", "أ حبيبي"], "Netjes en vriendelijk.", x="لالة"),
        mk(TN, "Je zit met je beste vriend op de bank en wilt de afstandsbediening.", ["عطيني الريموت أ عشيري", "من بعد إذنك أ سيدي", "حضرتك، واش ممكن الريموت؟"], "Los is hier goed.", x="عشيري"),
        mk(TN, "Je bent het niet eens met je baas. Hoe begin je?", ["مع احترامي ليك…", "سير تا تجي…", "شنو كاتخربق؟"], "Eerst verzachten.", x="مع احترامي"),
        iv(TN, "___ أ سيدي، واش هاد الكرسي خاوي؟", "Met uw toestemming meneer, is deze stoel vrij?", ["من بعد إذنك", "حاشاك", "قليل الترابي"], "Heel netjes.", x="من بعد إذنك"),
        lu(TN, "ما تآخدنيش أ لالة، عندك الحق", "Wat doet deze persoon?", ["zijn excuses aanbieden", "een grap maken", "boos worden"], "*ma tāxədnīš*."),
    ]),
    ("Zinnen bouwen", [
        od(TN, "Neem me niet kwalijk meneer, ik heb u niet gezien.", "ما تآخدنيش أ سيدي، ما شفتكش.", "Excuus + reden."),
        od(TN, "Een nette man geeft de oudere vrouw zijn plaats.", "الراجل المحترم كايعطي بلاصتو للحاجة.", "«كايعطي … ل»."),
        lu(TN, "سي عبد الله، كيفاش نعيط لحضرتك؟", "Wat wil deze persoon weten?", ["hoe hij meneer moet noemen", "hoe hij meneer kan bellen", "waar meneer woont"], "*nʿəyyəṭ l-*: noemen."),
    ]),
    ("Vertalen", [
        an(TN, "هادا دري محترم، ماشي قليل الترابي.", "hāda dərri muḥtaram, māši qlīl t-trābi.", ["{dit/dat} is een {nette/respectvolle/beleefde} jongen{,/} niet {onbeleefd/onopgevoed}", "{dit/dat} is een {nette/respectvolle/beleefde} jongen{,/} geen onbeleefde"], "Een groot compliment voor de ouders.", x="محترم"),
        an(TN, "الاحترام قبل كلشي.", "l-iḥtirām qbəl kulši.", ["respect {gaat/komt} {voor/boven} alles", "respect {voor/boven} alles", "respect {komt/gaat} op de eerste plaats", "eerst respect"], "Een levensles.", x="احترام"),
        na(TN, "Neem me niet kwalijk. (tegen een man)", "{ما تآخدنيش/سمح ليا/ما تاخدنيش}", "*ma tāxədnīš*.", x="ما تآخدنيش"),
        na(TN, "Bedankt, mevrouw.", "شكرا {أ/ا}{ لالة/لالة}", "*šukran a lālla*.", x="لالة"),
        na(TN, "Hoe mag ik u noemen?", "{كيفاش/شنو} نعيط {ليك/لحضرتك}", "*kīfāš nʿəyyəṭ līk?*", x="كيفاش نعيط ليك؟"),
    ]),
    ("Zelf spreken", [spreek(TN, "Stel hardop dezelfde drie vragen (de weg, een glas water, stiller zijn) aan vier mensen: je beste vriend, een onbekende vrouw, een oude man en een ambtenaar. Verander steeds de aanspreking en de aanloop.",
        """أ عشيري، نقص الصوت شوية! | a ʿšīri, nqəṣ ṣ-ṣūt šwiyya! | Hé maat, zet het eens wat zachter!
السلام عليكم أ الحاج. ما تآخدنيش، واش ممكن تنقص شوية من الصوت؟ | s-salāmu ʿlīkum a l-ḥājj. ma tāxədnīš, wāš mumkin tənqəṣ šwiyya mən ṣ-ṣūt? | Goedendag meneer. Neem me niet kwalijk, zou het geluid iets zachter kunnen?""",
        ["Ik gebruikte vier verschillende aansprekingen.", "Bij ouderen en ambtenaren was de aanloop langer.", "Ik gebruikte *ma tāxədnīš* of *mən bəʿd ʾidnək*.", "Tegen mijn vriend klonk ik niet stijf."],
        "Twijfel je? Kies een trede te beleefd. Dat levert een glimlach op, een trede te los een frons.")]),
]
toets = [
    ko(TN, "الشريف | meneer (tegen een onbekende)\nأستاذ | leraar\nحبيبي | schat\nنعام أ سيدي | ja meneer, zegt u het maar\nحاشاك | met alle respect (bij iets onfris)"),
    mk(TN, "Waar zit in het Darija het verschil tussen *jij* en *u*?", ["in de aanspreking en de aanloop", "in het werkwoord", "in een apart woord voor *u*"], "«نتا» is iedereen."),
    mk(TN, "Wat is ongepast tegen een onbekende vrouw?", ["أ الزين", "أ لالة", "أ ختي"], "*Hé schoonheid*.", x="الزين"),
    mk(TN, "Hoe spreek je een loodgieter aan?", ["أ المعلم", "أ الحاجة", "أ حبيبي"], "Een vakman.", x="معلم"),
    mk(TN, "Je zegt «من بعد إذنك» tegen je broertje. Wat denkt hij?", ["dat je een grap maakt", "dat je hem respecteert", "dat je weggaat"], "Te beleefd valt op.", x="من بعد إذنك"),
    lu(TN, "أ الساط، شحال ف الساعة؟", "Wat klopt er over deze zin?", ["Alleen goed onder jongeren.", "Heel beleefd.", "Alleen goed tegen ouderen."], "Straattaal."),
    lu(TN, "الله يرضي عليك أ بنتي", "Wie zegt dit tegen wie?", ["een oudere tegen een meisje", "een meisje tegen een oudere", "een klant tegen een ober"], "*a bənti*."),
    iv(TN, "مع ___ ليك، هادشي ماشي معقول.", "Met alle respect, dit is niet redelijk.", ["احترامي", "حبيبي", "عشيري"], "Verzachten.", x="مع احترامي"),
    iv(TN, "طاحت ليا الصباط ف الطوالط، ___.", "Mijn schoen viel in de wc, met permissie.", ["حاشاك", "نعام", "أستاذ"], "Na een onfris woord.", x="حاشاك"),
    od(TN, "Goedemorgen mevrouw Fatima, hoe gaat het met de kinderen?", "صباح الخير أ لالة فاطمة، كي دايرين الدراري؟", "«أ لالة» + voornaam."),
    an(TN, "سمح ليا أ الشريف، هاد البلاصة ديالي.", "sməḥ liya a š-šrīf, had l-blāṣa dyāli.", ["{sorry/pardon/excuseer me/neem me niet kwalijk} meneer{,/} {dit/deze plaats/deze plek} is {van mij/mijn plaats/mijn plek}"], "Duidelijk en toch netjes.", x="الشريف"),
    na(TN, "met alle respect", "مع {احترامي/كل احترامي/احتراماتي}{/ ليك}", "*mʿa ḥtirāmi*.", x="مع احترامي"),
    na(TN, "Meneer Mohammed is een nette man.", "سي محمد راجل {محترم/مؤدب}", "*Si Muḥəmməd rājəl muḥtaram*.", x="سي"),
]
les(2, 8, "L87", "Beleefd of los", "De goede toon voor elke persoon", ["iedereen op de goede manier aanspreken.", "dezelfde vraag los, vriendelijk en netjes stellen.", "verzachten wat hard of onfris klinkt."], wd, gr, oef, toets)

# ───────────────────────────── L88 ─────────────────────────────
wd = woorden(2, 8, "L88", """
ستوري | sṭuri | story | zelfstandig naamwoord
لايك | layk | like | zelfstandig naamwoord | Meervoud: «ليكات» (*līkāt*).
كومنطير | kumanṭir | reactie, comment | zelfstandig naamwoord | Uit het Frans (*commentaire*).
پروفيل | prufil | profiel | zelfstandig naamwoord | | بروفيل
متابعين | mutābiʿīn | volgers | zelfstandig naamwoord (meervoud)
كانتبع | kantbəʿ | ik volg | werkwoord
بلوكا | bluka | hij blokkeerde | werkwoord | Uit het Frans (*bloquer*).
ڤوكال | vukal | spraakbericht | zelfstandig naamwoord | Uit het Frans (*vocal*). | فوكال
مود پاص | mud pāṣ | wachtwoord | zelfstandig naamwoord | Uit het Frans (*mot de passe*). | مود باص
رابط | rābiṭ | link | zelfstandig naamwoord | | ليان
خبار كاذبة | xbār kādiba | nepnieuws | uitdrukking
شافو وما جاوبش | šāfu u ma jāwəbš | hij las het en antwoordde niet | uitdrukking
كايكتب دابا | kayktəb dāba | is aan het typen | uitdrukking
خلاني ف ڤو | xəllāni f vu | hij liet me op 'gelezen' staan | uitdrukking | «ڤو»: uit het Frans (*vu*, gezien).
سكرين | skrin | screenshot | zelfstandig naamwoord | | كابتور
كانحدف | kanḥdəf | ik verwijder | werkwoord | | كانمسح
خاص | xāṣṣ | privé | bijvoeglijk naamwoord
پوست | pust | post (op sociale media) | zelfstandig naamwoord | | بوست
لايڤ | layv | live-uitzending | zelfstandig naamwoord
كانسوفگارضي | kansuvgārḍi | ik sla op, ik bewaar | werkwoord | Uit het Frans (*sauvegarder*).
هاشتاگ | haštag | hashtag | zelfstandig naamwoord
كونط | kunṭ | account | zelfstandig naamwoord | Uit het Frans (*compte*).
""")
gr = [
    gram("Chatspelling: cijfers zijn letters",
        tabel(["Cijfer", "Letter", "In een bericht", "Darija"], [
            ["3", "ع", "3afak", "عافاك|ʿāfāk"], ["7", "ح", "7ta ana", "حتى أنا|ḥtta āna"], ["9", "ق", "9rib", "قريب|qrīb"], ["kh / 5", "خ", "khoya", "خويا|xūya"], ["gh", "غ", "ghadi", "غادي|ġādi"], ["ch", "ش", "chno", "شنو|šnu"]], [1, 3]),
        waarom("Op de eerste telefoons zat geen Arabisch toetsenbord. Dus zochten jongeren cijfers die op de letter **lijken**: een 3 is een gespiegelde ع, een 7 heeft de vorm van ح, een 9 die van ق. Nu kan het wel in het Arabisch, maar de gewoonte bleef. *Ch* voor *sj* komt uit het Frans.")),
    gram("Korter dan kort",
        tabel(["Je leest", "Voluit", "Betekenis"], [
            ["slm", "سلام|salām", "hoi"], ["cv? / labas", "لاباس؟|lābās?", "alles goed?"], ["hmd", "الحمد لله|l-ḥəmdu li-llāh", "goed, gelukkig"], ["nchlh", "نشالله|nšāḷḷāh", "hopelijk"], ["bslm", "بسلامة|b-slāma", "doei"], ["wlh", "ولاه|wəḷḷāh", "echt waar"]], [1]),
        waarom("Het Arabisch laat klinkers van nature weg: كتب lees je ook zonder. In een chatbericht doen Marokkanen precies hetzelfde met Latijnse letters. *Slm* is dus geen luiheid, maar een Arabische gewoonte in een nieuw jasje."),
        letop("Schrijf zulke afkortingen niet aan een leraar, werkgever of schoonmoeder.")),
    gram("Lezen in drie stappen",
        tabel(["Bericht", "Uitgeklapt", "Nederlands"], [
            ["fin nta? tsnitk bzaf", "فين نتا؟ تسنيتك بزاف|fīn nta? tsənnītək bəzzāf", "waar ben je? ik wachtte lang"], ["mal9itch parking", "ما لقيتش پاركينگ|ma lqītš parking", "ik vond geen parkeerplek"], ["hanya 3lik", "هانيا عليك|hānya ʿlīk", "geeft niks"]], [1]),
        waarom("**1.** Zet de cijfers om in letters. **2.** Lees het hardop: met je oor herken je meer dan met je oog. **3.** Zoek de knippen: *mal9itch* is *ma + lqīt + š*. Iedereen spelt anders, dus verwacht geen vaste regels.")),
    gram("Een groepsgesprek",
        vb("""شكون جاي غدا للشاطئ؟ | škūn jāy ġədda l-š-šāṭiʾ? | Wie gaat er morgen mee naar het strand?
أنا! وغا نجيب معايا ختي. | āna! u ġa njīb mʿāya xti. | Ik! En ik neem mijn zus mee.
كريم شافو وما جاوبش، كيما العادة. | Karīm šāfu u ma jāwəbš, kīma l-ʿāda. | Karim heeft het gelezen en niet geantwoord, zoals altijd.
راني هنا! كنت كانسمع الڤوكال ديالك، فيه خمس دقايق!! | rāni hna! kunt kansməʿ l-vukal dyālək, fīh xəms dqāyəq!! | Ik ben er! Ik luisterde naar je spraakbericht, het duurt vijf minuten!!
صيفطو ليا الرابط د البلاصة عافاكم. | ṣīfṭu liya r-rābiṭ d l-blāṣa ʿāfākum. | Stuur me de link van de plek, alsjeblieft.
ها هو. وما تديروش التصاور ف الستوري، مي كاتبعني! | ha huwa. u ma tdīrūš t-tṣāwər f s-sṭuri, mmi kattəbʿni! | Hier. En zet de foto's niet in je story, mijn moeder volgt me!"""),
        letop("Een groep heet «گروب» (*grūp*). In familiegroepen begint elke dag met een bloem en «صباح الخير».")),
]
oef = [
    ("Woorden herkennen", [
        ko(SM, "متابعين | volgers\nپروفيل | profiel\nڤوكال | spraakbericht\nمود پاص | wachtwoord\nرابط | link"),
        ko(SM, "كانتبع | ik volg\nبلوكا | hij blokkeerde\nكانحدف | ik verwijder\nخاص | privé\nكونط | account"),
        lu(SM, "بلوكاتني ف الإنستا!", "Wat is er gebeurd?", ["Ze heeft me geblokkeerd.", "Ze volgt me.", "Ze stuurde me een foto."], "*blukātni*."),
        mk(SM, "Iemand stuurt je een bericht dat paracetamol gevaarlijk is, zonder bron. Wat is dat waarschijnlijk?", ["خبار كاذبة", "هاشتاگ", "كومنطير"], "Nepnieuws.", x="خبار كاذبة"),
    ]),
    ("Chatberichten lezen", [
        mk(SM, "*3afak jib m3ak lkhobz*", ["عافاك جيب معاك الخبز", "عافاك جيب معاك الحوت", "عيط ليا ملي تجيب الخبز"], "3 = ع, kh = خ."),
        mk(SM, "*wach baghi t9ra m3ana?*", ["Wil je met ons studeren?", "Wil je met ons eten?", "Wil je naar ons bellen?"], "9 = ق: *təqra*."),
        mk(SM, "*slm cv? hmd wnta?*", ["سلام، لاباس؟ الحمد لله، ونتا؟", "سلام، فين نتا؟", "بسلامة، نتلاقاو"], "Klinkers zelf invullen."),
        mk(SM, "*mafhmtch, 3awd 3afak*", ["Ik snap het niet, zeg het nog eens.", "Ik kom niet, bel me later.", "Ik vergat het, sorry."], "*ma fhəmtš, ʿāwəd*."),
        mk(SM, "Hoe schrijf je «حتى أنا قريب» in chatspelling?", ["7ta ana 9rib", "3ta ana 7rib", "9ta ana 3rib"], "7 = ح, 9 = ق.", x="تا"),
        mk(SM, "*nchoufk ghda nchlh*", ["Ik zie je morgen, hopelijk.", "Ik zag je gisteren.", "Zie ik je vanavond?"], "gh = غ, ch = ش."),
    ]),
    ("Online praten", [
        iv(SM, "قرا الميساج وخلاني ف ___.", "Hij las het bericht en liet me op 'gelezen' staan.", ["ڤو", "لايڤ", "رابط"], "Uit het Frans.", x="خلاني ف ڤو"),
        iv(SM, "بدل المود پاص، شي واحد دخل ل___ ديالك.", "Verander je wachtwoord, iemand is op je account gekomen.", ["لكونط", "لايك", "سكرين"], "Het account.", x="كونط"),
        od(SM, "Verwijder dat bericht voordat ze het ziet!", "حدف داك الميساج قبل ما تشوفو!", "«قبل ما» + kaal."),
        lu(SM, "دارت ڤوكال فيه عشرة د الدقايق", "Wat deed zij?", ["een spraakbericht van tien minuten", "een live van tien minuten", "tien spraakberichten"], "*vukal*."),
    ]),
    ("Vertalen", [
        an(SM, "ما تصدقش كلشي اللي كاتقرا ف الفايسبوك.", "ma tṣəddəqš kulši lli katqra f l-faysbuk.", ["geloof niet alles wat je op {facebook/Facebook} leest", "geloof niet alles wat je leest op {facebook/Facebook}"], "«صدق»: geloven.", x="خبار كاذبة"),
        an(SM, "الپروفيل ديالها خاص، خاصك تطلب.", "l-prufil dyālha xāṣṣ, xəṣṣək təṭləb.", ["haar profiel is privé{,/} je moet {een verzoek sturen/het vragen/vragen/het aanvragen/toestemming vragen}"], "«خاص» en «خاصك» lijken op elkaar!", x="خاص"),
        na(SM, "Stuur me de link. (tegen een man)", "صيفط ليا {الرابط/ليان/الليان}", "*ṣīfəṭ liya r-rābiṭ*.", x="رابط"),
        na(SM, "Hij heeft veel volgers.", "{/هو }عندو بزاف {د/ديال} المتابعين", "*ʿəndu bəzzāf d l-mutābiʿīn*.", x="متابعين"),
        na(SM, "Ik volg haar niet.", "{/أنا }ما كانتبعهاش", "*ma kantbəʿhāš*.", x="كانتبع"),
    ]),
    ("Zelf spreken", [spreek(SM, "Schrijf op papier vijf chatberichten in cijferspelling (een groet, een vraag, een excuus, een afspraak, een grap). Lees ze daarna hardop voor, alsof je een spraakbericht inspreekt.",
        """سلام خويا، لاباس؟ فين غا نتلاقاو غدا؟ | salām xūya, lābās? fīn ġa ntlāqāw ġədda? | slm khoya, labas? fin gha ntla9aw ghda? (Hoi broer, alles goed? Waar spreken we morgen af?)
سمح ليا، ما شفتش الميساج ديالك تا دابا. | sməḥ liya, ma šəftš l-mīsāj dyālək ta dāba. | sme7 liya, machftch lmessage dyalk ta daba. (Sorry, ik zag je bericht nu pas.)""",
        ["Ik gebruikte *3, 7* en *9* op de goede plek.", "Ik gebruikte minstens drie afkortingen.", "Hardop klonk het als gewoon Darija.", "Ik gebruikte een onlinewoord zoals *story*, *link* of *spraakbericht*."],
        "Volg een Marokkaanse kok of komiek online en lees elke dag vijf reacties. Gratis leesles.")]),
]
toets = [
    ko(SM, "ستوري | story\nكومنطير | reactie\nسكرين | screenshot\nعام | openbaar\nكايكتب دابا | is aan het typen"),
    mk(SM, "Welke letter is de *7*?", ["ح", "ع", "ق"], "Dezelfde vorm.", x="كانحدف"),
    mk(SM, "*sba7 lkhir a lalla*", ["صباح الخير أ لالة", "سبع الخيرات", "صباح الحليب"], "7 = ح, kh = خ.", x="لالة"),
    mk(SM, "*9oltlik bli ghadi n3iyt*", ["Ik zei je dat ik ga bellen.", "Hij zei dat hij gaat eten.", "Zeg hem dat hij belt."], "*qəlt līk bəlli ġādi nʿəyyəṭ*."),
    mk(SM, "Wat doe je met een foto die je wilt bewaren?", ["كانسوفگارضيها", "كانحدفها", "كانبلوكيها"], "Opslaan.", x="كانسوفگارضي"),
    mk(SM, "*wlh ma 3raft*", ["Ik weet het echt niet.", "Ik weet het al.", "Hij weet het niet."], "*wəḷḷāh ma ʿrəft*.", x="ولاه"),
    lu(SM, "دير ليها لايك وتبعها", "Wat moet je doen?", ["liken en volgen", "liken en delen", "volgen en reageren"], "*layk u tbəʿha*."),
    lu(SM, "نسيت المود پاص ديال الكونط", "Wat is het probleem?", ["wachtwoord vergeten", "account verwijderd", "telefoon kwijt"], "*l-mud pāṣ*."),
    iv(SM, "التصاور ديالي خاصين، ماشي ___.", "Mijn foto's zijn privé, niet openbaar.", ["عامين", "كاذبين", "متابعين"], "Meervoud van «عام»."),
    iv(SM, "كانشوف فيها كايكتب ___، ولكن ما وصل والو.", "Ik zie dat hij aan het typen is, maar er komt niets.", ["دابا", "البارح", "غدا"], "Nu.", x="كايكتب دابا"),
    od(SM, "Ze zag mijn story en stuurde me een bericht.", "شافت الستوري ديالي وصيفطات ليا ميساج.", "Twee gebeurtenissen."),
    an(SM, "خلاتني ف ڤو تلت أيام!", "xəllātni f vu tlət iyyām!", ["{ze/zij} liet me drie dagen op {gelezen/'gelezen'} staan", "{ze/zij} heeft me drie dagen op {gelezen/'gelezen'} laten staan", "{ze/zij} las het en antwoordde drie dagen niet"], "Pijnlijk.", x="خلاني ف ڤو"),
    na(SM, "Dat is nepnieuws.", "{هادي/هادو/هادشي} {خبار كاذبة/أخبار كاذبة/خبار كادبة}", "*hādi xbār kādiba*.", x="خبار كاذبة"),
]
les(2, 8, "L88", "Sociale media", "Lezen en schrijven zoals online", ["chatberichten met cijfers en afkortingen lezen.", "over sociale media praten.", "zelf een kort online bericht schrijven."], wd, gr, oef, toets)

# ───────────────────────────── H22 ─────────────────────────────
gr = [
    gram("Overzicht: één zin, vier gedaantes",
        tabel(["Vorm", "Zo ziet het eruit"], [
            ["rustig", "غادي نمشي حتى أنا أ خويا|ġādi nəmši ḥtta āna a xūya"], ["snel", "غا نمشي تا أنا أ خويا|ġa nəmši tāna a xūya"], ["noorden", "غادي نمشي حتى أنا أ خاي|ġādi nəmši ḥtta āna a xāy"], ["netjes", "حتى أنا غادي نمشي أ سيدي|ḥtta āna ġādi nəmši a sīdi"]], [1]),
        waarom("De boodschap is vier keer dezelfde: *ik ga ook*. Wat verandert, vertelt iets over **jou en de ander**: hoe goed jullie elkaar kennen, waar je vandaan komt en hoeveel haast je hebt. Dat is wat gevorderden horen en beginners missen.")),
    gram("Overzicht: welke toon waar?",
        tabel(["Situatie", "Toon", "Begin"], [
            ["appgroep van vrienden", "los, afgekort", "سلام، لاباس؟|salām, lābās?"], ["de bakker", "vriendelijk", "عافاك أ خويا|ʿāfāk a xūya"], ["de gemeente", "netjes", "إلا سمحتي أ لالة|īla sməḥti a lālla"], ["schoonvader", "heel netjes", "السلام عليكم أ الحاج|s-salāmu ʿlīkum a l-ḥājj"]], [2]),
        waarom("Je kunt niet op alles tegelijk letten. Let daarom alleen op je **eerste woorden**. Heb je de goede aanspreking, dan volgt de rest van de toon vanzelf.")),
    gram("Een volledig gesprek",
        vb("""سلام! كيداير؟ شفتي الميساج ديالي؟ | salām! kidāyər? šəfti l-mīsāj dyāli? | Hoi! Hoe is het? Heb je mijn bericht gezien?
شفتو، سمح ليا. غا كنت مع نسيبي، ما قدرتش نجاوب. | šəftu, sməḥ liya. ġa kunt mʿa nsībi, ma qdərtš njāwəb. | Ja, sorry. Ik zat bij mijn schoonvader, ik kon niet antwoorden.
وكيفاش داز؟ قلتي ليه أ الحاج؟ | u kīfāš dāz? qəlti lih a l-ḥājj? | En hoe ging het? Zei je 'meneer' tegen hem?
لا، زلقات ليا وقلت ليه أ عشيري… | la, zəlqat liya u qəlt lih a ʿšīri… | Nee, het floepte eruit en ik zei 'maat'…
سير تا تجي! وشنو دار؟ | sīr ta tji! u šnu dār? | Dat meen je niet! En wat deed hij?
ضحك وقاليا: من دابا نتا عشيري! هو من الشمال، ناس زوينين. | ḍḥək u qālliya: mən dāba nta ʿšīri! huwa mən š-šamāl, nās zwīnīn. | Hij lachte en zei: vanaf nu ben jij mijn maat! Hij komt uit het noorden, lieve mensen."""),
        letop("Een fout in de toon is geen ramp, zolang je lacht en het herstelt met «ما تآخدنيش».")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "لهجة | dialect, accent\nاحترام | respect\nمتابعين | volgers\nبلاتي | wacht even\nرابط | link"),
        ko(V, "مالك؟ | wat heb je?\nعشيري | mijn maat\nالشرق | het oosten\nخاص | privé\nهانيا | het zit goed"),
        lu(SN, "غا نصيفط ليك الرابط تا نوصل", "Wanneer krijg je de link?", ["als deze persoon er is", "nu meteen", "gisteren al"], "*ta nuwṣəl*: pas als ik aankom."),
        mk(TN, "Welke aanspreking past bij een leraar?", ["أ أستاذ", "أ الساط", "أ عشيري"], "Netjes.", x="أستاذ"),
    ]),
    ("Zelfde boodschap, andere vorm", [
        vv(SN, "Schrijf de rustige vorm:", [("غا نشوف", "غادي نشوف", "ġādi nšūf"), ("تا هو", "حتى هو", "ḥtta huwa"), ("قاليا", "قال ليا", "qāl liya")], "Klap de kleine woorden uit."),
        mk(ST, "«وين راك دروك؟» In de woorden van het midden:", ["فين نتا دابا؟", "شنو كادير دابا؟", "فوقاش جيتي؟"], "Oosten: waar ben je nu?", x="وين"),
        mk(SM, "*sme7 liya, t3ttlt*", ["Sorry, ik ben laat.", "Sorry, ik ben moe.", "Sorry, ik vergat het."], "*sməḥ liya, tʿəṭṭəlt*."),
        mk(TN, "Maak dit netter: «سكت!»", ["من بعد إذنك، واش ممكن شوية د الهدوء؟", "سكت أ الساط!", "علاه كاتهضر؟"], "Een lange aanloop.", x="من بعد إذنك"),
        iv(SN, "كايمشي ___ عندو الوقت كامل.", "Hij loopt alsof hij alle tijd heeft.", ["بحالا", "بلاتي", "نيت"], "*Alsof*.", x="بحالا"),
    ]),
    ("Zinnen bouwen", [
        od(TN, "Neem me niet kwalijk mevrouw, ik dacht dat u mijn zus was.", "ما تآخدنيش أ لالة، حسابني نتي ختي.", "«حسابني»: ik dacht (ten onrechte)."),
        od(SM, "Ze blokkeerde hem omdat hij onbeleefd was.", "بلوكاتو حيت كان قليل الترابي.", "«حيت» + zin.", ["حيت كان قليل الترابي بلوكاتو."]),
        lu(ST, "ما عرفتش شني بغا يقول", "Uit welke streek komt deze spreker waarschijnlijk?", ["het noorden", "het oosten", "het zuiden"], "*šənni*: wat."),
    ]),
    ("Vertalen", [
        an(SN, "تا حنا غا نبقاو ف الدار.", "ta ḥna ġa nbqāw f d-dār.", ["{wij/we} {blijven/gaan/zullen} ook thuis{/ blijven}"], "*ta* = ook, *ġa* = gaan.", x="تا"),
        an(TN, "كايهضر مع كلشي بالاحترام، صغير ولا كبير.", "kayhḍər mʿa kulši b l-iḥtirām, ṣġīr wəlla kbīr.", ["hij {praat/spreekt} {met iedereen met respect/met respect met iedereen/respectvol met iedereen}{,/} {jong of oud/klein of groot/groot of klein/oud of jong}"], "«بالاحترام»: met respect.", x="احترام"),
        na(SM, "Stuur me een spraakbericht. (tegen een man)", "{صيفط/دير} ليا {ڤوكال/فوكال/شي ڤوكال/واحد الڤوكال}", "*ṣīfəṭ liya vukal*.", x="ڤوكال"),
        na(SN, "Waar is hij?", "{فيناهو/فين هو}", "*fīnāhuwa?*", x="فيناهو؟"),
        na(TN, "Met uw toestemming.", "{من بعد إذنك/بعد إذنك/بإذنك}", "*mən bəʿd ʾidnək*.", x="من بعد إذنك"),
    ]),
    ("Zelf spreken", [spreek(TN, "Vertel hardop één klein nieuwtje (je hebt een nieuwe fiets) vier keer: snel aan een vriend, als spraakbericht in een groep, netjes aan een oudere buurman, en alsof je iemand uit het oosten nadoet.",
        """ولاه أ عشيري، شريت بيسكليت غا البارح! | wəḷḷāh a ʿšīri, šrīt bisklīt ġa l-bārəḥ! | Echt man, ik heb gisteren pas een fiets gekocht!
السلام عليكم أ الحاج. البارح شريت واحد البيسكليت، ما تآخدنيش على الصداع. | s-salāmu ʿlīkum a l-ḥājj. l-bārəḥ šrīt wāḥəd l-bisklīt, ma tāxədnīš ʿla ṣ-ṣdāʿ. | Goedendag meneer. Ik heb gisteren een fiets gekocht, neem me niet kwalijk voor de herrie.""",
        ["Ik vertelde hetzelfde op vier manieren.", "De eerste woorden pasten steeds bij de persoon.", "In de snelle versie zaten *ġa* en *ta*.", "De nette versie had een langere aanloop."],
        "Let een dag lang op hoe je in het Nederlands van toon wisselt. Je doet het al vanzelf.")]),
]
toets = [
    ko(V, "ڤوكال | spraakbericht\nالشمال | het noorden\nلالة | mevrouw\nدير النية | heb vertrouwen\nكانحدف | ik verwijder"),
    mk(SN, "Wat betekent «غا شوية»?", ["een klein beetje maar", "het gaat een beetje", "tot straks"], "*ġa* = *ġīr*.", x="غا"),
    mk(ST, "Welk woord hoort **niet** bij het midden van Marokko?", ["دروك", "دابا", "فين"], "Oosten.", x="دروك"),
    mk(TN, "Je hebt een oudere man per ongeluk geduwd. Wat zeg je?", ["ما تآخدنيش أ الحاج", "هانيا أ عشيري", "بلاتي أ الساط"], "Excuus + respect.", x="ما تآخدنيش"),
    mk(SM, "*3lach mab9itich katjawbi?*", ["Waarom antwoord je niet meer?", "Waarom kwam je niet terug?", "Waarom bel je zo laat?"], "*ʿlāš ma bqītīš katjāwbi?*"),
    lu(SN, "آش كاين؟ علاه كاتبكي؟", "Wat vraagt deze persoon?", ["wat er is en waarom ze huilt", "waar ze is en waarom ze belt", "wie er is en waarom ze lacht"], "*āš kāyn? ʿlāh?*"),
    lu(TN, "سي أحمد راجل محترم بزاف", "Hoe is Ahmed?", ["heel netjes", "heel streng", "heel grappig"], "*muḥtaram*."),
    iv(SM, "ما ___ حتى واحد ما كانعرفوش.", "Ik volg niemand die ik niet ken.", ["كانتبع", "كاندير", "كانحدف"], "Volgen.", x="كانتبع"),
    iv(SN, "هو ___ اللي كنت كانقلب عليه!", "Hij is precies degene die ik zocht!", ["نيت", "تا", "غا"], "«نيت»: precies.", x="نيت"),
    vh(ZO, "Vervoeg in het heden: «كدب» (liegen)", "kdeb", "ana nti huma", "*kankdəb, katkədbi, kaykədbu*."),
    vv(ST, "Zeg het met de woorden van het midden:", [("واه", "إييه", "iyyeh"), ("وين", "فين", "fīn"), ("خاي", "خويا", "xūya")], "Van streek naar midden."),
    od(SN, "Hij zei me dat hij ook gaat komen.", "قاليا بلي تا هو غا يجي.", "Drie snelle vormen."),
    an(ST, "كانعرفو من اللهجة ديالو، هو من وجدة.", "kanʿərfu mən l-ləhja dyālu, huwa mən Wəjda.", ["ik {herken/ken} hem aan zijn {accent/dialect}{,/} hij komt uit {Oujda/oujda}", "ik {herken/ken} hem aan zijn {accent/dialect}{,/} hij is uit {Oujda/oujda}"], "«من اللهجة»: aan het accent.", x="لهجة"),
    na(TN, "Hoe mag ik u noemen?", "{كيفاش/شنو} نعيط {ليك/لحضرتك}", "*kīfāš nʿəyyəṭ līk?*", x="كيفاش نعيط ليك؟"),
]
les(2, 8, "H22", "Herhaling blok 22", "Snel, streek, toon en chat", ["dezelfde boodschap in vier vormen herkennen.", "je toon kiezen bij de persoon.", "snelle en geschreven spreektaal uitklappen."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 85 tot en met 88 in je flashcards.")
