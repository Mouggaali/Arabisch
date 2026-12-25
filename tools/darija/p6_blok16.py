"""Darija, jaar 2 periode 6 blok 16: L61 t/m L64 en H16.  Gebruik: py tools/darija/p6_blok16.py (na werkwoorden_p6.py)"""
from dlib import *
tags(da_als="Als: voorwaarden met ila", da_zou="Als … zou: kūn", da_misschien="Zeker en onzeker", da_mening="Je mening geven")
V, D, LE, VE, KA, GB, VTT, NO = "da-woorden", "da-gesprek", "da-lezen", "da-vertellen", "da-kaal", "da-gebiedend", "da-verteltijden", "da-nog"
AL, ZO, MI, ME = "da-als", "da-zou", "da-misschien", "da-mening"

# ───────────────────────────── L61 ─────────────────────────────
wd = woorden(2, 6, "L61", """
إلا | īla | als, indien | voegwoord | | يلا;الى;ايلا
إلا كان | īla kān | als … is | uitdrukking
إلا ما | īla ma | als niet | uitdrukking
إلا بغيتي | īla bġīti | als je wilt | uitdrukking
ف هاد الحالة | f had l-ḥāla | in dat geval | uitdrukking
وإلا | u īla | en zo niet, anders | voegwoord
على حساب | ʿla ḥsāb | dat hangt af van | uitdrukking
شرط | šəṛṭ | voorwaarde | zelfstandig naamwoord
بشرط | b-šəṛṭ | op voorwaarde dat | voegwoord
خطة | xəṭṭa | plan | zelfstandig naamwoord
احتياط | iḥtiyāṭ | reserve, voorzorg | zelfstandig naamwoord
لقينا الوقت | lqīna l-wəqt | we hebben tijd gevonden | uitdrukking
ظروف | ḍurūf | omstandigheden | zelfstandig naamwoord (meervoud)
شاطئ | šāṭiʾ | strand | zelfstandig naamwoord | | بلاج
نزهة | nzāha | uitstapje, picknick | zelfstandig naamwoord | | نزاهة
خيمة | xīma | tent | zelfstandig naamwoord
شواية | šəwwāya | barbecue, grill | zelfstandig naamwoord
مظلة | mḍəlla | paraplu, parasol | zelfstandig naamwoord | | مضلة
منبه | munəbbih | wekker | zelfstandig naamwoord | | ريفاي
مضمون | məḍmūn | zeker, gegarandeerd | bijvoeglijk naamwoord
""")
gr = [
    gram("Als het straks zo is: īla + verleden tijd",
        vb("""إلا جيتي بكري، نمشيو للبحر. | īla jīti bəkri, nəmšiw l-l-bḥər. | Als je vroeg komt, gaan we naar het strand.
إلا لقيت الوقت، غادي نعيط ليك. | īla lqīt l-wəqt, ġādi nʿəyyəṭ līk. | Als ik tijd heb, bel ik je."""),
        tekst("Achter **«إلا»** staat de **verleden tijd**, ook al gaat het over morgen. In het tweede deel komt wat er dan gebeurt: kale vorm, toekomst of een opdracht."),
        waarom("Dat voelt vreemd: *als je kwam*. Maar denk zo: je zet de film even vooruit tot het moment waarop de voorwaarde **al gelukt is**. *Stel: je bent gekomen. Dan gaan we.* Eerst moet het ene klaar zijn, dan pas volgt het andere."),
        letop("Verwar «إلا» niet met *behalve*: dat woord zeg je in het Darija meestal met «غير» of «من غير».")),
    gram("Als er iets is: īla kān",
        vb("""إلا كان الجو زوين، نخرجو. | īla kān j-jəww zwīn, nxərju. | Als het mooi weer is, gaan we naar buiten.
إلا كنتي عيان، رتاح. | īla kunti ʿəyyān, rtāḥ. | Als je moe bent, rust dan uit.
إلا كان عندك شي سؤال، سولني. | īla kān ʿəndək ši suʾāl, səwwəlni. | Als je een vraag hebt, stel hem dan."""),
        tabel(["Zonder als", "Met als", "Nederlands"], [
            ["نتا عيان|nta ʿəyyān", "إلا كنتي عيان|īla kunti ʿəyyān", "als je moe bent"], ["عندي الوقت|ʿəndi l-wəqt", "إلا كان عندي الوقت|īla kān ʿəndi l-wəqt", "als ik tijd heb"], ["كاين الزحام|kāyn z-zḥām", "إلا كان الزحام|īla kān z-zḥām", "als het druk is"]], [0, 1]),
        waarom("Zinnen zonder werkwoord (*jij moe*) hebben niets om in de verleden tijd te zetten. Dus leen je *kān*. Dezelfde truc als bij *ik was moe*.")),
    gram("Als niet, en anders",
        vb("""إلا ما جيتيش، غادي نمشي بوحدي. | īla ma jītīš, ġādi nəmši b-wəḥdi. | Als je niet komt, ga ik alleen.
سربي راسك، وإلا غادي نتعطلو! | sərbi rāsək, u īla ġādi ntʿəṭṭlu! | Schiet op, anders komen we te laat!
واش غادي تجي؟ — على حساب الجو. | wāš ġādi tji? — ʿla ḥsāb j-jəww. | Kom je? — Dat hangt van het weer af."""),
        waarom("«وإلا» is letterlijk *en als*. De rest slik je in: *en als (je het niet doet)…* Zo'n halve zin klinkt meteen als een kleine waarschuwing."),
        letop("«سربي راسك» (*sərbi rāsək*) is *schiet op*, letterlijk *bedien je hoofd*.")),
    gram("Gesprek: plannen maken voor zaterdag",
        vb("""شنو غادي نديرو السبت؟ | šnu ġādi ndīru s-səbt? | Wat gaan we zaterdag doen?
إلا كان الجو سخون، نمشيو للشاطئ. | īla kān j-jəww sxūn, nəmšiw l-š-šāṭiʾ. | Als het warm is, gaan we naar het strand.
وإلا صبات الشتا؟ | u īla ṣəbbat š-šta? | En als het regent?
ف هاد الحالة، نبقاو ف الدار ونتفرجو ف شي فيلم. | f had l-ḥāla, nəbqāw f d-dār u ntfərrju f ši film. | In dat geval blijven we thuis en kijken we een film.
واخا، بشرط نتا اللي تطيب! | wāxxa, b-šəṛṭ nta lli ṭṭəyyəb! | Goed, op voorwaarde dat jij kookt!
إلا شريتي اللحم، أنا نجيب الشواية. | īla šrīti l-lḥəm, āna njīb š-šəwwāya. | Als jij het vlees koopt, neem ik de barbecue mee."""),
        letop("«نتا اللي تطيب» is *jij bent degene die kookt*. Met «اللي» leg je de nadruk op **wie** het doet.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "خطة | plan\nشرط | voorwaarde\nنزهة | uitstapje\nخيمة | tent\nشاطئ | strand"),
        ko(V, "شواية | barbecue\nمظلة | paraplu\nمنبه | wekker\nظروف | omstandigheden\nمضمون | zeker"),
        lu(AL, "على حساب الجو", "Wat hoor je?", ["Dat hangt van het weer af.", "Het weer is mooi.", "Als het weer goed is."], "*ʿla ḥsāb*: het hangt af van."),
        mk(AL, "Je wilt een klein dreigement geven. Welk woord gebruik je?", ["وإلا", "بشرط", "إلا كان"], "*Anders…*", x="وإلا"),
    ]),
    ("Zinnen met als", [
        iv(AL, "إلا ___ لفاس، زور المدينة القديمة.", "Als je naar Fes gaat, bezoek dan de oude stad.", ["مشيتي", "تمشي", "غادي تمشي"], "Na «إلا»: verleden tijd.", x="إلا"),
        iv(AL, "إلا ___ عندكم الوقت، دوزو عندنا.", "Als jullie tijd hebben, kom dan langs.", ["كان", "كاين", "يكون"], "Geen werkwoord? Dan *kān*.", x="إلا كان"),
        iv(AL, "إلا ما ___، غادي تسقط.", "Als je niet leert, zak je.", ["قريتيش", "تقراش", "كاتقراش"], "Ook met «ما»: verleden tijd.", x="إلا ما"),
        mk(AL, "Waarom staat er na «إلا» een verleden tijd?", ["omdat de voorwaarde eerst gelukt moet zijn", "omdat het gisteren was", "omdat het niet echt kan"], "Je kijkt vooruit naar het moment dat het klaar is.", x="إلا"),
        mk(AL, "Wat betekent «إلا بغيتي، نعاونك»?", ["Als je wilt, help ik je.", "Ik wilde je helpen.", "Je moet me helpen."], "«إلا بغيتي»: als je wilt.", x="إلا بغيتي"),
        lu(AL, "إلا لقيتي شي طاكسي، عيط ليا", "Wat moet je doen als je een taxi vindt?", ["bellen", "instappen", "wachten"], "*ʿəyyəṭ liya*."),
    ]),
    ("Zinnen bouwen", [
        od(AL, "Als het regent, neem dan de paraplu mee.", "إلا صبات الشتا، جيب معاك المظلة.", "Voorwaarde, dan de opdracht.", ["جيب معاك المظلة. إلا صبات الشتا،"]),
        od(AL, "Als de trein te laat is, neem ik de bus.", "إلا تعطل التران، غادي ناخد الطوبيس.", "Verleden tijd, dan toekomst.", ["غادي ناخد الطوبيس. إلا تعطل التران،", "إلا التران تعطل، غادي ناخد الطوبيس."]),
        lu(AL, "نمشي معاك بشرط نرجعو قبل العشا", "Wat is de voorwaarde?", ["voor het avondeten terug zijn", "samen avondeten", "voor de middag vertrekken"], "*b-šəṛṭ nrəjʿu qbəl l-ʿša*."),
    ]),
    ("Vertalen", [
        an(AL, "إلا كان ممكن، بغيت نهضر مع المدير.", "īla kān mumkin, bġīt nəhḍər mʿa l-mudīr.", ["als het {kan/mogelijk is}{,/} wil ik {graag /}met de directeur {praten/spreken}", "als het {kan/mogelijk is}{,/} zou ik {graag /}met de directeur willen {praten/spreken}"], "Beleefd openen.", x="إلا كان"),
        an(AL, "نوض دابا وإلا غادي يمشي عليك التران.", "nūḍ dāba u īla ġādi yəmši ʿlīk t-trān.", ["sta nu op{,/} anders {mis je de trein/vertrekt de trein zonder jou/ga je de trein missen/vertrekt de trein zonder je}"], "«يمشي عليك»: hij vertrekt voor je neus.", x="وإلا"),
        na(AL, "Als je wilt, kom ik. (tegen een man)", "إلا بغيتي{،/} {/أنا }{نجي/غادي نجي}", "*īla bġīti, nji*.", x="إلا بغيتي"),
        na(AL, "Als ik tijd heb, bel ik je. (tegen een man)", "إلا {كان عندي الوقت/لقيت الوقت}{،/} {/غادي }{نعيط ليك/نعيط لك}", "*īla kān ʿəndi l-wəqt, nʿəyyəṭ līk*.", x="إلا"),
        na(AL, "Als je moe bent, rust uit. (tegen een man)", "إلا كنتي عيان{،/} {رتاح/ارتاح}", "*īla kunti ʿəyyān, rtāḥ*.", x="عيان"),
    ]),
    ("Zelf spreken", [spreek(AL, "Maak hardop een plan voor een weekend met drie scenario's: mooi weer, slecht weer, en als er onverwacht gasten komen. Zeg bij elk scenario wat jullie doen en wat iedereen meeneemt.",
        """إلا كان الجو زوين، نمشيو للجبل. إلا بغيتي، جيب الخيمة. | īla kān j-jəww zwīn, nəmšiw l-j-jbəl. īla bġīti, jīb l-xīma. | Als het mooi weer is, gaan we naar de bergen. Als je wilt, neem de tent mee.
إلا جاو الضياف، نطيبو ف الدار. وإلا ما جاوش، نخرجو نتعشاو برا. | īla jāw ḍ-ḍyāf, nṭəyybu f d-dār. u īla ma jāwš, nxərju ntʿəššāw bərra. | Als er gasten komen, koken we thuis. En als ze niet komen, gaan we buiten de deur eten.""",
        ["Ik gebruikte minstens zes keer *īla*.", "Na *īla* gebruikte ik de verleden tijd.", "Ik gebruikte *īla kān* en *īla ma … š*.", "Ik gebruikte *f had l-ḥāla* of *b-šəṛṭ*."],
        "Goed trucje: maak kettingen. *Als het regent, blijven we thuis. Als we thuisblijven, …* Wie het langst volhoudt, wint.")]),
]
toets = [
    ko(V, "بشرط | op voorwaarde dat\nف هاد الحالة | in dat geval\nعلى حساب | dat hangt af van\nاحتياط | reserve\nخطة | plan"),
    mk(AL, "Welke zin is goed?", ["إلا وصلتي، عيط ليا", "إلا كاتوصل، عيط ليا", "إلا غادي توصل، عيط ليا"], "«إلا» + verleden tijd.", x="إلا"),
    mk(AL, "Hoe zeg je \"als hij ziek is\"?", ["إلا كان مريض", "إلا مرض هو", "إلا هو مريضة"], "Zonder werkwoord: *kān*.", x="إلا كان"),
    mk(AL, "Wat betekent «كول وإلا ما كاينش الحلوة»?", ["Eet, anders is er geen toetje.", "Eet als er een toetje is.", "Eet geen toetje."], "«وإلا»: anders.", x="وإلا"),
    mk(AL, "Wat vraag je iemand die «على حساب» antwoordt?", ["على حساب شنو؟", "شحال الحساب؟", "شكون خلص؟"], "*Dat hangt waarvan af?*", x="على حساب"),
    lu(AL, "إلا ما لقيتيش الدار، سول مول الحانوت", "Wat doe je als je het huis niet vindt?", ["het de winkelier vragen", "bellen", "teruggaan"], "*səwwəl mūl l-ḥānūt*."),
    lu(AL, "إلا كان التمن مزيان، غادي نشريها", "Wanneer koopt deze persoon het?", ["als de prijs goed is", "als de kleur mooi is", "als er tijd is"], "*īla kān t-tmən məzyān*."),
    iv(AL, "إلا ___ مشغولة، نجي غدا.", "Als je het druk hebt, kom ik morgen. (tegen een vrouw)", ["كنتي", "كان", "تكوني"], "Jij: *kunti*.", x="مشغولة"),
    iv(AL, "إلا ___ التيليفون، قول ليهم ما كاينش.", "Als de telefoon gaat, zeg dan dat ik er niet ben.", ["صونا", "كايصوني", "يصوني"], "*Ṣūna*: hij ging over.", x="تيليفون"),
    od(AL, "Als we vroeg vertrekken, komen we op tijd aan.", "إلا خرجنا بكري، غادي نوصلو ف الوقت.", "«إلا» + verleden.", ["غادي نوصلو ف الوقت. إلا خرجنا بكري،"]),
    an(AL, "إلا نسيتي السوارت، راه الجارة عندها نسخة.", "īla nsīti s-swārət, rāh j-jāra ʿəndha nusxa.", ["als je de sleutels {vergeet/bent vergeten/vergeten bent}{,/} {de/onze} buurvrouw heeft een {kopie/reservesleutel/exemplaar}", "als je de sleutels {vergeet/bent vergeten/vergeten bent}{,/} heeft {de/onze} buurvrouw een {kopie/reservesleutel/exemplaar}"], "«نسخة»: kopie.", x="سوارت"),
    na(AL, "Als het koud is, blijf ik thuis.", "إلا كان {البرد/الجو بارد}{،/} {/أنا }{نبقى/غادي نبقى/نگلس/غادي نگلس} ف الدار", "*īla kān l-bərd, nəbqa f d-dār*.", x="إلا كان"),
    na(AL, "Als hij niet komt, gaan we.", "إلا ما {جاش/جا}{،/} {/حنا }{نمشيو/غادي نمشيو/غاديين نمشيو}", "*īla ma jāš, nəmšiw*.", x="إلا ما"),
]
les(2, 6, "L61", "Als het lukt", "Plannen maken met voorwaarden", ["plannen maken met *als*.", "zeggen wat er gebeurt als iets niet lukt.", "voorwaarden stellen en waarschuwen."], wd, gr, oef, toets)

