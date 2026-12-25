"""Darija, jaar 2 periode 8 blok 24: L93 t/m L96, H24, PT8 en NE4.  Gebruik: py tools/darija/p8_blok24.py"""
from dlib import *
tags(da_examen_luisteren="Examentraining luisteren", da_examen_spreken="Examentraining spreken", da_examen_schrijven="Examentraining lezen en schrijven", da_terugblik="Terugblik en vooruitblik")
V, D, LE, LU, VE, VR, VT, KA, BI, VO, NO, AL, ZO, MI, ME, DV, LY, VTT = "da-woorden", "da-gesprek", "da-lezen", "da-luisteren", "da-vertellen", "da-vroeger", "da-verleden", "da-kaal", "da-bijzin", "da-volgorde", "da-nog", "da-als", "da-zou", "da-misschien", "da-mening", "da-doorvertellen", "da-lijdend", "da-verteltijden"
VD, DB, EL, TO, AV, DI, HH, KE, SP, NA_, MG, PE, SW, GR = "da-verdubbeld", "da-dubbel", "da-elkaar", "da-toelaten", "da-advies", "da-discussie", "da-hem-haar", "da-keuken", "da-sport", "da-nadruk", "da-migratie", "da-pech", "da-spreekwoorden", "da-geboorte-rouw"
SN, ST, TN, SM, NI, MC, CO, VV = "da-snel", "da-streek", "da-toon", "da-sociaal", "da-nieuws", "da-milieu", "da-conflict", "da-volksverhaal"
XL, XS, XW, TB = "da-examen-luisteren", "da-examen-spreken", "da-examen-schrijven", "da-terugblik"

# ───────────────────────────── L93 ─────────────────────────────
wd = woorden(2, 8, "L93", """
الفكرة العامة | l-fikra l-ʿāmma | de hoofdgedachte | uitdrukking
كلمة مفتاح | kəlma məftāḥ | sleutelwoord | uitdrukking
كانخمن | kanxəmmən | ik gok, ik raad | werkwoord
سياق | siyāq | context | zelfstandig naamwoord
مقطع | məqṭaʿ | fragment | zelfstandig naamwoord
نبرة | nəbra | toon (van de stem) | zelfstandig naamwoord
تمرين | təmrīn | oefening | zelfstandig naamwoord
تمارين | tamārīn | oefeningen | zelfstandig naamwoord (meervoud)
كانستنتج | kanstəntəj | ik leid af, ik concludeer | werkwoord
شكون كايهضر؟ | škūn kayhḍər? | wie is er aan het woord? | uitdrukking
فين كاينين؟ | fīn kāynīn? | waar zijn ze? | uitdrukking
على شنو كايهضرو؟ | ʿla šnu kayhəḍru? | waar hebben ze het over? | uitdrukking
شنو باغي؟ | šnu bāġi? | wat wil hij? | uitdrukking
دوزت الامتحان | duwwəzt l-imtiḥān | ik heb examen gedaan | uitdrukking
ما شديتش كلشي | ma šəddītš kulši | ik heb niet alles opgevangen | uitdrukking
""")
gr = [
    gram("Drie keer luisteren, drie vragen",
        tabel(["Ronde", "Vraag", "Waar let je op?"], [
            ["1", "شكون وفين؟|škūn u fīn?", "stemmen, geluiden, begroeting"], ["2", "على شنو؟|ʿla šnu?", "woorden die terugkomen"], ["3", "شنو بالضبط؟|šnu b ḍ-ḍəbṭ?", "getallen, tijden, namen, niet"]], [1]),
        waarom("Wie meteen op details jaagt, mist het geheel, en zonder geheel kun je de details niet plaatsen. Weet je dat het een gesprek bij de bakker is, dan **verwacht** je *xubz, dərhəm, šḥāl*. Je oor herkent veel sneller wat het al verwacht.")),
    gram("Kleine woorden die alles omdraaien",
        tabel(["Je hoort", "Let op", "Betekenis"], [
            ["ما بقاش كايخدم|ma bqāš kayxdəm", "ma … š", "hij werkt niet meer"], ["مازال ما جا|māzāl ma ja", "māzāl ma", "hij is er nog niet"], ["ما جا حتى للعشرة|ma ja ḥtta l-l-ʿəšra", "ma … ḥtta", "hij kwam pas om tien uur"], ["كان غادي يجي|kān ġādi yji", "kān ġādi", "hij zou komen (en kwam niet)"], ["كون جا…|kūn ja…", "kūn", "als hij was gekomen"]], [0]),
        waarom("Examenvragen gaan bijna altijd over deze woordjes, want ze keren de betekenis om. Hoor je een werkwoord, vraag je dan altijd af: is het **echt gebeurd**? *Kān ġādi* en *kūn* zeggen allebei: nee.")),
    gram("Wat doe je als je iets niet verstaat?",
        vb("""ما شديتش كلشي، ولكن فهمت الفكرة العامة. | ma šəddītš kulši, walākin fhəmt l-fikra l-ʿāmma. | Ik heb niet alles opgevangen, maar ik begreep de hoofdgedachte.
من السياق، كانستنتج بلي هما خوت. | mən s-siyāq, kanstəntəj bəlli huma xūt. | Uit de context leid ik af dat het broers zijn."""),
        waarom("Ook een Marokkaan verstaat in een druk café niet elk woord. Het verschil met een beginner is dat hij **doorluistert**. Blijf je hangen bij één woord, dan mis je de volgende tien. Laat het los; vaak komt het terug.")),
    gram("Luistertekst: het bericht van Samira",
        vb("""سلام أ ليلى، أنا سميرة. سمحي ليا على الڤوكال الطويل. | salām a Layla, āna Samīra. səmḥi liya ʿla l-vukal ṭ-ṭwīl. | Hoi Layla, met Samira. Sorry voor het lange spraakbericht.
كنت غادي نجي عندك اليوم، ولكن الدري ناض بالسخانة. | kunt ġādi nji ʿəndək l-yūm, walākin d-dərri nāḍ b s-sxāna. | Ik zou vandaag bij je komen, maar mijn zoontje werd wakker met koorts.
الطبيب قال ما كاين ما يخلع، خاصو غير يرتاح يومين. | ṭ-ṭbīb qāl ma kāyn ma yxləʿ, xəṣṣu ġīr yrtāḥ yūmayn. | De dokter zei dat het niets ernstigs is; hij moet alleen twee dagen rusten.
إيوا، نخليوها حتى للسبت؟ نجيب معايا الكيكة اللي وعدتك بيها. | īwa, nxəllīwha ḥtta l-s-səbt? njīb mʿāya l-kīka lli wʿədtək bīha. | Zullen we het uitstellen tot zaterdag? Dan neem ik de cake mee die ik je beloofd heb.
عيطي ليا، ولكن ماشي قبل الخمسة، حيت الدري ناعس. يالاه بوسة! | ʿəyyṭi liya, walākin māši qbəl l-xəmsa, ḥīt d-dərri nāʿəs. yaḷḷāh būsa! | Bel me, maar niet voor vijf uur, want hij slaapt. Dag, kus!"""),
        letop("Verberg eerst de tekst en luister alleen. Beantwoord dan: wie, waarom, wat nu, wanneer bellen?")),
]
oef = [
    ("Woorden herkennen", [
        ko(XL, "الفكرة العامة | de hoofdgedachte\nكلمة مفتاح | sleutelwoord\nسياق | context\nمقطع | fragment\nتمرين | oefening"),
        ko(XL, "كانخمن | ik gok\nكانستنتج | ik leid af\nشكون كايهضر؟ | wie is er aan het woord?\nفين كاينين؟ | waar zijn ze?\nشنو باغي؟ | wat wil hij?"),
        lu(XL, "السلام، عطيني جوج خبزات وكرواصة عافاك", "Waar zijn ze?", ["bij de bakker", "bij de slager", "bij de bank"], "*xubzāt, kruwaṣa*."),
        lu(XL, "حل فمك، فين كايضرك بالضبط؟", "Wie is er aan het woord?", ["de tandarts", "de kapper", "de leraar"], "*Doe je mond open.*"),
    ]),
    ("Hoofdzaak en detail", [
        lu(XL, "الدار زوينة وقريبة من البحر، ولكن الكرا غالي علينا", "Gaan ze het huis waarschijnlijk huren?", ["nee, het is te duur", "ja, het is mooi", "nee, het is te ver"], "Na *walākin* komt het belangrijkste."),
        lu(XL, "كنت غادي نشري الطوموبيل، ومن بعد سمعت على المشكل ديال الموطور", "Heeft deze persoon de auto gekocht?", ["nee", "ja", "dat weet je niet"], "*Kunt ġādi*: ik zou."),
        lu(XL, "التران د التمنية تلغى، كاين واحد مع تسعود ونص", "Hoe laat vertrekt de trein die wel rijdt?", ["half tien", "acht uur", "negen uur"], "*tsəʿūd u nəṣṣ*: 9.30 uur."),
        lu(XL, "مازال ما جاوبوني من الخدمة الجديدة", "Wat weet deze persoon?", ["nog niets", "dat hij is aangenomen", "dat hij is afgewezen"], "*māzāl ma*: nog niet."),
        lu(XL, "ما كملنا حتى للوحدة د الليل", "Wanneer waren ze klaar?", ["pas om één uur 's nachts", "voor één uur", "nog steeds niet"], "«ما … حتى»: pas."),
        lu(XL, "كون قلتيها ليا البارح، كون جبتها معايا", "Heeft deze persoon het bij zich?", ["nee", "ja", "de helft"], "«كون»: het is niet gebeurd."),
    ]),
    ("Het bericht van Samira", [
        mk(XL, "Waarom kwam Samira niet?", ["Haar zoontje had koorts.", "Ze moest werken.", "Ze had de cake niet af."], "*nāḍ b s-sxāna*."),
        mk(XL, "Wat stelt ze voor?", ["zaterdag af te spreken", "over twee dagen te bellen", "de afspraak af te zeggen"], "*nxəllīwha ḥtta l-s-səbt*."),
        mk(XL, "Wanneer mag Layla bellen?", ["na vijven", "voor vijven", "zaterdag"], "*māši qbəl l-xəmsa*."),
        od(XL, "Ik begreep de hoofdgedachte, maar niet alle details.", "فهمت الفكرة العامة، ولكن ماشي التفاصيل كاملين.", "Heel normaal."),
    ]),
    ("Vertalen", [
        an(XL, "من النبرة ديالو، باينة بلي مقلق.", "mən n-nəbra dyālu, bāyna bəlli mqəlləq.", ["{aan/uit} zijn {toon/stem} {hoor je/merk je/blijkt/is duidelijk/is te horen} dat hij {boos/van streek/geïrriteerd/bezorgd/ongerust} is", "je {hoort/merkt} aan zijn {toon/stem} dat hij {boos/van streek/geïrriteerd/bezorgd/ongerust} is"], "De toon vertelt ook iets.", x="نبرة"),
        an(XL, "إلا ما فهمتيش شي كلمة، كمل السماع.", "īla ma fhəmtīš ši kəlma, kəmməl s-smāʿ.", ["als je een woord niet {begrijpt/verstaat}{,/} {luister door/luister verder/blijf luisteren/ga door met luisteren}"], "De gouden regel.", x="كلمة"),
        na(XL, "Ik heb niet alles opgevangen.", "ما {شديتش/فهمتش/سمعتش} كلشي", "*ma šəddītš kulši*.", x="ما شديتش كلشي"),
        na(XL, "Waar hebben ze het over?", "على {شنو/آش} {/هوما }كايهضرو", "*ʿla šnu kayhəḍru?*", x="على شنو كايهضرو؟"),
        na(XL, "Hij werkt niet meer.", "{/هو }ما {بقاش/بقى} كايخدم", "*ma bqāš kayxdəm*.", x="خدام"),
    ]),
    ("Zelf spreken", [spreek(XL, "Luister naar een Marokkaans fragment van één minuut (video, radio of spraakbericht), drie keer. Vertel na elke ronde hardop wat je weet: eerst wie en waar, dan waarover, dan drie details.",
        """ف الأول سمعت راجل ومرا، كايبان ليا ف القهوة. | f l-ʾuwwəl sməʿt rājəl u mra, kaybān liya f l-qəhwa. | Eerst hoorde ik een man en een vrouw, volgens mij in een café.
كايهضرو على السفر. عاودو كلمة الطيارة تلاتة د المرات. | kayhəḍru ʿla s-sfər. ʿāwdu kəlmət ṭ-ṭiyyāra tlāta d l-mərrāt. | Ze hebben het over een reis. Ze herhaalden het woord vliegtuig drie keer.""",
        ["Ik luisterde drie keer met steeds een andere vraag.", "Ik noemde na ronde 1 alleen wie en waar.", "Ik gebruikte *kaybān liya* of *kanstəntəj*.", "Ik noemde drie details."],
        "Eén minuut per dag, drie keer luisteren. Na een maand hoor je het verschil.")]),
]
toets = [
    ko(XL, "نبرة | toon (van de stem)\nتمارين | oefeningen\nدوزت الامتحان | ik heb examen gedaan\nما شديتش كلشي | ik heb niet alles opgevangen\nعلى شنو كايهضرو؟ | waar hebben ze het over?"),
    mk(XL, "Waar let je op in de eerste luisterronde?", ["wie en waar", "getallen", "moeilijke woorden"], "Eerst het geheel."),
    mk(XL, "Wat doe je als je één woord niet verstaat?", ["doorluisteren", "stoppen en het opzoeken", "opnieuw beginnen"], "Anders mis je de volgende tien."),
    lu(XL, "كان غادي يولي طبيب، ولكن حبس القراية", "Is hij arts?", ["nee", "ja", "bijna, hij studeert nog"], "*Kān ġādi*: hij zou."),
    lu(XL, "ما بقاوش كايسكنو هنا، مشاو لأكادير", "Waar wonen ze nu?", ["in Agadir", "hier", "dat is onbekend"], "*ma bqāwš*: niet meer."),
    lu(XL, "العشا واجد، غسلو يديكم!", "Tegen wie praat deze persoon waarschijnlijk?", ["tegen kinderen", "tegen een ober", "tegen één gast"], "*yəddīkum*: jullie handen."),
    lu(XL, "ما بغيتش القهوة، عطيني غير كاس د الما", "Wat wil deze persoon?", ["water", "koffie", "koffie en water"], "*ġīr*: alleen."),
    lu(XL, "الحفلة تأجلات من السبت للحد", "Wanneer is het feest?", ["zondag", "zaterdag", "het gaat niet door"], "*l-l-ḥədd*: naar zondag."),
    lu(XL, "كون ما كانتش الشتا، كون مشينا على رجلينا", "Hoe gingen ze?", ["niet te voet", "te voet", "ze bleven thuis"], "*Kūn*: het regende wel."),
    lu(XL, "بنتي الكبيرة فرنسا، والصغيرة مازال معانا", "Wie woont er nog thuis?", ["de jongste dochter", "de oudste dochter", "allebei"], "*ṣ-ṣġīra māzāl mʿāna*."),
    iv(XL, "من ___، فهمت بلي هضرو على الكرا.", "Uit de context begreep ik dat ze het over de huur hadden.", ["السياق", "المقطع", "التمرين"], "Context.", x="سياق"),
    an(XL, "ما وصل حتى للتسعود، ولكن ما فاتو والو.", "ma wṣəl ḥtta l-t-təsʿūd, walākin ma fātu wālu.", ["hij kwam pas om negen uur{/ aan}{,/} maar {hij heeft niets gemist/hij miste niets/heeft niets gemist/miste niets}"], "Pas + niets."),
    na(XL, "Wie is er aan het woord?", "شكون {/اللي }كايهضر", "*škūn kayhḍər?*", x="شكون كايهضر؟"),
]
les(2, 8, "L93", "Examentraining luisteren", "Hoofdzaken en details verstaan", ["in drie rondes naar een fragment luisteren.", "horen of iets echt gebeurd is of niet.", "rustig doorluisteren als ik iets mis."], wd, gr, oef, toets)

# ───────────────────────────── L94 ─────────────────────────────
wd = woorden(2, 8, "L94", """
كيفاش غادي نقول | kīfāš ġādi nqūl | hoe zal ik het zeggen | uitdrukking
خليني نفكر | xəllīni nfəkkər | laat me even nadenken | uitdrukking
شي حاجة بحال | ši ḥāja bḥāl | iets zoals | uitdrukking
داك الشي اللي | dāk š-ši lli | dat ding waarmee, dat wat | uitdrukking
بغيت نقول | bġīt nqūl | ik bedoel, ik wilde zeggen | uitdrukking
هربات عليا الكلمة | hərbat ʿliya l-kəlma | het woord ontschiet me | uitdrukking
بمعنى آخر | b-maʿna ʾāxur | met andere woorden | uitdrukking
باختصار | b-xtiṣār | kortom | bijwoord
نرجعو للموضوع | nrəjʿu l-l-məwḍūʿ | terug naar het onderwerp | uitdrukking
على ذكر | ʿla dikr | over … gesproken | uitdrukking | | على دكر
ونتا، شنو رأيك؟ | u nta, šnu raʾyək? | en wat vind jij? | uitdrukking
وصلات الفكرة؟ | wəṣlat l-fikra? | is het duidelijk? | uitdrukking
كانشرح | kanšrəḥ | ik leg uit | werkwoord
كانوصف | kanwṣəf | ik beschrijf | werkwoord
بلا ما نطول عليكم | bla ma nṭəwwəl ʿlīkum | om het kort te houden | uitdrukking
""")
gr = [
    gram("Tijd winnen zonder stil te vallen",
        tabel(["Je hebt nodig…", "Je zegt", "Nederlands"], [
            ["twee seconden", "إيوا…، يعني…|īwa…, yəʿni…", "nou…, dus…"], ["vijf seconden", "كيفاش غادي نقول…|kīfāš ġādi nqūl…", "hoe zal ik het zeggen…"], ["tien seconden", "سؤال مزيان! خليني نفكر|suʾāl məzyān! xəllīni nfəkkər", "goede vraag! laat me even nadenken"]], [1]),
        waarom("Stilte voelt voor jou als één tel en voor de ander als een half uur. Met een vulzinnetje houd je de **beurt**: *ik ben nog niet klaar*. Moedertaalsprekers doen dit de hele dag. Het is dus geen trucje, maar vloeiend praten.")),
    gram("Een woord kwijt? Omschrijf het",
        vb("""داك الشي اللي كانفتحو بيه القرعة. | dāk š-ši lli kanfətḥu bīh l-qərʿa. | Dat ding waarmee je een fles openmaakt.
شي حاجة بحال الكرسي، ولكن طويلة، كاينعسو عليها. | ši ḥāja bḥāl l-kursi, walākin ṭwīla, kaynəʿsu ʿlīha. | Iets zoals een stoel, maar lang, waar je op kunt slapen."""),
        tabel(["Stap", "Bouwsteen"], [
            ["waar lijkt het op?", "شي حاجة بحال…|ši ḥāja bḥāl…"], ["wat doe je ermee?", "اللي كان… بيه|lli kan-… bīh"], ["waar vind je het?", "كاتلقاه ف…|katəlqāh f…"], ["wat is het tegendeel?", "عكس…|ʿəks…"]], [1]),
        waarom("Een examinator kijkt niet of je elk woord kent, maar of je er **omheen** kunt. Met «اللي … بيه» bouw je met vijf kleine woorden elk groot woord na. Vaak roept de ander het dan voor je, en heb je het gratis geleerd.")),
    gram("Een fout herstellen en een gesprek sturen",
        vb("""مشات… بغيت نقول، مشيت. | mšāt… bġīt nqūl, mšīt. | Zij ging… ik bedoel, ik ging.
على ذكر السفر، فين مشيتي هاد الصيف؟ | ʿla dikr s-sfər, fīn mšīti had ṣ-ṣīf? | Over reizen gesproken, waar ging jij deze zomer heen?
باختصار، كان نهار زوين. ونتا، شنو رأيك؟ | b-xtiṣār, kān nhār zwīn. u nta, šnu raʾyək? | Kortom, het was een mooie dag. En wat vind jij?"""),
        waarom("Een gesprek van tien minuten is geen toespraak van tien minuten. Je hoeft maar de **helft** te vullen, als je de bal teruggooit. En een fout die je zelf herstelt, telt in een examen bijna als pluspunt: je hoorde hem.")),
    gram("Voorbeeldexamen: over je buurt",
        vb("""هضر ليا شوية على الحومة ديالك. | hḍər liya šwiyya ʿla l-ḥuma dyālək. | Vertel me eens iets over je buurt.
إيوا، أنا ساكن ف واحد الحومة هانية. فيها… هربات عليا الكلمة… داك الشي اللي كايلعبو فيه الدراري. | īwa, āna sākən f wāḥəd l-ḥuma hānya. fīha… hərbat ʿliya l-kəlma… dāk š-ši lli kayləʿbu fīh d-drāri. | Nou, ik woon in een rustige buurt. Er is een… het woord ontschiet me… dat waar de kinderen in spelen.
الجردة؟ | j-jərda? | Een park?
هي هاديك، الجردة! شكرا. وشنو كاين كتر؟ خليني نفكر… السوق نهار السبت. | hiya hadīk, j-jərda! šukran. u šnu kāyn ktər? xəllīni nfəkkər… s-sūq nhār s-səbt. | Precies, een park! Bedankt. En wat nog meer? Even denken… de markt op zaterdag.
وشنو كون بدلتي فيها؟ | u šnu kūn bəddəlti fīha? | En wat zou je eraan veranderen?
كون كان عليا، كون نقصت من الطوموبيلات. باختصار: شجر كتر، صداع قل. ونتا، كيفاش الحومة ديالك؟ | kūn kān ʿliya, kūn nqəṣt mən ṭ-ṭumubilāt. b-xtiṣār: šjər ktər, ṣdāʿ qəll. u nta, kīfāš l-ḥuma dyālək? | Als het aan mij lag, had ik minder auto's. Kortom: meer bomen, minder lawaai. En hoe is jouw buurt?"""),
        letop("Tel mee: twee vulzinnen, één omschrijving, één droom, één samenvatting en één teruggespeelde bal.")),
]
oef = [
    ("Woorden herkennen", [
        ko(XS, "خليني نفكر | laat me even nadenken\nباختصار | kortom\nبمعنى آخر | met andere woorden\nبغيت نقول | ik bedoel\nنرجعو للموضوع | terug naar het onderwerp"),
        ko(XS, "كانشرح | ik leg uit\nكانوصف | ik beschrijf\nشي حاجة بحال | iets zoals\nهربات عليا الكلمة | het woord ontschiet me\nوصلات الفكرة؟ | is het duidelijk?"),
        lu(XS, "كيفاش غادي نقول…", "Wat doet deze persoon?", ["tijd winnen", "afscheid nemen", "een vraag beantwoorden"], "*Hoe zal ik het zeggen…*"),
        mk(XS, "Je merkt dat je een verkeerde vorm zei. Wat zeg je?", ["بغيت نقول", "على ذكر", "وصلات الفكرة؟"], "*Ik bedoel…*", x="بغيت نقول"),
    ]),
    ("Omschrijven", [
        mk(XS, "«داك الشي اللي كانقطعو بيه الخبز.» Wat is het?", ["موس", "معلقة", "كاس"], "Een mes.", x="داك الشي اللي"),
        mk(XS, "«شي حاجة بحال الطوموبيل، ولكن فيها بزاف د الناس.» Wat is het?", ["طوبيس", "بيسكليت", "طاكسي"], "Een bus.", x="شي حاجة بحال"),
        mk(XS, "«الراجل اللي كايصاوب السنان.»", ["طبيب السنان", "الخباز", "السمسار"], "De tandarts."),
        iv(XS, "داك الشي اللي كانكتبو ___.", "Dat ding waarmee je schrijft.", ["بيه", "فيه", "ليه"], "Waarmee: «بيه».", x="داك الشي اللي"),
        iv(XS, "شي حاجة ___ السروال، ولكن قصيرة.", "Iets zoals een broek, maar kort.", ["بحال", "قد", "على ود"], "Zoals.", x="شي حاجة بحال"),
        lu(XS, "البلاصة اللي كايبيعو فيها الدوا", "Welke plek is dit?", ["de apotheek", "het ziekenhuis", "de supermarkt"], "*waar ze medicijnen verkopen*."),
    ]),
    ("Het gesprek sturen", [
        mk(XS, "Hoe gooi je de bal terug?", ["ونتا، شنو رأيك؟", "باختصار", "بغيت نقول"], "Een vraag.", x="ونتا، شنو رأيك؟"),
        iv(XS, "على ___ الماكلة، واش جعتو؟", "Over eten gesproken, hebben jullie honger?", ["ذكر", "ود", "حساب"], "«على ذكر».", x="على ذكر"),
        od(XS, "Om het kort te houden: we hebben gewonnen.", "بلا ما نطول عليكم، ربحنا.", "Afronden."),
        lu(XS, "نرجعو للموضوع، شكون غادي يخلص؟", "Wat doet deze persoon?", ["terugkomen op het onderwerp", "een nieuw onderwerp beginnen", "het gesprek afsluiten"], "*nrəjʿu l-l-məwḍūʿ*."),
    ]),
    ("Vertalen", [
        an(XS, "هربات عليا الكلمة، ولكن كاتعرف شنو بغيت نقول.", "hərbat ʿliya l-kəlma, walākin katʿrəf šnu bġīt nqūl.", ["{het woord ontschiet me/het woord is me ontschoten/ik ben het woord kwijt/ik kan niet op het woord komen/ik kom niet op het woord}{,/} maar je weet wat ik {bedoel/wil zeggen/wilde zeggen}"], "Letterlijk: *het woord vluchtte van me weg*.", x="هربات عليا الكلمة"),
        an(XS, "بمعنى آخر، ما بغاش يجي.", "b-maʿna ʾāxur, ma bġāš yji.", ["met andere woorden{,/} hij {wilde niet/wil niet/wou niet} komen", "met andere woorden{,/} {wilde/wil/wou} hij niet komen"], "Hetzelfde, duidelijker.", x="بمعنى آخر"),
        na(XS, "Laat me even nadenken. (tegen een man)", "{خليني نفكر/بلاتي نفكر}{ شوية/}", "*xəllīni nfəkkər*.", x="خليني نفكر"),
        na(XS, "En wat vind jij? (tegen een man)", "{ونتا/وانت/و نتا}{،/} {شنو رأيك/شنو بان ليك/شنو كاتقول/آش بان ليك}", "*u nta, šnu raʾyək?*", x="ونتا، شنو رأيك؟"),
        na(XS, "dat ding waarmee je belt", "{داك الشي/داكشي/الحاجة} اللي {كاتعيط/كانعيطو/كاتعيطو} {بيه/بيها}", "*dāk š-ši lli katʿəyyəṭ bīh*.", x="داك الشي اللي"),
    ]),
    ("Zelf spreken", [spreek(XS, "Het echte werk: praat tien minuten in het Darija, met iemand of met jezelf. Kies drie onderwerpen: je werk of school, een herinnering, en een mening. Zet een wekker en stop niet, ook niet bij fouten.",
        """سؤال مزيان! خليني نفكر… كيفاش غادي نقول… الخدمة ديالي فيها الناس بزاف. | suʾāl məzyān! xəllīni nfəkkər… kīfāš ġādi nqūl… l-xədma dyāli fīha n-nās bəzzāf. | Goede vraag! Even denken… hoe zal ik het zeggen… in mijn werk heb ik met veel mensen te maken.
وعلى ذكر الناس، بغيت نعاود ليك واحد الحكاية. | u ʿla dikr n-nās, bġīt nʿāwəd līk wāḥəd l-ḥikāya. | En over mensen gesproken, ik wil je een verhaal vertellen.""",
        ["Ik praatte tien minuten door.", "Ik viel nergens langer dan drie tellen stil.", "Ik omschreef minstens drie woorden.", "Ik herstelde minstens één fout met *bġīt nqūl*.", "Ik gooide minstens drie keer de bal terug."],
        "Neem het op en bewaar het naast je opname uit jaar 1. Luister ze na elkaar. Dat verschil heb jij gemaakt.")]),
]
toets = [
    ko(XS, "على ذكر | over … gesproken\nداك الشي اللي | dat ding waarmee\nبلا ما نطول عليكم | om het kort te houden\nكيفاش غادي نقول | hoe zal ik het zeggen\nباختصار | kortom"),
    mk(XS, "Waarom gebruik je vulzinnetjes?", ["om de beurt te houden terwijl je denkt", "om beleefder te klinken", "om het gesprek te stoppen"], "Geen stilte."),
    mk(XS, "«شي حاجة بحال الما، ولكن بيضة، كاتجي من البقرة.»", ["الحليب", "الزيت", "أتاي"], "Melk.", x="حليب"),
    mk(XS, "«المكان اللي كانصيفطو منو الرسائل والحوالات.»", ["البوسطة", "الكوميسارية", "الجردة"], "Het postkantoor."),
    mk(XS, "Hoe herstel je «هي مشيت»?", ["هي مشيت… بغيت نقول، مشات", "هي مشيت… على ذكر، مشات", "هي مشيت… باختصار، مشات"], "*Ik bedoel*.", x="بغيت نقول"),
    mk(XS, "Hoe rond je een lang antwoord af?", ["باختصار…", "خليني نفكر…", "هربات عليا الكلمة…"], "Kortom.", x="باختصار"),
    lu(XS, "سؤال مزيان! خليني نفكر", "Weet deze persoon het antwoord al?", ["nog niet", "ja", "hij wil niet antwoorden"], "Tijd winnen."),
    lu(XS, "وصلات الفكرة ولا نشرح كتر؟", "Wat vraagt deze persoon?", ["of het duidelijk is", "of je het eens bent", "of je klaar bent"], "*wəṣlat l-fikra?*"),
    iv(XS, "هادا هو اللي كانسدو ___ الباب.", "Dit is waarmee je de deur op slot doet.", ["بيه", "فيه", "عليه"], "Waarmee.", x="ساروت"),
    iv(XS, "نرجعو ___، فين وصلنا؟", "Terug naar het onderwerp, waar waren we?", ["للموضوع", "للكلمة", "للفكرة"], "Het onderwerp.", x="نرجعو للموضوع"),
    od(XS, "Ik kan het woord niet vinden, maar ik zal het je uitleggen.", "ما لقيتش الكلمة، ولكن غادي نشرح ليك.", "Omschrijven dus."),
    an(XS, "الحاجة اللي كاتعجبني كتر ف الدارجة هي الأمثال.", "l-ḥāja lli katʿjəbni ktər f d-dārija hiya l-ʾamtāl.", ["wat ik het {leukst/mooist/leukste/mooiste} vind aan {/het }Darija{,/} {is/zijn/dat zijn} {de /}spreekwoorden", "wat me het meest bevalt aan {/het }Darija{,/} {is/zijn/dat zijn} {de /}spreekwoorden"], "Bijzin + «هي»."),
    na(XS, "Is het duidelijk?", "{وصلات الفكرة/واضح/فهمتي/واش واضح}", "*wəṣlat l-fikra?*", x="وصلات الفكرة؟"),
]
les(2, 8, "L94", "Examentraining spreken", "Tien minuten blijven praten", ["tijd winnen zonder stil te vallen.", "een woord omschrijven dat ik niet ken.", "een gesprek van tien minuten sturen en afronden."], wd, gr, oef, toets)