# ───────────────────────────── L62 ─────────────────────────────
wd = woorden(2, 6, "L62", """
كون | kūn | als … zou;zou | voegwoord
كون غير | kūn ġīr | had ik maar, was het maar zo | uitdrukking
كون كنت | kūn kunt | als ik … was | uitdrukking
بلاصتك | blāṣtək | jouw plaats | uitdrukking | «كون كنت ف بلاصتك»: als ik jou was.
مليونير | milyunīr | miljonair | zelfstandig naamwoord
مليون | məlyūn | miljoen | telwoord
غني | ġni | rijk | bijvoeglijk naamwoord | | مرفح
فقير | fqīr | arm | bijvoeglijk naamwoord
لوطو | luṭu | loterij | zelfstandig naamwoord
قصر | qṣər | paleis | zelfstandig naamwoord
ڤيلا | villa | villa | zelfstandig naamwoord | | فيلا
جزيرة | jazīra | eiland | zelfstandig naamwoord
يخت | yaxt | jacht (boot) | zelfstandig naamwoord
كانتخيل | kantxəyyəl | ik stel me voor | werkwoord
تخيل | txəyyəl | stel je voor | werkwoord
ندمت | ndəmt | ik kreeg spijt | werkwoord
تبرعت | tbərrəʿt | ik doneerde | werkwoord
خيرية | xayriyya | liefdadigheid | zelfstandig naamwoord
ملك | malik | koning | zelfstandig naamwoord
سحر | sḥər | toverkracht, magie | zelfstandig naamwoord | | سحور
""")
gr = [
    gram("Als het zo was: kūn … kūn",
        vb("""كون كان عندي الفلوس، كون شريت دار. | kūn kān ʿəndi l-flūs, kūn šrīt dār. | Als ik geld had, zou ik een huis kopen.
كون كنت غني، كون سافرت بزاف. | kūn kunt ġni, kūn safərt bəzzāf. | Als ik rijk was, zou ik veel reizen."""),
        tekst("**«كون»** gebruik je voor iets wat **niet** zo is. Het staat twee keer: voor de droom en voor het gevolg. Allebei met de verleden tijd."),
        waarom("Bij «إلا» kan het nog gebeuren, bij «كون» niet: je droomt. Het Nederlands laat dat horen met *had* en *zou*. Het Darija zegt het met één woord dat je twee keer neerzet, als een haakje openen en een haakje sluiten."),
        letop("De tweede «كون» kan wegvallen of «راه» worden, maar met twee keer «كون» zit je altijd goed.")),
    gram("Als of als? īla en kūn naast elkaar",
        tabel(["Kan nog", "Kan niet (meer)"], [
            ["إلا جا، نفرح|īla ja, nəfrəḥ", "كون جا، كون فرحت|kūn ja, kūn frəḥt"], ["إلا كان عندي الوقت…|īla kān ʿəndi l-wəqt…", "كون كان عندي الوقت…|kūn kān ʿəndi l-wəqt…"], ["إلا ربحت…|īla rbəḥt…", "كون ربحت…|kūn rbəḥt…"]], [0, 1]),
        tekst("Links: *als hij komt, ben ik blij* (misschien komt hij). Rechts: *als hij was gekomen, was ik blij geweest* (hij kwam niet)."),
        waarom("«كون» maakt geen verschil tussen *als ik rijk was* en *als ik rijk was geweest*. Of je over nu of vroeger droomt, hoor je aan de rest van het gesprek. Eén vorm minder om te leren.")),
    gram("Had ik maar, en als ik jou was",
        vb("""كون غير جيتي معانا! | kūn ġīr jīti mʿāna! | Was je maar met ons meegekomen!
كون غير سمعت كلام مي. | kūn ġīr sməʿt klām mmi. | Had ik maar naar mijn moeder geluisterd.
كون كنت ف بلاصتك، ما نمشيش. | kūn kunt f blāṣtək, ma nəmšīš. | Als ik jou was, zou ik niet gaan."""),
        waarom("«غير» is *alleen maar*. *Als alleen maar…* en dan houd je op. De droom blijft in de lucht hangen, en dat is precies het gevoel van spijt."),
        letop("«ف بلاصتك» is letterlijk *op jouw plek*. Zo verpak je advies vriendelijk: jij hoeft niets, maar **ik** zou…")),
    gram("Gesprek: een miljoen",
        vb("""كون ربحتي مليون ف اللوطو، شنو كون درتي؟ | kūn rbəḥti məlyūn f l-luṭu, šnu kūn dərti? | Als je een miljoen won in de loterij, wat zou je doen?
كون حبست الخدمة نهار التاني! | kūn ḥbəst l-xədma n-nhār t-tāni! | Ik zou de volgende dag stoppen met werken!
وما كونش مليتي؟ | u ma kūnš məllīti? | En zou je je niet vervelen?
لا! كون شريت دار ف الجبل، وعطيت النص للواليدين. | la! kūn šrīt dār f j-jbəl, u ʿṭīt n-nəṣṣ l-l-wālidīn. | Nee! Ik zou een huis in de bergen kopen en de helft aan mijn ouders geven.
أنا كون كنت ف بلاصتك، كون تبرعت بشوية للخيرية. | āna kūn kunt f blāṣtək, kūn tbərrəʿt b-šwiyya l-l-xayriyya. | Als ik jou was, zou ik een beetje aan een goed doel geven.
حتى أنا. كون غير ربحت! | ḥtta āna. kūn ġīr rbəḥt! | Ik ook. Had ik maar gewonnen!"""),
        letop("*Zou niet* is «ما كونش» of, veel gewoner, «كون ما…»: «كون ما مشيتش» (*dan was ik niet gegaan*).")),
]
wd2 = None
oef = [
    ("Woorden herkennen", [
        ko(V, "غني | rijk\nفقير | arm\nقصر | paleis\nجزيرة | eiland\nملك | koning"),
        ko(V, "كانتخيل | ik stel me voor\nندمت | ik kreeg spijt\nتبرعت | ik doneerde\nخيرية | liefdadigheid\nلوطو | loterij"),
        lu(ZO, "كون غير جيتي", "Wat hoor je?", ["Was je maar gekomen.", "Als je komt.", "Kom alleen."], "*kūn ġīr*: was … maar."),
        mk(ZO, "Wat zeg je om vriendelijk advies te geven?", ["كون كنت ف بلاصتك…", "وإلا…", "كون غير…"], "*Als ik jou was.*", x="بلاصتك"),
    ]),
    ("Īla of kūn?", [
        mk(ZO, "Je bent niet rijk, maar je droomt. Wat gebruik je?", ["كون كنت غني…", "إلا كنت غني…", "ملي كنت غني…"], "Het is niet zo: «كون».", x="كون كنت"),
        mk(AL, "Morgen regent het misschien. Wat gebruik je?", ["إلا صبات الشتا…", "كون صبات الشتا…", "كون غير صبات الشتا…"], "Het kan nog: «إلا».", x="إلا"),
        iv(ZO, "كون عرفت، ___ عيطت ليك.", "Als ik het had geweten, had ik je gebeld.", ["كون", "إلا", "باش"], "Twee keer «كون».", x="كون"),
        iv(ZO, "كون ___ عندي الوقت، كون تعلمت الموسيقى.", "Als ik tijd had, zou ik muziek leren.", ["كان", "كاين", "يكون"], "*Kūn kān ʿəndi*.", x="كون"),
        iv(ZO, "كون ما تعطلتيش، كون ___ التران.", "Als je niet te laat was geweest, had je de trein gehaald.", ["شديتي", "تشد", "كاتشد"], "«شد التران»: de trein halen. Verleden tijd.", x="تعطلت"),
        lu(ZO, "كون كانت الدار رخيصة، كون شريناها", "Wat is waar?", ["Ze kochten het huis niet.", "Ze kochten het huis.", "Ze gaan het huis kopen."], "«كون»: het gebeurde niet."),
    ]),
    ("Zinnen bouwen", [
        od(ZO, "Als ik koning was, zou ik scholen bouwen.", "كون كنت ملك، كون بنيت المدارس.", "Droom, dan gevolg.", ["كون بنيت المدارس. كون كنت ملك،"]),
        od(ZO, "Had ik maar niet te veel gegeten!", "كون غير ما كليتش بزاف!", "«كون غير» + verleden."),
        lu(ZO, "تخيل كون كنا ساكنين ف جزيرة", "Waar gaat deze droom over?", ["op een eiland wonen", "in een paleis wonen", "op een boot wonen"], "*sāknīn f jazīra*."),
    ]),
    ("Vertalen", [
        an(ZO, "كون كنت ف بلاصتك، كون طلبت السماحة.", "kūn kunt f blāṣtək, kūn ṭləbt s-smāḥa.", ["als ik jou was{,/} {zou ik sorry zeggen/zou ik mijn excuses aanbieden/zou ik om vergeving vragen/zou ik vergeving vragen/bood ik mijn excuses aan}", "in jouw plaats {zou ik sorry zeggen/zou ik mijn excuses aanbieden/zou ik om vergeving vragen}"], "«طلب السماحة»: om vergeving vragen.", x="بلاصتك"),
        an(ZO, "ندمت حيت ما شريتهاش.", "ndəmt ḥīt ma šrīthāš.", ["ik {kreeg/heb/had} spijt {omdat/dat} ik {haar/hem/het/die} niet {heb gekocht/kocht/gekocht heb/had gekocht/gekocht had}"], "*-hā-* wijst naar iets vrouwelijks.", x="ندمت"),
        na(ZO, "Als ik rijk was, zou ik een villa kopen. (een man)", "كون كنت غني{،/} كون شريت {ڤيلا/فيلا}", "*kūn kunt ġni, kūn šrīt villa*.", x="كون كنت"),
        na(ZO, "Was je maar hier! (tegen een man)", "كون غير {/نتا }كنتي هنا", "*kūn ġīr kunti hna*.", x="كون غير"),
        na(ZO, "Als ik tijd had, zou ik komen.", "كون كان عندي الوقت{،/} كون جيت", "*kūn kān ʿəndi l-wəqt, kūn jīt*.", x="كون"),
    ]),
    ("Zelf spreken", [spreek(ZO, "Droom hardop: wat zou je doen als je een miljoen won, als je één dag onzichtbaar was en als je opnieuw achttien was? Noem daarna drie dingen waar je spijt van hebt met *kūn ġīr*.",
        """كون رجع عندي تمنطاش العام، كون تعلمت الدارجة بكري. | kūn rjəʿ ʿəndi tmənṭāš l-ʿām, kūn tʿəlləmt d-dārija bəkri. | Als ik weer achttien werd, zou ik vroeg Darija leren.
كون غير سولت جدي على حياتو. | kūn ġīr səwwəlt jəddi ʿla ḥyātu. | Had ik mijn opa maar naar zijn leven gevraagd.""",
        ["Ik gebruikte in elke droomzin twee keer *kūn*.", "Ik gebruikte de verleden tijd.", "Ik noemde drie keer spijt met *kūn ġīr*.", "Ik gaf één keer advies met *kūn kunt f blāṣtək*."],
        "Speel het met vrienden: iedereen verzint een vraag met «كون…» en de rest antwoordt.")]),
]
toets = [
    ko(V, "تخيل | stel je voor\nمليون | miljoen\nڤيلا | villa\nسحر | toverkracht\nفقير | arm"),
    mk(ZO, "Wat vertelt «كون» je?", ["dat het niet zo is", "dat het zeker gebeurt", "dat het gisteren was"], "Een droom of spijt.", x="كون"),
    mk(ZO, "Hoeveel keer zeg je «كون» in een volledige droomzin?", ["twee keer", "één keer", "drie keer"], "Voor de droom en voor het gevolg.", x="كون"),
    mk(ZO, "Wat betekent «كون ما عاونتينيش، كون سقطت»?", ["Als je me niet had geholpen, was ik gezakt.", "Als je me niet helpt, zak ik.", "Je hielp me niet en ik zakte."], "Het liep dus goed af.", x="سقطت"),
    mk(AL, "Welke zin kan nog uitkomen?", ["إلا ربحنا، غادي نفرحو", "كون ربحنا، كون فرحنا", "كون غير ربحنا"], "«إلا»: het kan nog.", x="ربحنا"),
    lu(ZO, "كون غير قريت مزيان ف الصغر", "Wat voelt deze persoon?", ["spijt", "trots", "haast"], "*kūn ġīr*: had ik maar."),
    lu(ZO, "كون ما كانش الزحام، كون وصلنا", "Waarom zijn ze er nog niet?", ["door de drukte", "door de regen", "door de auto"], "*z-zḥām*: de drukte."),
    iv(ZO, "كون ___ ف بلاصتي، شنو كون درتي؟", "Als jij in mijn plaats was, wat zou je doen?", ["كنتي", "كنت", "تكون"], "Jij: *kunti*.", x="بلاصتك"),
    iv(ZO, "كون كنا بكري، كون ___ الفيلم من اللول.", "Als we vroeg waren geweest, hadden we de film vanaf het begin gezien.", ["شفنا", "نشوفو", "كانشوفو"], "Verleden tijd.", x="كون"),
    od(ZO, "Als ik je nummer had gehad, had ik je gebeld.", "كون كانت عندي النمرة ديالك، كون عيطت ليك.", "«نمرة» is vrouwelijk: *kānət*.", ["كون عيطت ليك. كون كانت عندي النمرة ديالك،"]),
    an(ZO, "كون كنت ملك، كون كانت المدرسة فابور.", "kūn kunt malik, kūn kānət l-mədrāsa fābūr.", ["als ik koning was{,/} {zou de school gratis zijn/zou school gratis zijn/was de school gratis/was school gratis}"], "«فابور» (*fābūr*): gratis.", x="ملك"),
    na(ZO, "Had ik het maar geweten!", "كون غير {/أنا }عرفت", "*kūn ġīr ʿrəft*.", x="كون غير"),
    na(ZO, "Als ik jou was, zou ik niet gaan. (tegen een man)", "كون كنت ف {بلاصتك/بلاصتك أنا}{،/} {كون ما مشيتش/ما نمشيش/كون ما نمشيش/ما غاديش نمشي}", "*kūn kunt f blāṣtək, kūn ma mšītš*.", x="بلاصتك"),
]
les(2, 6, "L62", "Als ik rijk was", "Dromen, spijt en advies", ["dromen over iets wat niet zo is.", "spijt uitdrukken met *kūn ġīr*.", "vriendelijk advies geven: als ik jou was."], wd, gr, oef, toets)