# ───────────────────────────── L95 ─────────────────────────────
wd = woorden(2, 8, "L95", """
فقرة | fəqra | alinea | zelfstandig naamwoord
جملة | jumla | zin | zelfstandig naamwoord
سطر | sṭər | regel | zelfstandig naamwoord
بداية | bidāya | begin | zelfstandig naamwoord
مسودة | muswədda | kladversie | zelfstandig naamwoord
كانراجع | kanrājəʿ | ik kijk na, ik herhaal | werkwoord
كانصحح | kanṣəḥḥəḥ | ik verbeter | werkwoord
أولا | ʾuwwalan | ten eerste | bijwoord
ثانيا | tāniyan | ten tweede | bijwoord | | تانيا
وف اللخر | u f l-lxər | en tot slot | uitdrukking
بالإضافة ل | b l-ʾiḍāfa l | behalve, naast | uitdrukking
عزيزي | ʿzīzi | beste (in een brief) | aanspreking | Vrouw: «عزيزتي».
تحياتي | taḥiyyāti | groeten | uitdrukking
وصف | wəṣf | beschrijving | zelfstandig naamwoord
رد | rədd | antwoord, reactie | zelfstandig naamwoord
""")
gr = [
    gram("Lezen: eerst de kaart, dan de weg",
        tabel(["Stap", "Vraag", "Hoe?"], [
            ["1", "شنو هادشي؟|šnu hādši?", "bericht, advertentie, verhaal?"], ["2", "شكون وعلاش؟|škūn u ʿlāš?", "eerste en laatste zin lezen"], ["3", "شنو السؤال؟|šnu s-suʾāl?", "eerst de vraag, dan pas zoeken"]], [1]),
        waarom("Darija heeft geen vaste spelling. Lees dus met je **oren**: zeg het woord zachtjes en je herkent het, ook als het anders geschreven is dan in deze cursus. *Kan9ra*, كنقرا en كانقرا klinken alle drie hetzelfde.")),
    gram("Schrijven: een skelet voor elk bericht",
        vb("""السلام عليكم أ سي حسن. أنا الجار ديالكم من الطابق التاني. | s-salāmu ʿlīkum a si Ḥasan. āna j-jār dyālkum mən ṭ-ṭābəq t-tāni. | Goedendag meneer Hassan. Ik ben uw buurman van de tweede verdieping.
كانكتب ليكم على ود الصداع اللي كاين بالليل. | kanktəb līkum ʿla wədd ṣ-ṣdāʿ lli kāyn b l-līl. | Ik schrijf u vanwege het lawaai 's nachts.
واش ممكن تنقصو من الصوت من بعد الحداش؟ | wāš mumkin tnəqṣu mən ṣ-ṣūt mən bəʿd l-ḥḍāš? | Zou het geluid na elf uur wat zachter kunnen?
شكرا على التفهم ديالكم. تحياتي. | šukran ʿla t-tafahhum dyālkum. taḥiyyāti. | Bedankt voor uw begrip. Groeten."""),
        tekst("**Wie ben ik – waarom schrijf ik – wat vraag ik – dank en groet.** Vier zinnen, vier taken."),
        waarom("Een lezer wil binnen twee zinnen weten wat je van hem wilt. Met dit skelet kun je elk bericht aan: een klacht, een uitnodiging, een sollicitatie. Alleen de aanspreking en de toon veranderen.")),
    gram("Zinnen aan elkaar knopen",
        tabel(["Functie", "Darija", "Nederlands"], [
            ["volgorde", "أولا، ثانيا، وف اللخر|ʾuwwalan, tāniyan, u f l-lxər", "ten eerste, ten tweede, tot slot"], ["erbij", "بالإضافة لهادشي|b l-ʾiḍāfa l-hādši", "daarnaast"], ["maar", "ولكن، واخا هاكداك|walākin, wāxxa hākdāk", "maar, toch"], ["dus", "داكشي علاش|dākši ʿlāš", "daarom"], ["slot", "باختصار|b-xtiṣār", "kortom"]], [1]),
        waarom("Losse zinnen zijn stenen, verbindingswoorden zijn het cement. Een lezer die ze ziet, weet vooraf wat er komt: *ten eerste* belooft een *ten tweede*. Drie goede knopen maken van een lijstje een tekst.")),
    gram("Leestekst: een berichtenreeks",
        vb("""عزيزتي نادية، هادي عام ما تلاقينا وتوحشتك بزاف. | ʿzīzti Nadya, hādi ʿām ma tlāqīna u twəḥḥəštək bəzzāf. | Lieve Nadia, we hebben elkaar al een jaar niet gezien en ik mis je erg.
أولا، عندي خبار زوين: قبلوني ف الخدمة اللي هضرت ليك عليها! | ʾuwwalan, ʿəndi xbār zwīn: qəbluni f l-xədma lli hḍərt līk ʿlīha! | Ten eerste heb ik goed nieuws: ik ben aangenomen voor de baan waar ik je over vertelde!
ثانيا، غادي نتحول لطنجة ف شتنبر. يعني غادي نكونو قراب! | tāniyan, ġādi ntḥəwwəl l-Ṭanja f šutanbir. yəʿni ġādi nkūnu qrāb! | Ten tweede verhuis ik in september naar Tanger. Dan wonen we dicht bij elkaar!
كون غير كنتي معايا باش نحتافلو. | kūn ġīr kunti mʿāya bāš nḥtāflu. | Was je maar hier om het te vieren.
وف اللخر، سؤال: واش كاتعرفي شي برطمة للكرا؟ تحياتي للواليدين. | u f l-lxər, suʾāl: wāš katʿərfi ši bərṭma l-l-kra? taḥiyyāti l-l-wālidīn. | En tot slot een vraag: weet jij een appartement te huur? Groeten aan je ouders."""),
        letop("Zoek per zin het verbindingswoord en de tijd. Schrijf daarna Nadia's antwoord: feliciteren, reageren op de verhuizing, helpen met de woning.")),
]
oef = [
    ("Woorden herkennen", [
        ko(XW, "فقرة | alinea\nجملة | zin\nسطر | regel\nبداية | begin\nمسودة | kladversie"),
        ko(XW, "أولا | ten eerste\nثانيا | ten tweede\nوف اللخر | en tot slot\nتحياتي | groeten\nعزيزي | beste (in een brief)"),
        mk(XW, "Waar zet je «تحياتي»?", ["aan het eind", "aan het begin", "in het midden"], "Groeten.", x="تحياتي"),
        lu(XW, "كتب المسودة اللولة وصححها من بعد", "Wat is het advies?", ["eerst een klad schrijven, dan verbeteren", "meteen in het net schrijven", "eerst verbeteren, dan schrijven"], "*l-muswədda*."),
    ]),
    ("Het bericht aan Nadia", [
        mk(XW, "Hoelang hebben ze elkaar niet gezien?", ["een jaar", "sinds september", "een maand"], "*hādi ʿām ma tlāqīna*."),
        mk(XW, "Waarom gaan ze dicht bij elkaar wonen?", ["De schrijver verhuist naar Tanger.", "Nadia verhuist naar Tanger.", "Ze gaan samenwonen."], "*ġādi ntḥəwwəl l-Ṭanja*."),
        mk(XW, "Is Nadia bij de schrijver?", ["nee", "ja", "morgen"], "«كون غير كنتي»: was je maar."),
        mk(XW, "Welke hulp vraagt de schrijver?", ["een woning vinden", "een baan vinden", "helpen verhuizen"], "*ši bərṭma l-l-kra*."),
        iv(XW, "نادية: مبروك عليك الخدمة! ___ عندي ليك خبار حتى أنا.", "Nadia: gefeliciteerd met je baan! Daarnaast heb ik ook nieuws voor je.", ["بالإضافة لهادشي", "على ود هادشي", "بلا هادشي"], "Erbij.", x="بالإضافة ل"),
        iv(XW, "نادية: كانعرف واحد البرطمة، ___ الكرا غالي شوية.", "Nadia: ik weet een appartement, maar de huur is wat hoog.", ["ولكن", "حيت", "باش"], "Tegenstelling.", x="ولكن"),
    ]),
    ("Zinnen verbinden", [
        od(XW, "Ten eerste is het te ver, ten tweede heb ik geen tijd.", "أولا بعيد بزاف، ثانيا ما عنديش الوقت.", "Twee argumenten."),
        od(XW, "Ik schrijf u vanwege de advertentie die ik zag.", "كانكتب ليكم على ود الإعلان اللي شفت.", "Reden + bijzin."),
        mk(XW, "Welke zin past het best in een klacht aan de gemeente?", ["كانكتب ليكم على ود الضو اللي خاسر ف الزنقة", "سلام، الضو ما خدامش، صاوبوه!", "ولاه تا الضو خاسر أ عشيري"], "Netjes en duidelijk."),
    ]),
    ("Vertalen", [
        an(XW, "راجع الرسالة قبل ما تصيفطها.", "rājəʿ r-risāla qbəl ma tṣīfəṭha.", ["{kijk de brief na/lees de brief na/lees de brief nog eens door/controleer de brief} voordat je {hem/die} {verstuurt/stuurt/opstuurt}"], "«قبل ما» + kaal.", x="كانراجع"),
        an(XW, "الجملة قصيرة، ولكن الفكرة واضحة.", "l-jumla qṣīra, walākin l-fikra wāḍḥa.", ["de zin is kort{,/} maar {het idee/de gedachte/de boodschap} is {duidelijk/helder}"], "Zo schrijf je goed.", x="جملة"),
        na(XW, "Groeten aan je ouders.", "{تحياتي/سلامي} {للواليدين/لواليديك}", "*taḥiyyāti l-l-wālidīn*.", x="تحياتي"),
        na(XW, "Bedankt voor uw antwoord.", "شكرا على {الرد/الجواب} {ديالكم/ديالك}", "*šukran ʿla r-rədd dyālkum*.", x="رد"),
        na(XW, "Ik schrijf je omdat ik je mis. (aan een vrouw)", "{/أنا }كانكتب ليك حيت توحشتك", "*kanktəb līk ḥīt twəḥḥəštək*.", x="توحشتك"),
    ]),
    ("Zelf spreken", [spreek(XW, "Schrijf op papier een bericht van tien zinnen: een antwoord aan Nadia of een nette brief aan je buurman. Gebruik het skelet en vijf verbindingswoorden. Kijk het na en lees het daarna hardop voor.",
        """ألف مبروك على الخدمة! فرحت ليك بزاف. | ʾalf məbrūk ʿla l-xədma! frəḥt līk bəzzāf. | Van harte gefeliciteerd met je baan! Ik ben heel blij voor je.
على ذكر البرطمة، خالتي عندها وحدة خاوية. نهضر معاها ونرد عليك. | ʿla dikr l-bərṭma, xālti ʿəndha wəḥda xāwya. nhḍər mʿāha u nrədd ʿlīk. | Over het appartement gesproken, mijn tante heeft er een leeg staan. Ik praat met haar en laat het je weten.""",
        ["Mijn tekst had tien zinnen en een duidelijk skelet.", "Ik gebruikte vijf verbindingswoorden.", "De toon paste bij de lezer.", "Ik keek na: persoon, tijd en *ma … š*.", "Ik las hem vloeiend voor."],
        "Stuur je bericht echt naar iemand. Een antwoord is de beste nakijkpen.")]),
]
toets = [
    ko(XW, "كانراجع | ik kijk na\nكانصحح | ik verbeter\nبالإضافة ل | behalve, naast\nوصف | beschrijving\nرد | antwoord, reactie"),
    mk(XW, "Wat lees je eerst bij een examentekst?", ["de vraag", "elk woord apart", "de laatste alinea"], "Dan weet je wat je zoekt."),
    mk(XW, "«كنمشي» en «كانمشي»: wat is het verschil?", ["alleen de spelling", "de tijd", "de persoon"], "Geen vaste spelling."),
    mk(XW, "In welke volgorde staat een net bericht?", ["wie, waarom, vraag, dank en groet", "vraag, groet, wie, waarom", "dank, waarom, wie, vraag"], "Het skelet."),
    mk(XW, "Welk woord belooft dat er nog een punt komt?", ["أولا", "باختصار", "تحياتي"], "*Ten eerste*.", x="أولا"),
    mk(XW, "Wat vraagt deze persoon?", ["of de fiets nog te koop is", "of de fiets gemaakt is", "wat de fiets kostte"], "*māzāl kāyna l-l-bīʿ*.", ar="السلام، شفت الإعلان ديالك على البيسكليت. واش مازال كاينة للبيع؟"),
    mk(XW, "Wat is er veranderd?", ["de dag van de afspraak", "de plaats van de afspraak", "niets"], "*nbəddlu l-xmīs b j-jəmʿa*.", ar="سمحي ليا، واش ممكن نبدلو الخميس بالجمعة؟ نفس البلاصة ونفس الوقت."),
    lu(XW, "الفقرة اللولة فيها الوصف ديال الدار", "Waar gaat de eerste alinea over?", ["hoe het huis eruitziet", "wie er in het huis woont", "wat het huis kost"], "*l-wəṣf*: de beschrijving."),
    iv(XW, "الجو كان خايب، ___ خرجنا.", "Het weer was slecht en toch gingen we naar buiten.", ["واخا هاكداك", "داكشي علاش", "أولا"], "Toch.", x="واخا هاكداك"),
    iv(XW, "___ سي أحمد، شكرا على الرسالة ديالك.", "Beste meneer Ahmed, bedankt voor uw brief.", ["عزيزي", "تحياتي", "ثانيا"], "Aanhef.", x="عزيزي"),
    od(XW, "Tot slot wil ik u bedanken voor uw tijd.", "وف اللخر، بغيت نشكركم على وقتكم.", "Afsluiten."),
    an(XW, "كتبت ليه تلاتة د الرسائل وما جاني حتى رد.", "ktəbt līh tlāta d r-rasāʾil u ma jāni ḥtta rədd.", ["ik {schreef hem drie brieven/heb hem drie brieven geschreven/schreef hem drie berichten} en {kreeg/heb} geen {enkel antwoord/antwoord/enkele reactie/reactie}{/ gekregen}"], "«حتى» + naamwoord: geen enkel.", x="رد"),
    na(XW, "Ten eerste, ik ben blij.", "أولا{،/} {/أنا }{فرحان/فرحانة}", "*ʾuwwalan, āna fərḥān(a)*.", x="أولا"),
]
les(2, 8, "L95", "Examentraining lezen en schrijven", "Een berichtenreeks lezen en beantwoorden", ["een tekst lezen met een vraag in mijn hoofd.", "een bericht schrijven volgens een vast skelet.", "zinnen verbinden tot een echte tekst."], wd, gr, oef, toets)

# ───────────────────────────── L96 ─────────────────────────────
wd = woorden(2, 8, "L96", """
مشوار | mušwār | reis, weg (die je aflegde) | zelfstandig naamwoord
تقدمت | tqəddəmt | ik ging vooruit | werkwoord
صبرت | ṣbərt | ik hield vol, ik had geduld | werkwoord
كانوعد | kanwʿəd | ik beloof | werkwoord
النجاح | n-najāḥ | het succes, het slagen | zelfstandig naamwoord
بالتوفيق | b t-tawfīq | veel succes | uitdrukking
القدام | l-qəddām | vooruit, de toekomst in | bijwoord | «سير القدام!»: ga zo door!
ما توقفش | ma tuqəfš | stop niet | uitdrukking
نبقاو على اتصال | nbqāw ʿla ttiṣāl | laten we contact houden | uitdrukking
ما تنسانيش | ma tənsānīš | vergeet me niet | uitdrukking
عمرني ما غادي ننسا | ʿəmmərni ma ġādi nənsa | ik zal nooit vergeten | uitdrukking
من نهار بديت | mən nhār bdīt | sinds de dag dat ik begon | uitdrukking
الله يسهل | ḷḷāh ysəhhəl | moge het je makkelijk gaan | uitdrukking
كانستاهلها | kanstāhəlha | ik heb het verdiend | werkwoord
كلمة ف القلب | kəlma f l-qəlb | een woord uit het hart | uitdrukking
""")
gr = [
    gram("Terugkijken: van toen naar nu",
        vb("""من نهار بديت حتى لدابا، تقدمت بزاف. | mən nhār bdīt ḥtta l-dāba, tqəddəmt bəzzāf. | Sinds de dag dat ik begon ben ik erg vooruitgegaan.
ف الأول ما كنتش كانفهم والو، ودابا كانضحك على النكت. | f l-ʾuwwəl ma kuntš kanfhəm wālu, u dāba kanḍḥək ʿla n-nukat. | In het begin begreep ik niets, en nu lach ik om de moppen."""),
        tabel(["Toen", "Nu"], [
            ["ما كنتش كانعرف نقرا|ma kuntš kanʿrəf nəqra", "وليت كانقرا الميساجات|wəllīt kanqra l-mīsājāt"], ["كنت كانخاف نهضر|kunt kanxāf nəhḍər", "ما بقيتش كانخاف|ma bqītš kanxāf"], ["كنت كانترجم كل كلمة|kunt kantərjəm kul kəlma", "كانفكر بالدارجة|kanfəkkər b d-dārija"]], [0, 1]),
        waarom("Vooruitgang voel je niet, want je loopt zelf mee. Je ziet hem pas als je **twee momenten naast elkaar** legt. Precies daarvoor heb je *kunt kan-*, *wəllīt kan-* en *ma bqītš* geleerd.")),
    gram("Vooruitkijken: plannen, dromen en beloftes",
        tabel(["Hoe zeker?", "Darija", "Nederlands"], [
            ["belofte", "كانوعدك بلي غادي…|kanwəʿdək bəlli ġādi…", "ik beloof je dat ik zal…"], ["plan", "ناوي نتعلم…|nāwi nətʿəlləm…", "ik ben van plan … te leren"], ["voorwaarde", "إلا لقيت الوقت…|īla lqīt l-wəqt…", "als ik tijd vind…"], ["droom", "كون كان عليا…|kūn kān ʿliya…", "als het aan mij lag…"]], [1]),
        waarom("Vier graden van zekerheid, vier vormen. Kies voor je eigen leerplan de bovenste twee. *Als ik tijd vind* is in elke taal de beleefde vorm van *nee*.")),
    gram("Hoe ga je verder na deze cursus?",
        tabel(["Wat?", "Hoe vaak?", "Waarom?"], [
            ["flashcards herhalen", "elke dag vijf minuten", "anders zakken ze weg"], ["een spraakbericht sturen", "twee keer per week", "praten leer je door te praten"], ["een serie of podcast", "elke week een aflevering", "snelheid en streektaal"], ["op bezoek of op reis", "zo vaak het kan", "daar deed je het voor"]], []),
        waarom("Vanaf B1 is een taal geen schoolvak meer, maar een plek waar je komt. Je hoeft geen lessen meer af te maken; je moet alleen **blijven komen**. Een taal die je elke week gebruikt, raak je niet kwijt.")),
    gram("Afscheid van de klas",
        vb("""هادا آخر درس. كيفاش كاتحسو براسكم؟ | hāda ʾāxir dərs. kīfāš katḥəssu b-rāskum? | Dit is de laatste les. Hoe voelen jullie je?
فرحانة وحزينة ف نفس الوقت. هادي عامين وحنا مجموعين! | fərḥāna u ḥzīna f nəfs l-wəqt. hādi ʿāmayn u ḥna məjmūʿīn! | Blij en verdrietig tegelijk. We zijn al twee jaar samen!
كون قلتو ليا هادشي ف الأول، ما كنتش غادي نتيق. | kūn qəltu liya hādši f l-ʾuwwəl, ma kuntš ġādi ntīq. | Als jullie me dat in het begin hadden gezegd, had ik het niet geloofd.
كانوعدكم بلي غادي نهضر مع نسابي بلا ترجمة! | kanwəʿdkum bəlli ġādi nəhḍər mʿa nsābi bla tərjama! | Ik beloof jullie dat ik zonder vertaling met mijn schoonfamilie ga praten!
شكرا أ أستاذة. عمرني ما غادي ننسا الصبر ديالك. | šukran a ʾustāda. ʿəmmərni ma ġādi nənsa ṣ-ṣbər dyālək. | Bedankt, juf. Ik zal uw geduld nooit vergeten.
الله يسهل عليكم. وما تنساوش: نقطة بنقطة كايحمل الواد! | ḷḷāh ysəhhəl ʿlīkum. u ma tənsāwš: nuqṭa b-nuqṭa kayḥməl l-wād! | Moge het jullie goed gaan. En vergeet niet: vele kleintjes maken een grote!"""),
        letop("Lees dit gesprek één keer zonder naar het Nederlands te kijken. Lukt dat? Dan heb je je antwoord op de vraag of het gelukt is.")),
]
oef = [
    ("Woorden herkennen", [
        ko(TB, "مشوار | reis, weg\nتقدمت | ik ging vooruit\nصبرت | ik hield vol\nكانوعد | ik beloof\nديپلوم | diploma"),
        ko(TB, "بالتوفيق | veel succes\nما توقفش | stop niet\nنبقاو على اتصال | laten we contact houden\nما تنسانيش | vergeet me niet\nكانستاهلها | ik heb het verdiend"),
        lu(TB, "سير القدام، ما توقفش!", "Wat zegt deze persoon?", ["Ga zo door!", "Stop hier!", "Kom terug!"], "*l-qəddām*: vooruit."),
        mk(TB, "Je vriend heeft morgen examen. Wat zeg je?", ["بالتوفيق", "البركة ف راسك", "بصحة الحمام"], "Veel succes.", x="بالتوفيق"),
    ]),
    ("Toen en nu", [
        iv(TB, "ف الأول ___ كانخاف نهضر.", "In het begin was ik bang om te praten.", ["كنت", "وليت", "بقيت"], "Vroeger: *kunt kan-*.", x="كنت"),
        iv(TB, "دابا ما ___ كانترجم كل كلمة.", "Nu vertaal ik niet meer elk woord.", ["بقيتش", "كنتش", "بديتش"], "Niet meer.", x="كلمة"),
        iv(TB, "هادي عامين ___ كانتعلم الدارجة.", "Ik leer al twee jaar Darija.", ["وأنا", "باش", "ملي"], "Al: «وأنا» + heden.", x="مشوار"),
        iv(TB, "كانوعدك ___ غادي نكتب ليك.", "Ik beloof je dat ik je zal schrijven.", ["بلي", "إلا", "حيت"], "«بلي»: dat.", x="كانوعد"),
        mk(TB, "Welke zin is een plan, geen droom?", ["ناوي نسافر للمغرب ف الصيف", "كون كان عليا، كون سافرت", "كون غير سافرت"], "«ناوي»: van plan."),
        lu(TB, "صبرت وخدمت، وف اللخر خديت الديپلوم", "Wat is er gelukt?", ["het diploma halen", "een baan vinden", "een huis kopen"], "*xdīt d-diplum*."),
    ]),
    ("Zinnen bouwen", [
        od(TB, "Sinds de dag dat ik begon, is alles veranderd.", "من نهار بديت، تبدل كلشي.", "«من نهار».", ["من نهار بديت، كلشي تبدل.", "تبدل كلشي من نهار بديت،", "كلشي تبدل من نهار بديت،"]),
        od(TB, "Laten we contact houden, vergeet me niet!", "نبقاو على اتصال، ما تنسانيش!", "Afscheid.", ["ما تنسانيش! نبقاو على اتصال،"]),
        lu(TB, "كون ما كنتيش نتا، كون حبست من شحال هادي", "Wat zegt deze persoon?", ["Dankzij jou ben ik niet gestopt.", "Door jou ben ik gestopt.", "Ik ben al lang gestopt."], "«كون ما كنتيش»: als jij er niet was."),
    ]),
    ("Vertalen", [
        an(TB, "المشوار كان طويل، ولكن كان كايستاهل.", "l-mušwār kān ṭwīl, walākin kān kaystāhəl.", ["{de weg/de reis/het traject} was lang{,/} maar {het was/hij was/was} {de moeite waard/het waard/de moeite wel waard}"], "En of.", x="مشوار"),
        an(TB, "عمرني ما غادي ننسا الناس اللي عاونوني.", "ʿəmmərni ma ġādi nənsa n-nās lli ʿāwnuni.", ["ik {zal/ga} de mensen {die me hielpen/die me geholpen hebben/die me hebben geholpen} nooit vergeten", "ik {zal/ga} nooit de mensen vergeten {die me hielpen/die me geholpen hebben/die me hebben geholpen}"], "Bijzin met «اللي».", x="عمرني ما غادي ننسا"),
        na(TB, "Ik leer al twee jaar Darija.", "هادي عامين {وأنا/وانا} كانتعلم الدارجة", "*hādi ʿāmayn u āna kantʿəlləm d-dārija*."),
        na(TB, "Veel succes!", "{بالتوفيق/الله يوفق/الله يسهل}", "*b t-tawfīq*.", x="بالتوفيق"),
        na(TB, "Ik ben erg vooruitgegaan.", "{/أنا }تقدمت بزاف", "*tqəddəmt bəzzāf*.", x="تقدمت"),
    ]),
    ("Zelf spreken", [spreek(TB, "Je afscheidstoespraak. Vertel hardop in vijf minuten: hoe je begon, wat moeilijk was, een grappige fout, wie je bedankt, wat je nu kunt, en wat je belooft. Sluit af met een spreekwoord.",
        """من نهار بديت، تبدلات فيا بزاف د الحوايج. ف الأول كنت كانقول دجاج وأنا بغيت دجاجة! | mən nhār bdīt, tbəddlat fiya bəzzāf d l-ḥwāyəj. f l-ʾuwwəl kunt kanqūl djāj u āna bġīt djāja! | Sinds ik begon is er veel aan me veranderd. In het begin zei ik 'kippen' als ik één kip wilde!
كانوعد راسي نهضر الدارجة كل سيمانة. نقطة بنقطة كايحمل الواد. | kanwʿəd rāsi nəhḍər d-dārija kul sīmāna. nuqṭa b-nuqṭa kayḥməl l-wād. | Ik beloof mezelf elke week Darija te praten. Vele kleintjes maken een grote.""",
        ["Ik vergeleek toen en nu met minstens vier zinnen.", "Ik gebruikte *hādi … u āna …*.", "Ik bedankte iemand met een warme zin.", "Ik deed een concrete belofte.", "Ik eindigde met een spreekwoord."],
        "Je bent begonnen met «السلام عليكم» en je eindigt met een toespraak. «تبارك الله عليك»!")]),
]
toets = [
    ko(TB, "القدام | vooruit\nمن نهار بديت | sinds de dag dat ik begon\nالله يسهل | moge het je makkelijk gaan\nكلمة ف القلب | een woord uit het hart\nعمرني ما غادي ننسا | ik zal nooit vergeten"),
    mk(TB, "Welke zin laat zien dat iets nieuw is in je leven?", ["وليت كانفكر بالدارجة", "كنت كانفكر بالهولندية", "ما بقيتش كانفكر"], "«وليت»: ik ben gaan.", x="تقدمت"),
    mk(TB, "Wat is de sterkste toezegging?", ["كانوعدك بلي غادي نجي", "إلا لقيت الوقت، نجي", "كون كان عليا، كون جيت"], "Een belofte.", x="كانوعد"),
    mk(TB, "Iemand krijgt zijn diploma na jaren werk. Wat zeg je?", ["مبروك، كاتستاهلها!", "خسارة!", "حاشاك!"], "Je hebt het verdiend.", x="كانستاهلها"),
    mk(TB, "Wat doe je om je Darija niet te verliezen?", ["blijven gebruiken, elke week", "alle lessen opnieuw maken", "een jaar pauze nemen"], "Blijven komen."),
    lu(TB, "هادا ماشي بسلامة، هادا نتلاقاو من بعد", "Wat bedoelt deze persoon?", ["Dit is geen afscheid voor altijd.", "Ik ga nu weg en kom niet terug.", "We zien elkaar vandaag nog."], "*ntlāqāw mən bəʿd*."),
    lu(TB, "ناوية نبدا نخدم ف المغرب العام الجاي", "Wat is haar plan?", ["volgend jaar in Marokko gaan werken", "volgend jaar op vakantie naar Marokko", "stoppen met werken in Marokko"], "*nāwya nəbda nəxdəm*."),
    iv(TB, "كون ما صبرتش، ___ ما خديتش الديپلوم.", "Als ik niet had volgehouden, had ik het diploma niet gehaald.", ["كون", "إلا", "باش"], "Twee keer «كون».", x="صبرت"),
    iv(TB, "كنت كانخاف من الأغلاط، ودابا ___ عليهم.", "Ik was bang voor fouten, en nu lach ik erom.", ["كانضحك", "ضحكت", "نضحك"], "Nu: heden.", x="كانضحك"),
    vv(TB, "Zeg \"ik ben niet meer bang\" voor deze personen:", [("ik", "ما بقيتش كانخاف", "ma bqītš kanxāf"), ("zij (één vrouw)", "ما بقاتش كاتخاف", "ma bqātš katxāf"), ("wij", "ما بقيناش كانخافو", "ma bqīnāš kanxāfu")], "Beide werkwoorden dezelfde persoon."),
    od(TB, "Ik beloof jullie dat ik niet zal stoppen.", "كانوعدكم بلي ما غاديش نحبس.", "«بلي» + ontkenning."),
    an(TB, "شكرا على كلشي، الله يسهل عليك.", "šukran ʿla kulši, ḷḷāh ysəhhəl ʿlīk.", ["{bedankt/dank je/dank je wel/dank u} voor alles{,/} {moge het je goed gaan/moge God het je makkelijk maken/moge het je makkelijk gaan/het ga je goed/veel succes}"], "Een warm afscheid.", x="الله يسهل"),
    na(TB, "Laten we contact houden.", "{نبقاو على اتصال/خلينا على اتصال/نبقاو ف الاتصال}", "*nbqāw ʿla ttiṣāl*.", x="نبقاو على اتصال"),
]
les(2, 8, "L96", "Afscheid en vooruitblik", "Van je eerste groet naar een toespraak", ["terugkijken op twee jaar leren.", "plannen maken en iets beloven.", "warm afscheid nemen."], wd, gr, oef, toets)