# ───────────────────────────── L63 ─────────────────────────────
wd = woorden(2, 6, "L63", """
واقيلا | wāqīla | waarschijnlijk, geloof ik | bijwoord
يقدر يكون | yəqdər ykūn | het zou kunnen | uitdrukking
أكيد | ʾakīd | zeker, vast en zeker | bijwoord | | اكيد
باينة | bāyna | dat is duidelijk | uitdrukking
مؤكد | muʾəkkəd | bevestigd, vaststaand | bijvoeglijk naamwoord | | مأكد
متأكد | mətʾəkkəd | zeker van iets | bijvoeglijk naamwoord | Over een persoon: «أنا متأكد».
شاك | šākk | twijfelend | bijvoeglijk naamwoord
شك | šəkk | twijfel | zelfstandig naamwoord
بلا شك | bla šəkk | zonder twijfel | uitdrukking
الله أعلم | ḷḷāhu ʾaʿlam | God weet het, geen idee | uitdrukking
مستحيل | mustaḥīl | onmogelijk | bijvoeglijk naamwoord
لابد | lābudda | het moet wel, beslist | bijwoord
إشاعة | ʾišāʿa | gerucht | zelfstandig naamwoord
دليل | dalīl | bewijs | zelfstandig naamwoord
توقعت | twəqqəʿt | ik verwachtte | werkwoord
خمن | xəmmən | raad eens | werkwoord
على ما كانعرف | ʿla ma kanʿrəf | voor zover ik weet | uitdrukking
يحساب ليا | yəḥsāb liya | ik dacht (ten onrechte) dat | uitdrukking | | سحاب ليا;كايسحاب ليا
""")
gr = [
    gram("Een ladder van zeker naar onzeker",
        tabel(["Hoe zeker?", "Darija", "Nederlands"], [
            ["100%", "أكيد، بلا شك|ʾakīd, bla šəkk", "zeker, zonder twijfel"], ["90%", "باينة|bāyna", "dat zie je zo"], ["70%", "واقيلا|wāqīla", "waarschijnlijk, geloof ik"], ["50%", "يمكن، يقدر يكون|yəmkən, yəqdər ykūn", "misschien, zou kunnen"], ["10%", "ما كانضنش|ma kanḍənnš", "ik denk het niet"], ["0%", "مستحيل|mustaḥīl", "onmogelijk"]], [1]),
        waarom("In een gesprek weegt elke uitspraak. Zeg je te snel *zeker*, dan sta je later voor schut. Marokkanen zetten er graag een «واقيلا» voor: je helpt, maar je bent niet verantwoordelijk als het anders blijkt.")),
    gram("Waar zet je het neer?",
        vb("""واقيلا مشا للدار. | wāqīla mša l-d-dār. | Hij is waarschijnlijk naar huis.
يمكن يجي، ويمكن ما يجيش. | yəmkən yji, u yəmkən ma yjīš. | Misschien komt hij, misschien ook niet.
باينة عيانة. | bāyna ʿəyyāna. | Je ziet dat ze moe is."""),
        tekst("Het woord staat **vooraan** en de rest van de zin verandert niet. Alleen «يمكن» over de toekomst krijgt de kale vorm: *yəmkən yji*."),
        waarom("*Yəmkən* is zelf een werkwoord: *het is mogelijk (dat)*. Daarna volgt iets wat nog moet gebeuren, dus kaal. *Wāqīla* is een los woordje en trekt zich nergens iets van aan.")),
    gram("Ik dacht dat het zo was",
        vb("""يحساب ليا اليوم الجمعة! | yəḥsāb liya l-yūm j-jəmʿa! | Ik dacht dat het vandaag vrijdag was!
يحساب ليها راجلها ف الدار. | yəḥsāb līha rājəlha f d-dār. | Ze dacht dat haar man thuis was."""),
        tekst("«يحساب ليا» gebruik je als je je **vergiste**. De persoon zit in *liya, līk, līha…*"),
        waarom("Letterlijk: *het rekent zich voor mij*. Je hoofd maakte een rekensom en die klopte niet. Wil je zeggen dat je iets echt vindt, dan gebruik je een ander woord; dat komt in les 64.")),
    gram("Gesprek: waar is de baas?",
        vb("""المدير ما جاش اليوم. واش مريض؟ | l-mudīr ma jāš l-yūm. wāš mrīḍ? | De directeur is er vandaag niet. Is hij ziek?
الله أعلم. واقيلا عندو شي اجتماع. | ḷḷāhu ʾaʿlam. wāqīla ʿəndu ši jtimāʿ. | Geen idee. Hij heeft waarschijnlijk een vergadering.
سمعت بلي غادي يسد الشركة! | sməʿt bəlli ġādi ysədd š-šarika! | Ik heb gehoord dat hij het bedrijf gaat sluiten!
مستحيل! هادي غير إشاعة. واش عندك شي دليل؟ | mustaḥīl! hādi ġīr ʾišāʿa. wāš ʿəndək ši dalīl? | Onmogelijk! Dat is maar een gerucht. Heb je bewijs?
لا، ولكن باينة شي حاجة ماشي هي هاديك. | la, walākin bāyna ši ḥāja māši hiya hādīk. | Nee, maar je ziet dat er iets niet klopt.
ها هو جا! يحساب ليا مسافر! | hā huwa ja! yəḥsāb liya msāfər! | Daar is hij! Ik dacht dat hij op reis was!"""),
        letop("«ماشي هي هاديك» (*māši hiya hādīk*) is *niet zoals het hoort*. «بلي» (*dat*) leer je in de volgende les precies.")),
]
oef = [
    ("Woorden herkennen", [
        ko(MI, "أكيد | zeker\nواقيلا | waarschijnlijk\nمستحيل | onmogelijk\nباينة | dat is duidelijk\nبلا شك | zonder twijfel"),
        ko(V, "إشاعة | gerucht\nدليل | bewijs\nشك | twijfel\nمتأكد | zeker van iets\nتوقعت | ik verwachtte"),
        lu(MI, "الله أعلم", "Wat bedoelt deze persoon?", ["geen idee", "zeker weten", "dat mag niet"], "*God weet het.*"),
        mk(MI, "Welk woord is het **zekerst**?", ["بلا شك", "واقيلا", "يمكن"], "Zonder twijfel.", x="بلا شك"),
    ]),
    ("Hoe zeker?", [
        iv(MI, "___ نسا الموعد، ماشي من عادتو يتعطل.", "Hij is de afspraak waarschijnlijk vergeten, hij is nooit te laat.", ["واقيلا", "مستحيل", "خمن"], "Waarschijnlijk.", x="واقيلا"),
        iv(MI, "يمكن ___ غدا الشتا.", "Misschien regent het morgen.", ["تصب", "صبات", "كانت"], "Na «يمكن»: kale vorm.", x="يمكن"),
        iv(MI, "أنا ___ باللي شفتو ف السوق.", "Ik weet zeker dat ik hem op de markt heb gezien. (een man)", ["متأكد", "مؤكد", "مستحيل"], "Een persoon is «متأكد».", x="متأكد"),
        mk(MI, "Wat betekent «يحساب ليا نتا هولندي»?", ["Ik dacht dat je Nederlander was.", "Ik weet dat je Nederlander bent.", "Jij denkt dat ik Nederlander ben."], "Een vergissing.", x="يحساب ليا"),
        mk(MI, "Je collega is altijd vrolijk, maar vandaag zegt hij niets. Wat zeg je?", ["باينة وقعات ليه شي حاجة", "أكيد هو فرحان", "مستحيل يكون مقلق"], "Je ziet dat er iets is.", x="باينة"),
        lu(MI, "ما كانضنش غادي يجي", "Hoe groot is de kans dat hij komt?", ["klein", "groot", "honderd procent"], "*ma kanḍənnš*: ik denk het niet."),
    ]),
    ("Zinnen bouwen", [
        od(MI, "Ik dacht dat de winkel nog open was.", "يحساب ليا الحانوت مازال محلول.", "«يحساب ليا» vooraan."),
        od(MI, "Voor zover ik weet, wonen ze nog in Tanger.", "على ما كانعرف، مازال ساكنين ف طنجة.", "«على ما كانعرف» vooraan.", ["مازال ساكنين ف طنجة. على ما كانعرف،"]),
        lu(MI, "لابد يكون شي واحد شاف الشفار", "Wat denkt deze persoon?", ["Iemand moet de dief gezien hebben.", "Niemand heeft de dief gezien.", "De dief heeft iemand gezien."], "*lābudda ykūn*: het moet wel."),
    ]),
    ("Vertalen", [
        an(MI, "خمن شكون جا البارح!", "xəmmən škun ja l-bārəḥ!", ["raad eens wie {er /}gisteren {kwam/is gekomen/gekomen is/langskwam}", "raad eens wie {er /}gisteren {was/langs is gekomen}"], "«خمن»: raad eens.", x="خمن"),
        an(MI, "ما تيقش ف كلشي، يقدر يكون غير إشاعة.", "ma tīqš f kulši, yəqdər ykūn ġīr ʾišāʿa.", ["geloof niet alles{,/} het {kan/zou} {maar /gewoon /alleen maar /}een gerucht {zijn/kunnen zijn}", "vertrouw niet alles{,/} het {kan/zou} {maar /gewoon /alleen maar /}een gerucht {zijn/kunnen zijn}"], "«غير»: maar, slechts.", x="إشاعة"),
        na(MI, "Misschien komt hij morgen.", ["{يمكن/يقدر} {/هو }يجي غدا", "{واقيلا/يمكن} غادي يجي غدا", "يمكن غدا يجي"], "*yəmkən yji ġədda*.", x="يمكن"),
        na(MI, "Ik weet het niet zeker. (een man)", "{/أنا }{ماشي متأكد/ما متأكدش/ما متأكد}", "*māši mətʾəkkəd*.", x="متأكد"),
        na(MI, "Ik dacht dat hij ziek was.", "{يحساب ليا/سحاب ليا/كايسحاب ليا} {/هو }مريض", "*yəḥsāb liya mrīḍ*.", x="يحساب ليا"),
    ]),
    ("Zelf spreken", [spreek(MI, "Je buurman is al drie dagen niet gezien. Bedenk hardop zes verklaringen, van heel waarschijnlijk tot onmogelijk, en zeg bij elke hoe zeker je bent. Eindig met een vergissing.",
        """واقيلا مشا عند خوه لفاس. يقدر يكون مريض، ولكن ما كانضنش. | wāqīla mša ʿənd xūh l-Fās. yəqdər ykūn mrīḍ, walākin ma kanḍənnš. | Hij is waarschijnlijk naar zijn broer in Fes. Hij zou ziek kunnen zijn, maar ik denk het niet.
يحساب ليا مسافر، وهو كان غير ناعس! | yəḥsāb liya msāfər, u huwa kān ġīr nāʿəs! | Ik dacht dat hij op reis was, en hij sliep gewoon!""",
        ["Ik gebruikte minstens vijf treden van de ladder.", "Na *yəmkən* gebruikte ik de kale vorm.", "Ik gebruikte *yəḥsāb liya*.", "Ik gaf bij één verklaring een bewijs."],
        "Kijk een spannende film en zet hem halverwege stil. Wie heeft het gedaan? «واقيلا…»")]),
]
toets = [
    ko(MI, "يقدر يكون | het zou kunnen\nلابد | het moet wel\nالله أعلم | geen idee\nمؤكد | bevestigd\nشاك | twijfelend"),
    mk(MI, "Zet van zeker naar onzeker:", ["أكيد – واقيلا – يمكن", "يمكن – أكيد – واقيلا", "واقيلا – يمكن – أكيد"], "Zeker, waarschijnlijk, misschien.", x="أكيد"),
    mk(MI, "Welke vorm volgt op «يمكن» over morgen?", ["de kale vorm", "de verleden tijd", "*ka-*"], "«يمكن يجي».", x="يمكن"),
    mk(MI, "Wanneer zeg je «يحساب ليا»?", ["als je je vergiste", "als je iets zeker weet", "als je iets hoopt"], "De rekensom klopte niet.", x="يحساب ليا"),
    mk(MI, "Iemand vertelt een vreemd verhaal. Hoe vraag je om bewijs?", ["واش عندك شي دليل؟", "واش عندك شي شك؟", "واش عندك شي إشاعة؟"], "«دليل»: bewijs.", x="دليل"),
    lu(MI, "الخبار مؤكد، العرس تأجل", "Wat is er zeker?", ["De bruiloft is uitgesteld.", "De bruiloft gaat door.", "Er komt geen bruiloft."], "*tʾəjjəl*: uitgesteld."),
    lu(MI, "ما توقعتش يكون التمن غالي هاكدا", "Wat had deze persoon niet verwacht?", ["dat het zo duur zou zijn", "dat het zo goedkoop zou zijn", "dat het zo ver zou zijn"], "*ma twəqqəʿtš*."),
    iv(MI, "___ البنت ديالو، كايشبهو لبعضياتهم.", "Je ziet dat het zijn dochter is, ze lijken op elkaar.", ["باينة", "مستحيل", "خمن"], "Je ziet het zo.", x="باينة"),
    iv(MI, "يحساب ___ نتا ف الدار.", "Ze dacht dat je thuis was.", ["ليها", "ليا", "ليك"], "Zij: *līha*.", x="يحساب ليا"),
    od(MI, "Hij heeft waarschijnlijk de bus gemist.", "واقيلا مشا عليه الطوبيس.", "«مشا عليه»: voor zijn neus vertrokken."),
    an(MI, "بلا شك، هادي أحسن قهوة ف المدينة.", "bla šəkk, hādi ʾaḥsən qəhwa f l-mdīna.", ["zonder twijfel{,/} {is dit/dit is} {het beste café/de beste koffie} {van/in} de stad"], "«قهوة»: koffie of café.", x="بلا شك"),
    na(MI, "Onmogelijk!", "{/هادشي }{مستحيل/ما يمكنش/مايمكنش}", "*mustaḥīl!*", x="مستحيل"),
    na(MI, "Ze is waarschijnlijk op het werk.", "واقيلا {/هي }ف الخدمة", "*wāqīla f l-xədma*.", x="واقيلا"),
]
les(2, 6, "L63", "Misschien wel", "Zeggen hoe zeker je bent", ["zeggen hoe zeker of onzeker ik ben.", "gissen en om bewijs vragen.", "zeggen dat ik me vergiste."], wd, gr, oef, toets)