# ───────────────────────────── H24 ─────────────────────────────
gr = [
    gram("Overzicht: het hele werkwoord op één bladzijde",
        tabel(["Vorm", "Voorbeeld", "Wanneer?"], [
            ["heden", "كانمشي|kanmši", "nu of gewoonte"], ["verleden", "مشيت|mšīt", "klaar"], ["kaal", "نمشي|nəmši", "nog niet: na bāš, xəṣṣ, bġa"], ["toekomst", "غادي نمشي|ġādi nəmši", "straks"], ["gewoonte toen", "كنت كانمشي|kunt kanmši", "vroeger steeds"], ["zou", "كنت غادي نمشي|kunt ġādi nəmši", "bijna, maar niet"], ["opdracht", "سير!|sīr!", "doe het"], ["deelwoord", "ماشي|māši", "onderweg, toestand"]], [1]),
        waarom("Acht vormen, maar eigenlijk maar **twee stammen** en een paar losse blokjes: *ka-, ġādi, kān, bāš*. Wie de twee stammen kent, kan de rest bouwen. Dat is het hele geheim van het Darija-werkwoord.")),
    gram("Overzicht: de weg door een gesprek",
        tabel(["Fase", "Bouwstenen"], [
            ["openen", "السلام، لاباس؟ كي داير؟|s-salām, lābās? ki dāyər?"], ["vertellen", "كنت… وفجأة… ومن بعد…|kunt… u fəjʾa… u mən bəʿd…"], ["mening", "ف نظري… حيت…|f naḍari… ḥīt…"], ["tegenspreken", "عندك الحق، ولكن…|ʿəndək l-ḥəqq, walākin…"], ["tijd winnen", "كيفاش غادي نقول…|kīfāš ġādi nqūl…"], ["afsluiten", "يالاه، تهلا ف راسك!|yaḷḷāh, thəlla f rāsək!"]], [1]),
        waarom("Een gesprek is een wandeling met zes bordjes. Weet je bij welk bordje je bent, dan weet je ook welke zinnen er klaarliggen. Je hoeft nooit alles tegelijk te kunnen.")),
    gram("Een volledig gesprek",
        vb("""هادي عامين باش تلاقينا أول مرة ف هاد القهوة. عاقل؟ | hādi ʿāmayn bāš tlāqīna ʾuwwəl mərra f had l-qəhwa. ʿāqəl? | Twee jaar geleden ontmoetten we elkaar voor het eerst in dit café. Weet je nog?
عاقل! كنتي كاتقول غير السلام عليكم وشكرا. | ʿāqəl! kunti katqūl ġīr s-salāmu ʿlīkum u šukran. | Ja! Je kon alleen 'goedendag' en 'bedankt' zeggen.
والسرباي جاب ليا أتاي وأنا بغيت الما! | u s-sərbāy jāb liya ʾatāy u āna bġīt l-ma! | En de ober bracht me thee terwijl ik water wilde!
ودابا كاتخاصم معاه على الكورة. راك تقدمتي! | u dāba katxāṣəm mʿāh ʿla l-kūra. rāk tqəddəmti! | En nu maak je ruzie met hem over voetbal. Je bent echt vooruitgegaan!
كون ما كنتيش نتا، كون حبست من الشهر اللول. | kūn ma kuntīš nta, kūn ḥbəst mən š-šhər l-luwwəl. | Zonder jou was ik na de eerste maand gestopt.
إيوا، يد وحدة ما كاتصفقش. وشكون غادي يخلص اليوم؟ | īwa, yədd wəḥda ma katṣəffəqš. u škūn ġādi yxəlləṣ l-yūm? | Tja, samen sta je sterk. En wie betaalt er vandaag?"""),
        letop("Alle tijden van het overzicht zitten erin. Speel het na met je eigen herinnering aan je eerste Darija-woord.")),
]
oef = [
    ("Twee jaar woorden", [
        ko(V, "جردة | tuin\nخطوبة | verloving\nمخالفة | boete\nوصفة | recept\nلهجة | dialect, accent"),
        ko(V, "كانوفر | ik spaar\nكانقترح | ik stel voor\nكانراجع | ik kijk na\nكانولف | ik wen\nكانوعد | ik beloof"),
        lu(XL, "كنت غادي نقولها ليك، ولكن نسيت", "Heeft deze persoon het verteld?", ["nee", "ja", "gedeeltelijk"], "*Kunt ġādi*: ik zou."),
        mk(GR, "Je hoort dat iemand gisteren vader is geworden. Wat zeg je?", ["مبروك ما زاد عندكم", "البركة ف راسك", "بالتوفيق"], "Gefeliciteerd met de geboorte.", x="مبروك ما زاد عندكم"),
    ]),
    ("Alle vormen door elkaar", [
        iv(VR, "ملي كنا صغار، كنا ___ برا حتى المغرب.", "Toen we klein waren, speelden we buiten tot zonsondergang.", ["كانلعبو", "لعبنا", "نلعبو"], "Gewoonte van toen.", x="كنا"),
        iv(KA, "جبت ليك هادشي باش ___.", "Ik heb dit voor je meegebracht zodat je het proeft.", ["تدوق", "دقتي", "كاتدوق"], "«باش» + kaal.", x="باش"),
        iv(LY, "الخبز ___ كامل ف نص ساعة.", "Het brood werd in een half uur helemaal verkocht.", ["تباع", "باع", "يبيع"], "Geen dader: *t-*.", x="تكتب"),
        iv(BI, "هادي هي الدار اللي كبرت ___.", "Dit is het huis waarin ik ben opgegroeid.", ["فيها", "بيها", "ليها"], "Waarin.", x="اللي"),
        mk(DV, "Zij zegt: «أنا عيانة». Wat vertel je door?", ["قالت بلي عيانة", "قالت بلي أنا عيانة", "قالت باش تعيا"], "«بلي» + zij.", x="قال بلي"),
    ]),
    ("Zinnen bouwen", [
        od(ZO, "Als ik meer tijd had, zou ik elke dag lezen.", "كون كان عندي الوقت كتر، كون قريت كل نهار.", "Droom: twee keer «كون».", ["كون قريت كل نهار. كون كان عندي الوقت كتر،"]),
        od(NA_, "Deze taal, die heb ik van mijn oma geleerd.", "هاد اللغة، تعلمتها من جداتي.", "Voorop + *-ha*."),
        lu(XL, "ما رجعنا حتى نقيناها كاملة", "Wat deden ze voordat ze teruggingen?", ["alles schoonmaken", "alles opeten", "alles verkopen"], "«ما … حتى»: pas toen."),
    ]),
    ("Vertalen", [
        an(MG, "هادي سنين وأنا كانحلم بهاد النهار.", "hādi snīn u āna kanḥləm b-had n-nhār.", ["ik droom al jaren van deze dag", "al jaren droom ik van deze dag"], "Al: heden.", x="كانحلم"),
        an(CO, "ما كانش خاصني نشك ف راسي.", "ma kānš xəṣṣni nšəkk f rāsi.", ["ik had niet aan mezelf {moeten/hoeven} twijfelen", "ik had niet {moeten/hoeven} twijfelen aan mezelf"], "«كانشك ف»: twijfelen aan.", x="ما كانش خاصك"),
        na(KE, "Dit is de beste thee.", "{هادا/هادا هو} أحسن {أتاي/اتاي}", "*hāda ʾaḥsən ʾatāy*.", x="أتاي"),
        na(TO, "Laat me het proberen. (tegen een man)", "خليني {نجرب/نجربو/نجربها/نحاول}", "*xəllīni njərrəb*.", x="خليني نكمل"),
        na(AL, "Als je komt, ben ik blij. (tegen een vrouw of man)", "إلا جيتي{،/} {/أنا }{نفرح/غادي نفرح/نكون فرحان/نكون فرحانة/غادي نكون فرحان/غادي نكون فرحانة}", "*īla jīti, nəfrəḥ*.", x="إلا بغيتي"),
    ]),
    ("Zelf spreken", [spreek(XS, "Het grote gesprek: praat hardop tien minuten door alle zes fases, over jouw twee jaar Darija. Laat minstens één keer elk van de acht werkwoordsvormen horen.",
        """كنت غادي نحبس ف الشهر التالت، ولكن صاحبي ما خلانيش. | kunt ġādi nəḥbəs f š-šhər t-tālət, walākin ṣāḥbi ma xəllānīš. | Ik zou in de derde maand stoppen, maar mijn vriend liet me niet.
دابا كانهضر، كانغلط، كانضحك وكانكمل. | dāba kanhḍər, kanġləṭ, kanḍḥək u kankəmməl. | Nu praat ik, maak ik fouten, lach ik en ga ik door.""",
        ["Ik liep door alle zes fases.", "Ik gebruikte de acht werkwoordsvormen.", "Ik won tijd met een vulzin in plaats van stilte.", "Ik eindigde met een warm afscheid."],
        "Klaar? Maak een pot thee. Daarna wacht periodetoets 8, en dan het examen.")]),
]
toets = [
    ko(V, "قنفود | egel\nنسبة | percentage\nكسكاس | stoompan voor couscous\nمشوار | reis, weg\nمرحلة | fase, periode"),
    mk(VTT, "Welke vorm zegt *het zou gebeuren, maar het gebeurde niet*?", ["كنت غادي نمشي", "كنت كانمشي", "غادي نمشي"], "*Kunt ġādi*."),
    mk(KA, "Na welk woord komt **geen** kale vorm?", ["إلا", "باش", "خاصك"], "«إلا» + verleden.", x="إلا"),
    mk(LY, "Wat is het verschil tussen «كسر الكاس» en «تكسر الكاس»?", ["bij de tweede noem je geen dader", "de tweede is toekomst", "de tweede is beleefder"], "De *t-*vorm.", x="تهرس"),
    mk(EL, "Hoe zeg je \"Ze helpen elkaar\"?", ["كايعاونو بعضياتهم", "كايعاونو راسهم", "كايعاونوهم"], "«بعضياتهم»: elkaar.", x="بعضياتكم"),
    lu(XL, "غا كنت كانقلب على الساروت، تا لقيتو ف يدي", "Waar was de sleutel?", ["in zijn hand", "in de deur", "in zijn jas"], "*ta lqītu f yəddi*."),
    lu(NI, "حسب النشرة، غادي تسد الطريق غدا", "Wat gebeurt er morgen?", ["De weg gaat dicht.", "De weg gaat open.", "Er is een ongeluk."], "*ġādi ttsədd*."),
    iv(DB, "___ الباب ملي خرجت؟", "Heb je de deur dichtgedaan toen je wegging?", ["سديتي", "سدات", "كاتسد"], "Verdubbeld: *səddīti*.", x="ساروت"),
    iv(PE, "ضاع ليا التيليفون، ___ ما جاوبتش.", "Ik was mijn telefoon kwijt, daarom antwoordde ik niet.", ["داكشي علاش", "حيت", "على ود"], "Daarom.", x="داكشي علاش"),
    vt(VD, "Zet «خرّج» (naar buiten brengen) in de verleden tijd:", "kherrej", "ana hiya huma", "*xərrəjt, xərrjat, xərrju*."),
    vh(TO, "Zet «خلى» (laten) in de toekomst:", "khella", "ana nti hna", "*ġādi nxəlli, txəlli, nxəlliw*.", tijd="toekomst"),
    od(NO, "Ik heb nog nooit zo'n mooi verhaal gehoord.", "عمرني ما سمعت حكاية زوينة بحال هادي.", "«عمرني ما» + verleden.", ["عمرني ما سمعت حكاية بحال هادي زوينة."]),
    an(ZO, "كون غير كانت جداتي باقة باش تسمعني.", "kūn ġīr kānət jəddāti bāqa bāš tsməʿni.", ["{was mijn oma er nog maar/was mijn grootmoeder er nog maar/leefde mijn oma nog maar/was mijn oma er maar nog} om me te horen"], "«كون غير»: was maar.", x="كون غير"),
    na(TB, "Ik zal blijven leren.", "{/أنا }{غادي نبقى كانتعلم/غادي نبقا كانتعلم/غادي نبقى نتعلم/غادي نبقا نتعلم}", "*ġādi nəbqa kantʿəlləm*."),
]
les(2, 8, "H24", "Herhaling jaar 2", "Alles bij elkaar", ["alle werkwoordsvormen door elkaar gebruiken.", "een gesprek voeren van opening tot afscheid.", "terugkijken op twee jaar Darija."], [], gr, oef, toets, typ="herhaling",
    uitleg="De laatste herhalingsles. Er zijn geen nieuwe woorden. Herhaal eerst de woorden van les 93 tot en met 96 en oefen daarna je zwakke plekken. Dan ben je klaar voor periodetoets 8 en de niveau-evaluatie B1.")

# ───────────────────────────── PT8 ─────────────────────────────
toets = [
    ko(V, "بلاتي | wacht even\nهانيا | het zit goed\nعلاه؟ | hoezo?\nنيت | precies\nبحالا | alsof"),
    ko(V, "احترام | respect\nمتابعين | volgers\nمنطقة | streek\nرابط | link\nعشيري | mijn maat"),
    ko(V, "قانون | wet\nتلوث | vervuiling\nاتفاق | afspraak, akkoord\nكنز | schat\nإضراب | staking"),
    ko(V, "كانصوت | ik stem\nكانضيع | ik verspil\nكانعتاذر | ik bied mijn excuses aan\nكانوصف | ik beschrijf\nكانصحح | ik verbeter"),
    # Snel en streek
    vv(SN, "Schrijf de rustige vorm:", [("غا نرجع", "غادي نرجع", "ġādi nərjəʿ"), ("تا هي", "حتى هي", "ḥtta hiya"), ("قاليا", "قال ليا", "qāl liya")], "Klap de kleine woorden uit."),
    lu(SN, "بلاتي، غا نشوف فيناهو", "Wat gaat deze persoon doen?", ["kijken waar hij is", "wachten tot hij komt", "vragen wie hij is"], "*fīnāhuwa*: waar hij is."),
    mk(SN, "Wat betekent «ما بقا غا جوج»?", ["Er zijn er nog maar twee over.", "Er blijven er twee.", "Er komen er nog twee."], "«ما … غا»: alleen nog maar.", x="غا"),
    mk(ST, "Iemand zegt «واه، دروك جاي». Wat zegt hij in de woorden van het midden?", ["إييه، دابا جاي", "لا، غدا جاي", "إييه، البارح جا"], "Oosten.", x="دروك"),
    mk(ST, "Welke letter wisselt in «قال / گال»?", ["q en g", "k en g", "q en k"], "Stad en platteland.", x="گال"),
    # Toon en chat
    mk(TN, "Je baas is een oudere vrouw. Je komt te laat. Wat zeg je?", ["ما تآخدنيش أ لالة، تعطلت", "هانيا أ الساط، تعطلت", "علاه؟ مازال الوقت"], "Excuus en respect.", x="ما تآخدنيش"),
    iv(TN, "جاب الزبل، ___، وحطو قدام الباب.", "Hij bracht het vuilnis, met permissie, en zette het voor de deur.", ["حاشاك", "عشيري", "نيت"], "Na een onfris woord.", x="حاشاك"),
    na(TN, "met uw toestemming", "{من بعد إذنك/بعد إذنك/بإذنك}", "*mən bəʿd ʾidnək*.", x="من بعد إذنك"),
    mk(SM, "*7na f l9ahwa, aji daba*", ["Wij zijn in het café, kom nu.", "Wij gaan koffie zetten, kom straks.", "Hij is in het café, wacht even."], "7 = ح, 9 = ق."),
    mk(SM, "*wach baghi tchri dik ttomobil?*", ["Wil je die auto kopen?", "Heb je die auto verkocht?", "Wil je die auto huren?"], "ch = ش: *təšri*."),
    lu(SM, "حدف الكومنطير حيت كان خايب", "Wat deed hij?", ["een reactie verwijderen", "een account blokkeren", "een foto delen"], "*ḥdəf l-kumanṭir*."),
    # Nieuws
    lu(NI, "علنات الحكومة على عطلة نهار التنين", "Wat is er maandag?", ["een vrije dag", "een staking", "verkiezingen"], "*ʿuṭla*: vrije dag."),
    iv(NI, "___ الجمعية، تعاونو ميات عائلة.", "Volgens de vereniging zijn er honderd gezinnen geholpen.", ["حسب", "على ود", "بسباب"], "Volgens.", x="حسب"),
    mk(NI, "«ارتفاع الحرارة ف الجنوب». Zeg het aan de keukentafel:", ["الجنوب سخن بزاف", "الجنوب فيه الثلج", "الجنوب بعيد بزاف"], "Temperatuurstijging.", x="حرارة"),
    an(NI, "الناس كايطالبو بمدرسة جديدة.", "n-nās kayṭālbu b-mədrāsa jdīda.", ["{de mensen/mensen} {eisen/vragen om/willen} een nieuwe school"], "«كايطالبو ب»: eisen.", x="كايطالبو ب"),
    # Milieu en toekomst
    iv(MC, "إلا ___ هاكا، البحر غادي يتوسخ.", "Als we zo doorgaan, raakt de zee vervuild.", ["بقينا", "نبقاو", "غادي نبقاو"], "«إلا» + verleden.", x="إلا بقينا هاكا"),
    od(MC, "Over tien jaar rijden alle auto's op stroom.", "من هنا لعشر سنين، الطوموبيلات كلها غادي تخدم بالضو.", "«من هنا ل»: over."),
    na(MC, "Laten we het strand schoonmaken!", "{يالاه/أجيو} {ننقيو/ننظفو} {الشاطئ/البحر/لاپلاج}", "*yaḷḷāh nnəqqīw š-šāṭiʾ!*", x="شاطئ"),
    mk(MC, "Welke zin is het minst zeker?", ["يمكن يجي", "أكيد غادي يجي", "غادي يجي"], "Kaal na «يمكن».", x="يمكن"),
    # Conflict
    iv(CO, "كان خاصكم ___ قبل ما تدخلو.", "Jullie hadden moeten kloppen voordat jullie binnenkwamen.", ["تدقو", "دقيتو", "كاتدقو"], "Kaal: niet gebeurd.", x="كان خاصك"),
    vv(CO, "Zeg \"… had niet moeten\":", [("ik", "ما كانش خاصني", "ma kānš xəṣṣni"), ("hij", "ما كانش خاصو", "ma kānš xəṣṣu"), ("wij", "ما كانش خاصنا", "ma kānš xəṣṣna")], "«كان» blijft gelijk."),
    mk(CO, "Wat zeg je om de ander eerst gelijk te geven?", ["حقك عليا", "هدن راسك", "عندي شكاية"], "*Jouw recht ligt bij mij.*", x="حقك عليا"),
    lu(CO, "تقلقت حيت ما قلتيها ليا حتى فات الوقت", "Waarom is deze persoon van streek?", ["Hij hoorde het pas toen het te laat was.", "Hij was zelf te laat.", "Niemand heeft het hem gezegd."], "«ما … حتى»: pas."),
    na(CO, "Vergeef me. (tegen een man)", "{سامحني/سمح ليا}", "*sāməḥni*.", x="سامحني"),
    # Volksverhaal
    iv(VV, "كان يا ما كان، واحد السلطان ___ عندو تلاتة د البنات.", "Er was eens een sultan die drie dochters had.", ["كانو", "اللي هو", "كاين"], "*Hij had*: «كانو عندو» (dochters: meervoud).", x="سلطان"),
    od(VV, "Tot op een dag de reus aan de deur klopte.", "حتى لواحد النهار، دق الغول ف الباب.", "De breuk.", ["حتى لواحد النهار، الغول دق ف الباب."]),
    vt(VV, "Zet «هرب» (vluchten) in de verleden tijd:", "hreb", "huwa hiya huma", "*hrəb, hərbat, hərbu*."),
    lu(VV, "والديب ناعس، هز القنفود الجبن ومشا", "Wat deed de egel?", ["de kaas meenemen", "de jakhals wakker maken", "gaan slapen"], "*həzz j-jbən*."),
    # Examentraining
    lu(XL, "كنا غادي نسافرو الحد، ولكن الكار عمر", "Zijn ze zondag vertrokken?", ["nee, de bus was vol", "ja, met de bus", "nee, ze waren ziek"], "*Kunna ġādi*: we zouden."),
    lu(XL, "التمن كان ميتين، نقص ليا خمسين", "Hoeveel betaalde deze persoon?", ["150", "200", "250"], "*nqəṣ liya xəmsīn*."),
    mk(XS, "«داك الشي اللي كانلبسو ف يدينا ف البرد.» Wat is het?", ["الليگات", "الصباط", "الجلابة"], "Handschoenen: *l-līgāt*.", x="داك الشي اللي"),
    iv(XS, "هربات عليا ___، عاوني!", "Het woord ontschiet me, help me!", ["الكلمة", "الجملة", "الفقرة"], "Het woord.", x="هربات عليا الكلمة"),
    mk(XW, "Wat wil de schrijver?", ["de afspraak verzetten", "de afspraak bevestigen", "een nieuwe dokter"], "*nbəddəl r-rəndivu*.", ar="السلام عليكم. أنا عندي رونديڤو غدا مع العشرة، ولكن ولدي مريض. واش ممكن نبدلو لنهار آخر؟ شكرا، تحياتي."),
    od(XW, "Ten eerste wil ik u bedanken voor de uitnodiging.", "أولا، بغيت نشكركم على العراضة.", "Opening van een net bericht."),
    an(TB, "من نهار تلاقينا، ما بقيتش كانحس براسي بوحدي.", "mən nhār tlāqīna, ma bqītš kanḥəss b-rāsi b-wəḥdi.", ["sinds {de dag dat we elkaar ontmoetten/we elkaar ontmoetten/we elkaar ontmoet hebben/de dag dat we elkaar hebben ontmoet}{,/} voel ik me niet meer {alleen/eenzaam}"], "«ما بقيتش»: niet meer.", x="من نهار بديت"),
    na(TB, "Ik beloof het je.", "{/أنا }كانوعدك{/ بهادشي}", "*kanwəʿdək*.", x="كانوعد"),
]
assert len(toets) == 40, len(toets)
les(2, 8, "PT8", "Periodetoets 8", "Alle leerdoelen van periode 8 (les 85 tot en met 96)", ["**Getoetst:** snelle spreektaal, streektaal, toon en chat (L85–L88).", "**Getoetst:** nieuws, milieu, conflict en volksverhaal (L89–L92).", "**Getoetst:** luisteren, spreken, lezen en schrijven op examenniveau (L93–L96).", "Geslaagd vanaf 70%. Maak eerst de herhalingslessen H22, H23 en H24."], [], [], [], toets, typ="periodetoets")