# ───────────────────────────── L64 ─────────────────────────────
wd = woorden(2, 6, "L64", """
كانضن بلي | kanḍənn bəlli | ik denk dat | uitdrukking | | كانظن بلي
بلي | bəlli | dat | voegwoord | | باللي;بللي
كايبان ليا | kaybān liya | het lijkt me, ik vind | uitdrukking | | كيبان ليا
ف نظري | f naḍari | in mijn ogen, volgens mij | uitdrukking | | فنظري
رأي | raʾy | mening | zelfstandig naamwoord | | راي
شنو بان ليك؟ | šnu bān līk? | wat vind je ervan? | uitdrukking
عندك الحق | ʿəndək l-ḥəqq | je hebt gelijk | uitdrukking
ما عندكش الحق | ma ʿəndəkš l-ḥəqq | je hebt geen gelijk | uitdrukking
متافق | məttāfəq | het ermee eens | bijvoeglijk naamwoord | | متفق
ماشي متافق | māši məttāfəq | het er niet mee eens | uitdrukking
بالعكس | b l-ʿəks | integendeel | bijwoord
من جيهة أخرى | mən jīha uxra | aan de andere kant | uitdrukking
مهم | muhimm | belangrijk | bijvoeglijk naamwoord
المهم | l-muhimm | in elk geval;het belangrijkste | uitdrukking
مفيد | mufīd | nuttig | bijvoeglijk naamwoord
ممل | mumill | saai | bijvoeglijk naamwoord
خطير | xaṭīr | gevaarlijk, ernstig | bijvoeglijk naamwoord
عادي | ʿādi | gewoon, normaal | bijvoeglijk naamwoord
كانفضل | kanfəḍḍəl | ik geef de voorkeur aan | werkwoord
قنعتيني | qnəʿtīni | je hebt me overtuigd | werkwoord
فرق | fərq | verschil | zelfstandig naamwoord
مبالغة | mubālaġa | overdrijving | zelfstandig naamwoord
""")
gr = [
    gram("Ik denk dat: kanḍənn bəlli",
        vb("""كانضن بلي المدينة حسن من البادية. | kanḍənn bəlli l-mdīna ḥsən mən l-bādya. | Ik denk dat de stad beter is dan het platteland.
كايبان ليا هاد الفيلم ممل. | kaybān liya had l-film mumill. | Ik vind deze film saai.
ف نظري، خاصنا نتسناو. | f naḍari, xəṣṣna ntsənnāw. | Volgens mij moeten we wachten."""),
        tabel(["Vorm", "Letterlijk", "Hoe klinkt het?"], [
            ["كانضن بلي|kanḍənn bəlli", "ik denk dat", "rustig, doordacht"], ["كايبان ليا|kaybān liya", "het verschijnt aan mij", "voorzichtig"], ["ف نظري|f naḍari", "in mijn blik", "duidelijk een mening"], ["كانضن لا|kanḍənn la", "ik denk van niet", "kort antwoord"]], [0]),
        waarom("«كايبان ليا» draait de rollen om: niet ik vind iets, het **komt zo op mij over**. Zo laat je ruimte voor een ander. In een gezelschap waar je mensen niet wilt kwetsen, is dat goud waard."),
        letop("Achter «بلي» blijft de zin gewoon staan. Het werkwoord schuift niet naar achteren.")),
    gram("Vragen naar een mening",
        vb("""شنو بان ليك ف هاد الدار؟ | šnu bān līk f had d-dār? | Wat vind je van dit huis?
آش كاتقولي نتي؟ | āš katqūli nti? | Wat zeg jij ervan? (tegen een vrouw)
واش متافق معايا؟ | wāš məttāfəq mʿāya? | Ben je het met me eens?"""),
        waarom("«بان» staat in de verleden tijd: *hoe kwam het op je over?* Je hebt het gezien, nu vraag ik naar de indruk. Over mensen kan het ook: «كيفاش بان ليك خطيبها؟» (*wat vond je van haar verloofde?*).")),
    gram("Eens, oneens en ertussenin",
        tabel(["Eens", "Half", "Oneens"], [
            ["عندك الحق|ʿəndək l-ḥəqq", "يمكن، ولكن…|yəmkən, walākin…", "ماشي متافق|māši məttāfəq"], ["تماما|tamāman", "على حساب|ʿla ḥsāb", "بالعكس!|b l-ʿəks!"], ["كلامك صحيح|klāmək ṣḥīḥ", "من جيهة أخرى…|mən jīha uxra…", "هادي مبالغة|hādi mubālaġa"]], [0, 1, 2]),
        tekst("Beleefd oneens zijn gaat in twee stappen: eerst een stukje gelijk geven, dan je eigen punt. «عندك الحق، ولكن…»"),
        waarom("Recht in iemands gezicht «لا!» zeggen kan onder vrienden, maar bij ouderen of onbekenden klinkt het bot. De kleine omweg via *je hebt gelijk, maar* houdt het gezellig."),
        letop("*Je hebt gelijk* is *je hebt het recht*: «عندك, عندو, عندها الحق».")),
    gram("Gesprek: stad of dorp?",
        vb("""كانضن بلي العيشة ف المدينة صعيبة. | kanḍənn bəlli l-ʿīša f l-mdīna ṣʿība. | Ik denk dat het leven in de stad zwaar is.
بالعكس! ف المدينة كلشي قريب. | b l-ʿəks! f l-mdīna kulši qrīb. | Integendeel! In de stad is alles dichtbij.
عندك الحق، ولكن الزحام والصداع… | ʿəndək l-ḥəqq, walākin z-zḥām u ṣ-ṣdāʿ… | Je hebt gelijk, maar de drukte en de herrie…
هادي مبالغة. الحومة ديالنا هانية. | hādi mubālaġa. l-ḥūma dyālna hānya. | Dat is overdreven. Onze buurt is rustig.
ف نظري، الدراري خاصهم الجردة والهوا. | f naḍari, d-drāri xəṣṣhum j-jərda u l-hwa. | Volgens mij hebben kinderen een tuin en frisse lucht nodig.
هنا معاك الحق. قنعتيني! المهم نكونو مجموعين. | hna mʿāk l-ḥəqq. qnəʿtīni! l-muhimm nkūnu məjmūʿīn. | Daar heb je gelijk in. Je hebt me overtuigd! Als we maar samen zijn."""),
        letop("«المهم» is een heerlijk stopwoord: *in elk geval, hoe dan ook*. Je rondt er een onderwerp mee af.")),
]
oef = [
    ("Woorden herkennen", [
        ko(ME, "رأي | mening\nفرق | verschil\nمهم | belangrijk\nمفيد | nuttig\nممل | saai"),
        ko(ME, "عندك الحق | je hebt gelijk\nبالعكس | integendeel\nمتافق | het ermee eens\nعادي | gewoon\nخطير | gevaarlijk"),
        lu(ME, "شنو بان ليك؟", "Wat hoor je?", ["Wat vind je ervan?", "Wat wil je?", "Wat zie je daar?"], "*šnu bān līk?*"),
        mk(ME, "Iemand overdrijft. Wat zeg je?", ["هادي مبالغة", "قنعتيني", "عندك الحق"], "*Dat is overdreven.*", x="مبالغة"),
    ]),
    ("Je mening geven", [
        iv(ME, "كانضن ___ الدارجة ساهلة.", "Ik denk dat Darija makkelijk is.", ["بلي", "إلا", "اللي"], "*Dat*: «بلي».", x="بلي"),
        iv(ME, "كايبان ___ عيانة.", "Ze lijkt me moe. / Ik vind dat ze moe is.", ["ليا", "معايا", "فيا"], "«بان» + «ليا».", x="كايبان ليا"),
        iv(ME, "كانفضل القهوة ___ أتاي.", "Ik drink liever koffie dan thee.", ["على", "من", "ف"], "«كانفضل X على Y».", x="كانفضل"),
        vh(ME, "Vervoeg in het heden: «ضن» (denken)", "denn", "ana nta huma", "*kanḍənn, katḍənn, kayḍənnu*."),
        mk(ME, "Hoe ben je **beleefd** oneens?", ["عندك الحق، ولكن…", "لا! غلط!", "ما كاتفهمش!"], "Eerst een beetje gelijk geven.", x="عندك الحق"),
        lu(ME, "أنا ماشي متافقة معاك ف هاد النقطة", "Wat zegt deze vrouw?", ["Ze is het op dit punt niet met je eens.", "Ze is het helemaal met je eens.", "Ze begrijpt dit punt niet."], "*māši məttāfqa*."),
    ]),
    ("Zinnen bouwen", [
        od(ME, "Volgens mij is er geen groot verschil.", "ف نظري، ما كاينش فرق كبير.", "«ف نظري» vooraan.", ["ما كاينش فرق كبير. ف نظري،"]),
        od(ME, "Ik denk dat je broer gelijk heeft.", "كانضن بلي خوك عندو الحق.", "Na «بلي» een gewone zin."),
        lu(ME, "الأنترنيت مفيد، ولكن من جيهة أخرى خطير للدراري", "Wat vindt deze persoon van internet?", ["nuttig, maar gevaarlijk voor kinderen", "saai en gevaarlijk", "nuttig voor kinderen"], "*mən jīha uxra*: aan de andere kant."),
    ]),
    ("Vertalen", [
        an(ME, "المهم هو الصحة، ماشي الفلوس.", "l-muhimm huwa ṣ-ṣəḥḥa, māši l-flūs.", ["{het belangrijkste is gezondheid/gezondheid is het belangrijkste/het belangrijkste is de gezondheid/wat telt is gezondheid}{,/} niet geld", "{het belangrijkste is gezondheid/gezondheid is het belangrijkste/het belangrijkste is de gezondheid}{,/} niet het geld"], "«المهم»: het belangrijkste.", x="المهم"),
        an(ME, "كايبان ليا خاصك ترتاح.", "kaybān liya xəṣṣək tərtāḥ.", ["{ik vind dat/het lijkt me dat/ik denk dat/volgens mij} {je/jij} {moet uitrusten/moet rusten}", "volgens mij moet {je/jij} {uitrusten/rusten}", "het lijkt me dat je {uit moet rusten/rust nodig hebt}", "ik vind dat je uit moet rusten"], "Voorzichtig advies.", x="كايبان ليا"),
        na(ME, "Je hebt gelijk. (tegen een man)", "{عندك/معاك} الحق", "*ʿəndək l-ḥəqq*.", x="عندك الحق"),
        na(ME, "Ik denk dat het duur is.", "{/أنا }{كانضن/كانظن} {بلي/باللي} {/هو }{غالي/غالية}", "*kanḍənn bəlli ġāli*.", x="كانضن بلي"),
        na(ME, "Wat vind je van dit huis? (tegen een man)", "{شنو/آش/كيفاش} {بان/كايبان} ليك {ف /}هاد الدار", "*šnu bān līk f had d-dār?*", x="شنو بان ليك؟"),
    ]),
    ("Zelf spreken", [spreek(ME, "Voer hardop een gesprek met jezelf over drie stellingen: *sociale media zijn slecht voor kinderen*, *je moet jong trouwen* en *Nederlands eten is saai*. Geef steeds eerst een mening, dan een tegenmening.",
        """كانضن بلي الماكلة الهولندية مملة. — بالعكس! واش عمرك كليتي السطامبوط؟ | kanḍənn bəlli l-makla l-hulandiyya mumilla. — b l-ʿəks! wāš ʿəmmrək klīti s-sṭambuṭ? | Ik denk dat Nederlands eten saai is. — Integendeel! Heb je ooit stamppot gegeten?
عندك الحق، ولكن كانفضل الطاجين. | ʿəndək l-ḥəqq, walākin kanfəḍḍəl ṭ-ṭājīn. | Je hebt gelijk, maar ik heb liever tajine.""",
        ["Ik gaf mijn mening op drie verschillende manieren.", "Ik was minstens twee keer beleefd oneens.", "Ik gebruikte *b l-ʿəks* en *mən jīha uxra*.", "Ik sloot af met *l-muhimm…*"],
        "Vraag in een gesprek zo vaak mogelijk «شنو بان ليك؟». Je oefent het luisteren en de ander voelt zich serieus genomen.")]),
]
toets = [
    ko(ME, "ف نظري | volgens mij\nمن جيهة أخرى | aan de andere kant\nقنعتيني | je hebt me overtuigd\nمبالغة | overdrijving\nالمهم | in elk geval"),
    mk(ME, "Welk woord is *dat* in \"ik denk dat\"?", ["بلي", "اللي", "داك"], "«بلي» verbindt een hele zin.", x="بلي"),
    mk(ME, "Wat is het verschil tussen «كايبان ليا» en «كانضن»?", ["«كايبان ليا» klinkt voorzichtiger", "«كايبان ليا» is verleden tijd", "«كايبان ليا» gebruik je alleen voor zien"], "*Het komt zo op mij over.*", x="كايبان ليا"),
    mk(ME, "Wat is het tegenovergestelde van «عندك الحق»?", ["ما عندكش الحق", "عندك الوقت", "معاك الحق"], "*Je hebt geen gelijk.*", x="ما عندكش الحق"),
    mk(ME, "Wat betekent «كانفضل نبقى ف الدار»?", ["Ik blijf liever thuis.", "Ik moet thuisblijven.", "Ik ben thuisgebleven."], "«كانفضل» + kale vorm.", x="كانفضل"),
    lu(ME, "كيفاش بان ليك الأستاذ الجديد؟ — معقول", "Wat vindt deze persoon van de leraar?", ["eerlijk en serieus", "streng", "saai"], "*məʿqūl*."),
    lu(ME, "هادشي عادي ف المغرب", "Wat wordt er gezegd?", ["Dat is normaal in Marokko.", "Dat is verboden in Marokko.", "Dat is belangrijk in Marokko."], "*ʿādi*: gewoon."),
    iv(ME, "مرتي ___ معايا، غادي نرحلو.", "Mijn vrouw is het met me eens, we gaan verhuizen.", ["متافقة", "متافق", "متافقين"], "Vrouw: *-a*.", x="متافق"),
    iv(ME, "كانضن بلي ___ غالية بزاف.", "Ik denk dat ze (de auto) erg duur is.", ["هي", "ليها", "اللي"], "Gewone zin na «بلي».", x="كانضن بلي"),
    vt(ME, "Zet «ضن» (denken) in de verleden tijd:", "denn", "ana huwa hna", "Dubbel eind: *ḍənnīt, ḍənn, ḍənnīna*."),
    od(ME, "Je hebt gelijk, maar het is een beetje gevaarlijk.", "عندك الحق، ولكن هادشي خطير شوية.", "Eerst gelijk geven."),
    na(ME, "Ik ben het er niet mee eens. (een man)", "{/أنا }{ماشي متافق/ما متافقش/ماشي متفق}{/ معاك}", "*māši məttāfəq*.", x="ماشي متافق"),
    na(ME, "Volgens mij is het belangrijk.", "{ف نظري/كايبان ليا/كانضن بلي}{،/} {/هادشي /هو }مهم", "*f naḍari, muhimm*.", x="ف نظري"),
]
les(2, 6, "L64", "Wat vind jij?", "Een mening geven en erop reageren", ["mijn mening geven, sterk of voorzichtig.", "het eens of beleefd oneens zijn.", "naar iemands mening vragen."], wd, gr, oef, toets)