# ───────────────────────────── NE4 ─────────────────────────────
T1 = "با جا لهولندا ف 1971. كان ناوي يخدم عامين ويرجع، ولكن الحياة دارت بطريقة أخرى. خدم ف واحد المعمل ديال الجبن، وكل صيف كان كايهبط للبلاد بطوموبيل عامرة. ملي كبرنا، بدا كايقول: العام الجاي نرجع. قالها ثلاتين مرة! دابا تقاعد، وكايدوز ست شهور هنا وست شهور تما. سولتو مرة فين كايحس براسو ف دارو. ضحك وقال ليا: ف الطيارة."
T2 = "السلام عليكم أ الجيران. كانكتب ليكم على ود الجردة اللي حدا العمارة. هادي شهور والزبل كايتجمع فيها، والدراري ما بقاوش كايلعبو تما. كان خاص الجماعة تنقيها، ولكن ما كاين جواب. كانقترح نتجمعو نهار الحد مع العشرة وننقيوها بيدينا. اللي عندو شي بالة ولا ليگات، يجيبهم معاه. من بعد، مرتي غادي توجد الكسكسو للجميع. اللي ما يقدرش يجي، ماشي مشكل، ولكن عافاكم ما تلوحوش الزبل تما."
T3 = "كان يا ما كان، واحد الراجل فقير لقا صندوق ديال الدهب ف الطريق. مراتو قالت ليه: خبيه! ولكن هو مشا كايسول ف المدينة على المولا ديالو. حتى لواحد النهار، جا واحد التاجر كايبكي: ضاع ليا كلشي! الراجل عطاه الصندوق. التاجر حسب الدهب وقال: ناقصين عشرة، نتا شفار! مشاو عند القاضي. القاضي كان حكيم، وقال للتاجر: الصندوق ديالك كان فيه مية، وهادا فيه تسعين. إذن هادا ماشي ديالك! ورجعو للراجل الفقير."
toets = [
    # Lezen
    mk(LE, "Wat was het oorspronkelijke plan van de vader?", ["twee jaar werken en teruggaan", "zijn hele leven blijven", "in Nederland studeren"], "*kān nāwi yxdəm ʿāmayn u yərjəʿ*.", ar=T1),
    mk(LE, "Hoe leeft hij nu?", ["half in Nederland, half in Marokko", "helemaal in Marokko", "helemaal in Nederland"], "*sətt šhūr hna u sətt šhūr təmma*.", ar=T1),
    mk(LE, "Wat bedoelt hij met het antwoord *in het vliegtuig*?", ["Hij hoort bij allebei de landen, en bij geen van beide helemaal.", "Hij werkt op een vliegveld.", "Hij reist niet graag."], "Tussen twee landen.", ar=T1),
    mk(LE, "Waarom schrijft deze buurman?", ["Het parkje ligt vol afval.", "De kinderen maken lawaai.", "Er is een feest in de tuin."], "*z-zbəl kaytjəmməʿ fīha*.", ar=T2),
    mk(LE, "Wie had het eigenlijk moeten doen?", ["de gemeente", "de buren", "de kinderen"], "*kān xəṣṣ j-jamāʿa tnəqqīha*.", ar=T2),
    mk(LE, "Wat vraagt hij aan wie niet kan komen?", ["er geen afval neer te gooien", "geld te geven", "een schep te lenen"], "*ma tlūḥūš z-zbəl təmma*.", ar=T2),
    mk(LE, "Waarom liep de arme man door de stad te vragen?", ["Hij zocht de eigenaar van het goud.", "Hij wilde het goud verkopen.", "Hij zocht werk."], "*kaysəwwəl ʿla l-mūla dyālu*.", ar=T3),
    mk(LE, "Waarvan beschuldigde de koopman hem?", ["Hij zou tien goudstukken gestolen hebben.", "Hij zou de kist gebroken hebben.", "Hij zou te laat gekomen zijn."], "*nāqṣīn ʿəšra, nta šəffār!*", ar=T3),
    mk(LE, "Hoe strafte de rechter de koopman?", ["Hij gaf de kist aan de arme man terug.", "Hij stuurde hem naar de gevangenis.", "Hij liet hem tien goudstukken betalen."], "*rəjjʿu l-r-rājəl l-fqīr*: hij gaf hem terug.", ar=T3),
    # Luisteren
    lu(LU, "كون ما عيطتيش ليا، كون بقيت ناعس وفاتني التران", "Heeft deze persoon de trein gehaald?", ["ja", "nee", "dat weet je niet"], "*Kūn ma*: je belde wel."),
    lu(LU, "المديرة ما قالتش لا، قالت خاصها تفكر", "Wat zei de directrice?", ["dat ze erover moet nadenken", "nee", "ja"], "*xəṣṣha tfəkkər*."),
    lu(LU, "ولاه أ خويا، ما شديت الضو حتى للعشرة د الليل", "Wanneer had deze persoon weer stroom?", ["pas om tien uur 's avonds", "tot tien uur 's avonds", "vanaf tien uur niet meer"], "«ما … حتى»: pas."),
    lu(LU, "حسب الصحافيين، الوزير كان عارف بالمشكل من شهر", "Wat zeggen de journalisten?", ["De minister wist het al een maand.", "De minister wist van niets.", "De minister hoort het over een maand."], "*kān ʿārəf*."),
    lu(LU, "من جهة عندك الحق، ومن جهة أخرى كان خاصك تسول قبل", "Wat vindt deze persoon?", ["Je hebt deels gelijk, maar je had eerst moeten vragen.", "Je hebt helemaal gelijk.", "Je had niets moeten vragen."], "Twee kanten."),
    lu(LU, "الله يرحمو، كان ديما كايقول: الفلوس وسخ الدنيا", "Wat weet je over deze man?", ["Hij is overleden en vond geld niet belangrijk.", "Hij is ziek en heeft geen geld.", "Hij leeft nog en is rijk."], "*ḷḷāh yrəḥmu*."),
    lu(LU, "غا نخلي ليك الساروت عند الجارة، تا نرجع نهار الاربع", "Wanneer komt deze persoon terug?", ["woensdag", "dinsdag", "donderdag"], "*nhār l-ʾərbəʿ*."),
    lu(LU, "بنتي ولات كاتهضر الدارجة حسن مني، وأنا اللي علمتها!", "Wie spreekt het best Darija?", ["de dochter", "de ouder", "ze zijn even goed"], "*ḥsən mənni*: beter dan ik."),
    # Grammatica
    iv(VTT, "ملي وصلنا للاگار، ___ التران مشا.", "Toen we bij het station kwamen, was de trein al vertrokken.", ["كان", "كاين", "غادي"], "*Kān* + verleden: al gebeurd.", x="تران"),
    iv(ZO, "كون كنت ف بلاصتك، ___ قبلت الخدمة.", "Als ik jou was, zou ik de baan aannemen.", ["كون", "إلا", "باش"], "Twee keer «كون».", x="كون"),
    iv(CO, "ما كانش خاصها ___ السر.", "Ze had het geheim niet moeten vertellen.", ["تعاود", "عاودات", "كاتعاود"], "Kaal.", x="سر"),
    iv(BI, "الناس اللي كانخدم ___ ظراف بزاف.", "De mensen met wie ik werk zijn heel aardig.", ["معاهم", "معاه", "ليهم"], "Met wie: *mʿāhum*.", x="الناس"),
    iv(LY, "الحوايج ___ ف الماكينة.", "De kleren zijn in de machine gewassen.", ["تغسلو", "غسلو", "يغسلو"], "Geen dader: *t-*.", x="حوايج"),
    iv(SP, "من نهار مرض، ___ كايكمي.", "Sinds hij ziek werd, rookt hij niet meer.", ["ما بقاش", "ما بداش", "بقا"], "Niet meer.", x="كانقطع"),
    mk(MG, "Welke zin betekent \"Ik wacht al een uur\"?", ["هادي ساعة وأنا كانتسنى", "هادي ساعة باش تسنيت", "من هنا لساعة نتسنى"], "Loopt nog.", x="ساعة"),
    mk(DV, "Hij vroeg: «واش غادي تجي؟». Hoe vertel je dat door?", ["سولني واش غادي نجي", "سولني بلي غادي نجي", "سولني واش غادي تجي"], "*Of*: «واش»; persoon om.", x="سولني واش"),
    mk(NA_, "Zet nadruk op *je oma*: «توحشت جداتك».", ["جداتك، توحشتها", "جداتك، توحشت", "توحشتها جداتك هي"], "Voorop + *-ha*.", x="توحشتك"),
    vt(DB, "Zet «رد» (teruggeven) in de verleden tijd:", "redd", "ana hiya hna", "*rəddīt, rəddat, rəddīna*."),
    vh(ME, "Vervoeg in het heden: «ضن» (denken)", "denn", "ana nti huma", "*kanḍənn, katḍənni, kayḍənnu*."),
    # Woordenschat
    ko(V, "حكومة | regering\nمسؤولية | verantwoordelijkheid\nخبرة | werkervaring\nهجرة | migratie\nبيئة | milieu"),
    ko(V, "طماع | hebberig\nمحترم | respectvol, netjes\nوالف | gewend\nمسحور | betoverd\nصحي | gezond"),
    mk(TN, "Welke zin past in een brief aan de burgemeester?", ["كانكتب ليكم على ود الطريق، وشكرا على وقتكم", "أ عشيري، الطريق خايبة!", "علاه ما صاوبتوش الطريق؟"], "Netjes.", x="شكرا على وقتك"),
    mk(SW, "Een vriendin mist haar vlucht en ontmoet daardoor haar man. Welk spreekwoord past?", ["كل تأخيرة فيها خيرة", "العين بصيرة واليد قصيرة", "ما كاين دخان بلا عافية"], "Ergens goed voor.", x="كل تأخيرة فيها خيرة"),
    # Vertalen en bouwen
    an(ZO, "كون غير تعلمت الدارجة ملي كنت صغير.", "kūn ġīr tʿəlləmt d-dārija məlli kunt ṣġīr.", ["had ik maar {/het }Darija geleerd toen ik {klein/jong/kind} was"], "Spijt.", x="كون غير"),
    an(DI, "حتى إلا ما تافقناش، كانحترم الرأي ديالك.", "ḥtta īla ma tāfəqnāš, kanḥtarəm r-raʾy dyālək.", ["ook al {zijn we het niet eens/waren we het niet eens/zijn we het er niet over eens/worden we het niet eens}{,/} {ik respecteer/respecteer ik} je mening", "zelfs als we het niet eens zijn{,/} respecteer ik je mening"], "«حتى إلا»: ook al.", x="حتى إلا"),
    an(TO, "ما خلاوناش ندخلو حيت ما كناش معروضين.", "ma xəllāwnāš ndəxlu ḥīt ma kunnāš məʿrūḍīn.", ["{we/wij} mochten {/van hen }niet {naar binnen/binnenkomen} omdat we niet {uitgenodigd waren/waren uitgenodigd}", "ze lieten ons niet {binnen/naar binnen/binnenkomen} omdat we niet {uitgenodigd waren/waren uitgenodigd}"], "«خلى» + kaal.", x="معروض"),
    od(PE, "Hij zei me dat hij te laat was vanwege een ongeluk.", "قال ليا بلي تعطل على ود واحد الكسيدة.", "«بلي» + «على ود»."),
    na(MG, "Ik woon al tien jaar in dit huis. (een man)", "هادي عشر سنين {وأنا/وانا} {ساكن/كانسكن/عايش} ف هاد الدار", "*hādi ʿəšr snīn u āna sākən f had d-dār*.", x="ساكن"),
    na(CO, "Je had me moeten bellen. (tegen een man)", "كان خاصك {تعيط ليا/تتاصل بيا}", "*kān xəṣṣək tʿəyyəṭ liya*.", x="كان خاصك"),
    na(MC, "Als we nu beginnen, zijn we op tijd klaar.", "إلا بدينا دابا{،/} {غادي نساليو/نساليو/غادي نكملو/نكملو} {ف الوقت/فالوقت}", "*īla bdīna dāba, ġādi nsāliw f l-wəqt*.", x="إلا"),
    na(TB, "Ik zal deze taal nooit vergeten.", "{عمرني/عمري} ما غادي {ننسى/ننسا} هاد {اللغة/الدارجة/لغة}", "*ʿəmmərni ma ġādi nənsa had l-luġa*.", x="عمرني ما غادي ننسا"),
]
assert len(toets) == 40, len(toets)
les(2, 8, "NE4", "Niveau-evaluatie B1", "Het eindexamen van de cursus Marokkaans Darija", ["**Lezen:** een levensverhaal, een brief aan de buren en een volksverhaal.", "**Luisteren:** snelle zinnen waarin kleine woorden de betekenis bepalen.", "**Grammatica:** verteltijden, voorwaarden, spijt, bijzinnen en nadruk.", "**Woordenschat en vertalen:** de thema's van twee jaar.", "Geslaagd vanaf 70%. Test je spreken met de opdracht van les 94: tien minuten praten met een Darija-spreker. Lukt allebei, dan zit je op B1. {ar|تبارك الله عليك}!"], [], [], [], toets, typ="evaluatie")