# ───────────────────────────── H16 ─────────────────────────────
gr = [
    gram("Overzicht: drie soorten als",
        tabel(["Als", "Wanneer", "Voorbeeld"], [
            ["ملي|məlli", "het gebeurt zeker", "ملي نوصل|məlli nūṣəl"], ["إلا|īla", "het kan gebeuren", "إلا وصلت|īla wṣəlt"], ["كون|kūn", "het is niet zo", "كون وصلت|kūn wṣəlt"]], [0, 2]),
        waarom("Eén Nederlands woord, drie Darija-woorden. Vraag jezelf af: gebeurt het **zeker**, **misschien** of **niet**? *Als ik thuis ben, bel ik je* is «ملي», want thuis kom je wel.")),
    gram("Overzicht: ik denk, ik dacht, ik vind",
        tabel(["Nederlands", "Darija", "Let op"], [
            ["ik denk dat", "كانضن بلي|kanḍənn bəlli", "mening"], ["ik vind", "كايبان ليا|kaybān liya", "indruk"], ["ik dacht (fout)", "يحساب ليا|yəḥsāb liya", "vergissing"], ["ik denk na", "كانفكر|kanfəkkər", "nadenken"], ["ik denk aan", "كانفكر ف|kanfəkkər f", "aan iemand"]], [1]),
        waarom("Het Nederlandse *denken* is een kapstok waar van alles aan hangt. In het Darija heeft elke soort denken een eigen haakje. Kies je het goede, dan klink je meteen een stuk preciezer.")),
    gram("Een volledig gesprek",
        vb("""جاتني خدمة ف كازا. شنو بان ليك؟ | jātni xədma f Kāẓa. šnu bān līk? | Ik heb werk aangeboden gekregen in Casablanca. Wat vind je?
إلا كان الصالير مزيان، علاش لا؟ | īla kān ṣ-ṣālīr məzyān, ʿlāš la? | Als het salaris goed is, waarom niet?
مزيان، ولكن الكرا تما غالي. ماشي متأكد. | məzyān, walākin l-kra təmma ġāli. māši mətʾəkkəd. | Goed, maar de huur is daar hoog. Ik weet het niet zeker.
كون كنت ف بلاصتك، كون مشيت. واقيلا ما غاديش تجي فرصة أخرى. | kūn kunt f blāṣtək, kūn mšīt. wāqīla ma ġādīš tji furṣa uxra. | Als ik jou was, zou ik gaan. Waarschijnlijk komt er geen andere kans.
عندك الحق. وإلا ما عجبنيش الحال، نرجع. | ʿəndək l-ḥəqq. u īla ma ʿjəbnīš l-ḥāl, nərjəʿ. | Je hebt gelijk. En als het me niet bevalt, kom ik terug.
المهم ما تندمش من بعد وتقول: كون غير مشيت! | l-muhimm ma təndəmš mən bəʿd u tqūl: kūn ġīr mšīt! | Als je later maar geen spijt krijgt en zegt: was ik maar gegaan!"""),
        letop("Zeven zinnen, en alle onderwerpen van dit blok zitten erin. Speel het gesprek na en verander Casablanca in jouw eigen twijfel.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "خطة | plan\nجزيرة | eiland\nدليل | bewijs\nفرق | verschil\nشرط | voorwaarde"),
        ko(ME, "غني | rijk\nمفيد | nuttig\nممل | saai\nمستحيل | onmogelijk\nعادي | gewoon"),
        lu(ME, "على ما كانعرف، عندو الحق", "Wat hoor je?", ["Voor zover ik weet, heeft hij gelijk.", "Ik weet zeker dat hij gelijk heeft.", "Hij weet dat ik gelijk heb."], "*ʿla ma kanʿrəf*."),
        mk(V, "Je hebt iets niet gedaan en baalt daarvan. Welk woord hoort daarbij?", ["ندمت", "تبرعت", "خمن"], "Spijt.", x="ندمت"),
    ]),
    ("Welk als?", [
        iv(AL, "___ جا كريم، قول ليه يتسناني.", "Als Karim komt (misschien), zeg hem dat hij op me wacht.", ["إلا", "كون", "باش"], "Het kan: «إلا».", x="إلا"),
        iv(ZO, "___ كنت طير، كون طرت عندك.", "Als ik een vogel was, zou ik naar je toe vliegen.", ["كون", "إلا", "ملي"], "Het is niet zo: «كون».", x="كون"),
        mk(AL, "\"Als ik vanavond thuiskom, kook ik.\" Welk woord?", ["ملي", "كون", "كون غير"], "Je komt zeker thuis: «ملي».", x="ملي"),
        mk(MI, "\"Ik dacht dat je getrouwd was.\" Welke vorm?", ["يحساب ليا", "كانضن بلي", "كانفكر ف"], "Een vergissing.", x="يحساب ليا"),
        vh(ME, "Vervoeg in het heden: «فكر» (nadenken)", "fekker", "ana hiya hna", "*kanfəkkər, katfəkkər, kanfəkkru*."),
    ]),
    ("Zinnen bouwen", [
        od(AL, "Als je het niet begrijpt, vraag het me.", "إلا ما فهمتيش، سولني.", "«إلا ما» + verleden.", ["سولني. إلا ما فهمتيش،"]),
        od(ME, "Ik denk dat we de trein moeten nemen.", "كانضن بلي خاصنا ناخدو التران.", "Na «بلي» een gewone zin."),
        lu(ZO, "كون غير بقينا ف الدار، الفيلم كان ممل", "Wat vindt deze persoon?", ["Waren we maar thuisgebleven.", "Laten we thuisblijven.", "De film was leuk."], "*kūn ġīr*: spijt."),
    ]),
    ("Vertalen", [
        an(MI, "يمكن عندك الحق، ولكن ما متأكدش.", "yəmkən ʿəndək l-ḥəqq, walākin ma mətʾəkkədš.", ["misschien heb je gelijk{,/} maar ik weet het niet zeker", "misschien heb je gelijk{,/} maar ik ben {niet zeker/er niet zeker van}"], "*Ma … š* om het bijvoeglijk naamwoord.", x="متأكد"),
        an(ZO, "كون ما كانتش الشتا، كون مشينا نتمشاو.", "kūn ma kānətš š-šta, kūn mšīna ntməššāw.", ["als het niet {regende/had geregend}{,/} {zouden we gaan wandelen/waren we gaan wandelen/gingen we wandelen/zouden we zijn gaan wandelen}"], "«نتمشاو»: wandelen.", x="كون"),
        na(AL, "Als het duur is, koop ik het niet.", "إلا كان غالي{،/} {/أنا }{ما نشريهش/ما غاديش نشريه/ما غانشريهش}", "*īla kān ġāli, ma nəšrīhš*.", x="إلا كان"),
        na(ME, "Ik vind het saai.", "{كايبان ليا ممل/كايبان ليا هادشي ممل/ف نظري ممل/كانضن بلي ممل}", "*kaybān liya mumill*.", x="ممل"),
        na(MI, "Ze komt waarschijnlijk niet.", "واقيلا {ما غاديش تجي/ما تجيش/ما غاتجيش}", "*wāqīla ma ġādīš tji*.", x="واقيلا"),
    ]),
    ("Zelf spreken", [spreek(ME, "Neem hardop een grote beslissing: verhuizen, ander werk of een reis. Noem voorwaarden, dromen, twijfels, twee meningen van anderen en je eigen conclusie.",
        """كانفكر نرحل للمغرب. إلا لقيت خدمة، غادي نمشي العام الجاي. | kanfəkkər nərḥəl l-l-məġrib. īla lqīt xədma, ġādi nəmši l-ʿām j-jāy. | Ik denk erover naar Marokko te verhuizen. Als ik werk vind, ga ik volgend jaar.
ختي ماشي متافقة. كاتقول بلي غادي نتوحش العائلة. | xti māši məttāfqa. katqūl bəlli ġādi nətwəḥḥəš l-ʿāʾila. | Mijn zus is het er niet mee eens. Ze zegt dat ik de familie ga missen.""",
        ["Ik gebruikte *īla*, *kūn* en *məlli*.", "Ik zei hoe zeker ik was.", "Ik noemde twee meningen van anderen.", "Ik eindigde met een conclusie."],
        "Een gesprek met jezelf is de beste repetitie. Doe het tijdens het fietsen of de afwas.")]),
]
toets = [
    ko(V, "نزهة | uitstapje\nقصر | paleis\nإشاعة | gerucht\nرأي | mening\nمضمون | zeker"),
    mk(AL, "Welk *als* past bij \"Als ik jou was\"?", ["كون", "إلا", "ملي"], "Het is niet zo.", x="كون"),
    mk(AL, "Wat betekent «سير دابا وإلا بقا هنا»?", ["Ga nu, of anders blijf je hier.", "Ga nu als je hier wilt blijven.", "Blijf hier en ga later."], "«وإلا»: of anders.", x="وإلا"),
    mk(MI, "Je weet echt niet waar hij is. Wat zeg je?", ["الله أعلم", "باينة", "أكيد"], "*God weet het.*", x="الله أعلم"),
    mk(ME, "Wat betekent «شنو الفرق بيناتهم؟»?", ["Wat is het verschil tussen hen?", "Wat is hun mening?", "Wat is belangrijk voor hen?"], "«بيناتهم»: tussen hen.", x="فرق"),
    lu(AL, "إلا كنتو متافقين، نوقعو غدا", "Wanneer tekenen ze?", ["morgen, als iedereen het eens is", "vandaag, als iedereen het eens is", "morgen, in elk geval"], "*nwəqqʿu ġədda*: we tekenen morgen."),
    lu(MI, "يحساب ليا القهوة فابور!", "Wat was de vergissing?", ["De koffie was niet gratis.", "De koffie was niet lekker.", "Het café was dicht."], "*fābūr*: gratis."),
    iv(ZO, "كون ___ ليا، كون جيت نعاونك.", "Als je het me had gezegd, was ik je komen helpen.", ["قلتي", "تقول", "كاتقول"], "Verleden tijd na «كون».", x="كون"),
    iv(ME, "جداتي كاتضن ___ الأنترنيت خطير.", "Oma denkt dat internet gevaarlijk is.", ["بلي", "إلا", "باش"], "*Dat*: «بلي».", x="بلي"),
    vt(ME, "Zet «فكر» (nadenken) in de verleden tijd:", "fekker", "ana hiya huma", "*fəkkərt, fəkkrat, fəkkru*."),
    vh(ME, "Vervoeg in het heden: «ختار» (kiezen)", "khtar", "ana nti huma", "*kanxtār, katxtāri, kayxtāru*."),
    od(AL, "Als we geen tent hebben, slapen we in een hotel.", "إلا ما كانتش عندنا خيمة، ننعسو ف أوطيل.", "«خيمة» is vrouwelijk: *kānət*.", ["ننعسو ف أوطيل. إلا ما كانتش عندنا خيمة،"]),
    an(ME, "ف نظري، الوقت أهم من الفلوس.", "f naḍari, l-wəqt ʾahəmm mən l-flūs.", ["{volgens mij is tijd/in mijn ogen is tijd/ik vind tijd/naar mijn mening is tijd} belangrijker dan geld"], "«أهم»: belangrijker.", x="ف نظري"),
    na(ZO, "Als ik geld had, zou ik reizen.", "كون {كان عندي الفلوس/كانو عندي الفلوس/عندي الفلوس}{،/} كون سافرت", "*kūn kān ʿəndi l-flūs, kūn safərt*.", x="كون"),
]
les(2, 6, "H16", "Herhaling blok 16", "Voorwaarden en meningen", ["de drie soorten *als* uit elkaar houden.", "zeggen wat ik denk, vind of ten onrechte dacht.", "een beslissing bespreken met voors en tegens."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 61 tot en met 64 in je flashcards.")
