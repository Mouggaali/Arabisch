"""Darija, jaar 2 periode 7 blok 21: L81 t/m L84, H21 en PT7.  Gebruik: py tools/darija/p7_blok21.py (na werkwoorden_p7.py)"""
from dlib import *
tags(da_migratie="Migratie en familie: hoelang al", da_pech="Verkeer en pech: oorzaak en gevolg", da_spreekwoorden="Spreekwoorden", da_interview="Een interview houden en verslaan")
V, D, LE, LU, VE, VR, KA, BI, VO, NO, AL, ZO, DV, HM, GR, BR, FE = "da-woorden", "da-gesprek", "da-lezen", "da-luisteren", "da-vertellen", "da-vroeger", "da-kaal", "da-bijzin", "da-volgorde", "da-nog", "da-als", "da-zou", "da-doorvertellen", "da-hammam", "da-geboorte-rouw", "da-bruiloft", "da-feesten"
KE, PL, SP, FI, NA_ = "da-keuken", "da-platteland", "da-sport", "da-film", "da-nadruk"
MG, PE, SW, IN = "da-migratie", "da-pech", "da-spreekwoorden", "da-interview"

# ───────────────────────────── L81 ─────────────────────────────
wd = woorden(2, 7, "L81", """
هجرة | hijra | migratie, emigratie | zelfstandig naamwoord
هاجر | hājər | hij emigreerde | werkwoord
مهاجر | muhājir | migrant | zelfstandig naamwoord
الخارج | l-xārij | het buitenland | zelfstandig naamwoord
لبلاد | l-blād | het land van herkomst, 'thuis' | zelfstandig naamwoord | Zo noemen Marokkanen in Europa Marokko. | البلاد
ولاد لبلاد | wlād l-blād | landgenoten | uitdrukking | | ولاد البلاد
الجالية | l-jālya | de gemeenschap in het buitenland | zelfstandig naamwoord
الزمگرة | z-zmāgra | Marokkanen uit het buitenland | zelfstandig naamwoord (meervoud) | Van het Franse *immigrés*. Kan spottend klinken. | الزماگرية
والف | wālf | gewend | bijvoeglijk naamwoord | Vrouw: «والفة» (*wālfa*).
كانولف | kanwəlləf | ik wen | werkwoord
الجنسية المزدوجة | l-jinsiyya l-muzdawija | de dubbele nationaliteit | uitdrukking
الإقامة | l-ʾiqāma | de verblijfsvergunning | zelfstandig naamwoord
الستينات | s-səttīnāt | de jaren zestig | zelfstandig naamwoord (meervoud)
الجيل الأول | l-jīl l-ʾuwwəl | de eerste generatie | uitdrukking
الجيل الثاني | l-jīl t-tāni | de tweede generatie | uitdrukking | | الجيل التاني
حفاد | ḥfād | kleinkinderen | zelfstandig naamwoord (meervoud)
جدور | judūr | wortels, afkomst | zelfstandig naamwoord (meervoud) | | جذور
لغة الأم | luġat l-ʾumm | moedertaal | uitdrukking
عنصرية | ʿunṣuriyya | racisme | zelfstandig naamwoord
اندماج | indimāj | integratie | zelfstandig naamwoord
كانتقاعد | kantqāʿəd | ik ga met pensioen | werkwoord
رجعة | rəjʿa | terugkeer | zelfstandig naamwoord
وليداتي | wlīdāti | mijn (lieve) kinderen | zelfstandig naamwoord (meervoud)
بين جوج بلدان | bīn jūj buldān | tussen twee landen | uitdrukking
""")
gr = [
    gram("Al zo lang: hādi … u āna …",
        vb("""هادي عشرين عام وأنا ساكن ف هولندا. | hādi ʿəšrīn ʿām u āna sākən f hulanda. | Ik woon al twintig jaar in Nederland.
هادي ساعة وحنا كانتسناوك! | hādi sāʿa u ḥna kantsənnāwk! | We wachten al een uur op je!"""),
        tabel(["Bouwsteen", "Darija", "Nederlands"], [
            ["hoelang", "هادي عامين|hādi ʿāmayn", "het is twee jaar"], ["en wie", "وهي|u hiya", "en zij"], ["wat nog loopt", "كاتقرا|katqra", "studeert"], ["samen", "هادي عامين وهي كاتقرا|hādi ʿāmayn u hiya katqra", "ze studeert al twee jaar"]], [1]),
        waarom("Letterlijk: *dit is twintig jaar **en ik** woon*. Je zet eerst de klok neer en dan het plaatje dat al die tijd doorloopt. Omdat het nog steeds zo is, gebruik je het **heden** of een deelwoord, nooit de verleden tijd.")),
    gram("Geleden of al? Let op de tijd",
        tabel(["Darija", "Nederlands", "Tijd"], [
            ["هادي عام باش مشيت|hādi ʿām bāš mšīt", "ik ging een jaar geleden", "verleden: één keer"], ["هادي عام وأنا كانمشي|hādi ʿām u āna kanmši", "ik ga al een jaar", "heden: loopt door"], ["هادي عام ما مشيت|hādi ʿām ma mšīt", "ik ben al een jaar niet geweest", "ma + verleden"]], [0]),
        waarom("«هادي عام» is steeds hetzelfde; het werkwoord erachter beslist. Verleden tijd: het is **klaar**, dus *geleden*. Heden: het **loopt**, dus *al*. Je hoort het verschil pas aan het eind, dus luister de zin uit.")),
    gram("Praten over twee landen",
        vb("""هنا كايقولو ليا المغربي، وتما كايقولو ليا الهولندي. | hna kayqūlu liya l-məġribi, u təmma kayqūlu liya l-hulandi. | Hier noemen ze me de Marokkaan en daar de Nederlander.
با جا ف السبعينات باش يخدم عامين، وبقا حياتو كلها. | bba ja f s-səbʿīnāt bāš yəxdəm ʿāmayn, u bqa ḥyātu kullha. | Mijn vader kwam in de jaren zeventig om twee jaar te werken en bleef zijn hele leven."""),
        waarom("Die twee zinnen hoor je in bijna elke Marokkaans-Nederlandse familie. Wie ze kan zeggen en begrijpen, kan met opa en oma praten over wat er echt toe doet."),
        letop("«لبلاد» met lidwoord is altijd **het** land: Marokko. *We gaan van de zomer naar huis*: «غادي نهبطو للبلاد».")),
    gram("Gesprek: opa vertelt",
        vb("""جدي، شحال هادي ونتا ف هولندا؟ | jəddi, šḥāl hādi u nta f hulanda? | Opa, hoelang woon je al in Nederland?
هادي كتر من خمسين عام. جيت ف الباطو، بڤاليز وحدة. | hādi ktər mən xəmsīn ʿām. jīt f l-bāṭu, b-vālīz wəḥda. | Al meer dan vijftig jaar. Ik kwam met de boot, met één koffer.
وكيفاش كانت الأيام اللولة؟ | u kīfāš kānət l-ʾiyyām l-luwwla? | En hoe waren de eerste dagen?
صعاب. البرد، وما كنتش كانفهم حتى كلمة! | ṣʿāb. l-bərd, u ma kuntš kanfhəm ḥtta kəlma! | Zwaar. De kou, en ik begreep geen woord!
عمرك ما فكرتي ترجع؟ | ʿəmmrək ma fəkkərti tərjəʿ? | Heb je er nooit aan gedacht terug te gaan?
كل عام كنت كانقول: العام الجاي. ولكن وليداتي وحفادي هنا. | kul ʿām kunt kanqūl: l-ʿām j-jāy. walākin wlīdāti u ḥfādi hna. | Elk jaar zei ik: volgend jaar. Maar mijn kinderen en kleinkinderen zijn hier."""),
        letop("Opname maken? Vraag eerst: «واش ممكن نسجلك؟» (*mag ik je opnemen?*). In les 84 doe je dat echt.")),
]
oef = [
    ("Woorden herkennen", [
        ko(MG, "هجرة | migratie\nالخارج | het buitenland\nحفاد | kleinkinderen\nجدور | wortels\nباطو | veerboot"),
        ko(MG, "والف | gewend\nمهاجر | migrant\nعنصرية | racisme\nرجعة | terugkeer\nالإقامة | de verblijfsvergunning"),
        lu(MG, "هادي سيمانة وأنا مريض", "Wat hoor je?", ["Ik ben al een week ziek.", "Ik was een week geleden ziek.", "Ik ben over een week beter."], "Het loopt nog: *al*."),
        mk(MG, "Wat bedoelt een Marokkaan in Nederland met «لبلاد»?", ["Marokko", "Nederland", "het platteland"], "*Het* land.", x="لبلاد"),
    ]),
    ("Al of geleden", [
        iv(MG, "هادي تلت سنين وأنا ___ الدارجة.", "Ik leer al drie jaar Darija.", ["كانتعلم", "تعلمت", "نتعلم"], "Loopt nog: heden."),
        iv(MG, "هادي شهر باش ___ ف البرطمة الجديدة.", "We zijn een maand geleden in het nieuwe appartement gaan wonen.", ["سكنا", "كانسكنو", "ساكنين"], "Eén moment: verleden.", x="برطمة"),
        iv(MG, "هادي عام ما ___ جداتي.", "Ik heb mijn oma al een jaar niet gezien.", ["شفت", "كانشوف", "نشوف"], "«ما» + verleden.", x="جداتي"),
        mk(MG, "Wat betekent «هادي نص ساعة وهو كايهضر»?", ["Hij praat al een half uur.", "Hij praatte een half uur geleden.", "Hij gaat een half uur praten."], "«وهو» + heden: al.", x="ساعة"),
        mk(MG, "Hoe vraag je hoelang iemand hier al woont?", ["شحال هادي ونتا ساكن هنا؟", "فوقاش غادي تسكن هنا؟", "علاش سكنتي هنا؟"], "*Hoelang is het, en jij woont hier?*"),
        lu(MG, "مازال ما والفت البرد", "Wat zegt deze persoon?", ["Ik ben nog niet gewend aan de kou.", "Ik hou van de kou.", "Het is nog niet koud."], "*ma wālft*."),
    ]),
    ("Zinnen bouwen", [
        od(MG, "Mijn ouders zijn al veertig jaar getrouwd.", "هادي ربعين عام والواليدين مزوجين.", "Klok, *en*, plaatje."),
        od(MG, "Mijn opa kwam om te werken en bleef hier.", "جدي جا باش يخدم وبقا هنا.", "Doel + vervolg."),
        lu(MG, "الجيل الأول كان كايحلم بالرجعة", "Waar droomde de eerste generatie van?", ["van teruggaan", "van een groot huis", "van een pensioen"], "*r-rəjʿa*: de terugkeer."),
    ]),
    ("Vertalen", [
        an(MG, "هادي عشر سنين وحنا بين جوج بلدان.", "hādi ʿəšr snīn u ḥna bīn jūj buldān.", ["{we/wij} {leven/zitten/wonen} al tien jaar tussen twee landen", "al tien jaar {leven/zitten/wonen} {we/wij} tussen twee landen", "{we/wij} {leven/zitten/wonen} tien jaar tussen twee landen"], "*Al*: het loopt nog.", x="بين جوج بلدان"),
        an(MG, "ولادي كايفهمو الدارجة، ولكن كايجاوبو بالهولندية.", "wlādi kayfəhmu d-dārija, walākin kayjāwbu b l-hulandiyya.", ["mijn kinderen {begrijpen/verstaan} {/het }Darija{,/} maar {antwoorden/ze antwoorden} in het Nederlands"], "Een heel bekend verhaal.", x="ولادي"),
        na(MG, "Ik woon al vijf jaar hier. (een man)", "هادي خمس سنين {وأنا/وانا} {ساكن/كانسكن/عايش} هنا", "*hādi xəms snīn u āna sākən hna*."),
        na(MG, "Ik ben het gewend. (een man)", "{/أنا }{والف/والفت/ولفت}", "*wālf* of *wālft*.", x="والف"),
        na(MG, "Mijn opa emigreerde.", "جدي هاجر", "*jəddi hājər*.", x="هاجر"),
    ]),
    ("Zelf spreken", [spreek(MG, "Vertel hardop het verhaal van iemand die van land wisselde: een opa, een buurvrouw, een collega of jijzelf. Wanneer, waarom, hoe, wat was moeilijk, en hoelang al? Gebruik *hādi … u …* minstens vier keer.",
        """جارتي جات من سوريا. هادي ست سنين وهي ساكنة حدانا. | jārti jāt mən Sūrya. hādi sətt snīn u hiya sākna ḥdāna. | Mijn buurvrouw komt uit Syrië. Ze woont al zes jaar naast ons.
ف الأول كانت كاتبكي بزاف، ودابا هي اللي كاتعاون الناس الجداد. | f l-ʾuwwəl kānət katbki bəzzāf, u dāba hiya lli katʿāwən n-nās j-jdād. | In het begin huilde ze veel, en nu is zij degene die nieuwkomers helpt.""",
        ["Ik gebruikte *hādi … u …* met het heden.", "Ik gebruikte *hādi … bāš* met het verleden.", "Ik vertelde wat moeilijk was en wat er veranderde.", "Ik gebruikte minstens zes nieuwe woorden."],
        "Vraag een oudere Marokkaan in je buurt naar zijn eerste dag in Nederland. Neem de tijd en luister.")]),
]
toets = [
    ko(MG, "الجالية | de gemeenschap in het buitenland\nلغة الأم | moedertaal\nالجيل الأول | de eerste generatie\nالجنسية المزدوجة | de dubbele nationaliteit\nاندماج | integratie"),
    mk(MG, "«هادي عامين وأنا كانتسنى». Wacht deze persoon nog?", ["ja", "nee", "dat weet je niet"], "Heden: het loopt nog."),
    mk(MG, "«هادي عامين باش تلاقينا». Wat betekent dat?", ["We hebben elkaar twee jaar geleden ontmoet.", "We zien elkaar al twee jaar.", "We zien elkaar over twee jaar."], "Verleden: geleden."),
    mk(MG, "Welke vorm komt er na «هادي عام وهي»?", ["كاتقلب على خدمة", "قلبات على خدمة", "تقلب على خدمة"], "Loopt door: *ka-*."),
    mk(MG, "Wie zijn «ولاد لبلاد»?", ["landgenoten", "kinderen van het platteland", "kleinkinderen"], "Mensen uit hetzelfde land.", x="ولاد لبلاد"),
    lu(MG, "با غادي يتقاعد العام الجاي ويرجع للمغرب", "Wat gaat zijn vader doen?", ["met pensioen en terug naar Marokko", "in Marokko gaan werken", "volgend jaar op bezoek komen"], "*ytqāʿəd*: met pensioen."),
    lu(MG, "هادي خمسطاشر يوم وحنا كاندورو على برطمة", "Hoelang zoeken ze al?", ["vijftien dagen", "vijf dagen", "vijftig dagen"], "*xəmsṭāš*."),
    iv(MG, "هادي ساعتين ___ كانعيط ليك!", "Ik bel je al twee uur!", ["وأنا", "باش", "ما"], "«و» + wie."),
    iv(MG, "شوية بشوية غادي ___ الجو.", "Beetje bij beetje zul je aan het weer wennen.", ["تولف", "ولفتي", "كاتولف"], "Toekomst: kaal.", x="كانولف"),
    vt(MG, "Zet «هاجر» (emigreren) in de verleden tijd:", "hajer", "ana hiya huma", "*hājərt, hājrat, hājru*."),
    od(MG, "We gaan elke zomer met de boot naar Marokko.", "كل صيف كانمشيو للمغرب ف الباطو.", "Gewoonte.", ["كانمشيو للمغرب ف الباطو كل صيف.", "كل صيف كانمشيو ف الباطو للمغرب."]),
    an(MG, "جداتي عمرها ما ولفات البرد ديال هولندا.", "jəddāti ʿəmmərha ma wəllfat l-bərd dyāl hulanda.", ["mijn {oma/grootmoeder} is nooit {gewend geraakt/gewend} aan de {kou van Nederland/kou in Nederland/Nederlandse kou}", "mijn {oma/grootmoeder} heeft nooit aan de {kou van Nederland/kou in Nederland/Nederlandse kou} kunnen wennen"], "«عمرها ما»: nooit.", x="كانولف"),
    na(MG, "Hoelang ben je al hier? (tegen een man)", "شحال هادي {ونتا/وانت/وانتا/و نتا} هنا", "*šḥāl hādi u nta hna?*"),
]
les(2, 7, "L81", "Migratie en familie", "Leven tussen twee landen", ["vertellen hoelang iets al duurt.", "*al* en *geleden* uit elkaar houden.", "over migratie en familie praten."], wd, gr, oef, toets)

# ───────────────────────────── L82 ─────────────────────────────
wd = woorden(2, 7, "L82", """
على ود | ʿla wədd | vanwege, voor | voorzetsel
السبة | s-səbba | de aanleiding, de reden | zelfstandig naamwoord
بسباب | b-sbāb | door (toedoen van) | voorzetsel
بالعاني | b l-ʿāni | expres | bijwoord
بيرمي | pirmi | rijbewijs | zelfstandig naamwoord | Uit het Frans (*permis*). | بيرميس
مخالفة | muxālafa | boete, bekeuring | zelfstandig naamwoord | | بروصي
سرعة | surʿa | snelheid | zelfstandig naamwoord
رادار | radār | flitser | zelfstandig naamwoord
أوطوروط | uṭurūṭ | snelweg | zelfstandig naamwoord | Uit het Frans (*autoroute*). | لوطوروت
الفران ديال الطوموبيل | l-frān dyāl ṭ-ṭumubīl | de rem van de auto | uitdrukking | Uit het Frans (*frein*).
السمطة | s-səmṭa | de gordel, riem | zelfstandig naamwoord
البطري | l-baṭri | de accu | zelfstandig naamwoord | Uit het Frans (*batterie*). | لاباطري
المازوط | l-māzūṭ | diesel | zelfstandig naamwoord
ليصانص | liṣānṣ | benzine | zelfstandig naamwoord | Uit het Frans (*essence*).
محطة البنزين | məḥəṭṭət l-banzīn | tankstation | uitdrukking | | ستاسيون
الديباناج | d-dibānāj | de sleepdienst | zelfstandig naamwoord | Uit het Frans (*dépannage*).
لاصورانص | la-ṣuranṣ | de verzekering | zelfstandig naamwoord | Uit het Frans (*assurance*).
وقف ليا | wqəf liya | hij viel stil, begaf het (motor) | uitdrukking
دخل ف | dxəl f | hij botste op | uitdrukking
زلق | zləq | hij gleed uit | werkwoord
كانتجاوز | kantjāwəz | ik haal in | werkwoord | | كاندوبل
جاب الله | jāb ḷḷāh | gelukkig | uitdrukking
""")
gr = [
    gram("Waarom? Vanwege …",
        vb("""تعطلت على ود الزحام. | tʿəṭṭəlt ʿla wədd z-zḥām. | Ik was te laat vanwege de drukte.
وقعات الكسيدة بسباب السرعة. | wəqʿat l-ksīda b-sbāb s-surʿa. | Het ongeluk gebeurde door de snelheid.
جيت غير على ودك. | jīt ġīr ʿla wəddək. | Ik ben alleen voor jou gekomen."""),
        tabel(["Woord", "Daarna", "Nederlands"], [
            ["حيت|ḥīt", "een hele zin", "omdat"], ["على ود|ʿla wədd", "een ding of persoon", "vanwege, voor"], ["بسباب|b-sbāb", "een oorzaak, vaak iets slechts", "door"]], [0]),
        waarom("Achter «حيت» staat een werkwoord, achter «على ود» en «بسباب» niet. Vergelijk *omdat het regende* en *vanwege de regen*. Kies dus eerst: heb ik een zin of een ding?")),
    gram("Daarom: van gevolg naar oorzaak en terug",
        vb("""البطري كان ميت، داكشي علاش ما قدرتش نجي. | l-baṭri kān miyyət, dākši ʿlāš ma qdərtš nji. | De accu was leeg, daarom kon ik niet komen.
ما قدرتش نجي حيت البطري كان ميت. | ma qdərtš nji ḥīt l-baṭri kān miyyət. | Ik kon niet komen omdat de accu leeg was."""),
        waarom("Dezelfde twee feiten, twee volgordes. Met «داكشي علاش» vertel je zoals het gebeurde: eerst de oorzaak, dan het gevolg. Dat klinkt als een **verhaal**. Met «حيت» geef je een **antwoord** op *waarom?*."),
        letop("«داكشي علاش» is letterlijk *dat-ding waarom*. Vlak uitgesproken klinkt het als één woord: *dākšʿlāš*.")),
    gram("Een ongeluk uitleggen",
        vb("""كنت كانسوق بشوية، وفجأة دخل فيا واحد الموطور. | kunt kansūq b-šwiyya, u fəjʾa dxəl fiya wāḥəd l-muṭūr. | Ik reed rustig en plotseling botste er een brommer op me.
ماشي بالعاني. زلق بسباب الشتا. | māši b l-ʿāni. zləq b-sbāb š-šta. | Het was niet expres. Hij gleed uit door de regen."""),
        waarom("Bij een voorval willen politie en verzekering drie dingen weten: **wat was aan de gang** (*kunt kan-*), **wat gebeurde er** (verleden) en **waardoor** (*b-sbāb*). Hou die volgorde aan en je verhaal is meteen helder.")),
    gram("Gesprek: langs de snelweg",
        vb("""السلام عليكم. الطوموبيل وقفات ليا ف الأوطوروط! | s-salāmu ʿlīkum. ṭ-ṭumubīl wəqfat liya f l-uṭurūṭ! | Goedendag. Mijn auto is stilgevallen op de snelweg!
فين نتا بالضبط؟ | fīn nta b ḍ-ḍəbṭ? | Waar bent u precies?
قريب من الخرجة د القنيطرة. ما بغاتش تخدم. | qrīb mən l-xərja d l-Qniṭra. ma bġātš təxdəm. | Bij de afslag Kenitra. Hij wil niet starten.
واش فيها المازوط؟ | wāš fīha l-māzūṭ? | Zit er diesel in?
درت ليها ليصانص بالغلط… | dərt līha liṣānṣ b l-ġalaṭ… | Ik heb er per ongeluk benzine in gedaan…
آه! داكشي علاش. ما تخدمهاش! غادي نصيفطو ليك الديباناج. | āh! dākši ʿlāš. ma txəddəmhāš! ġādi nṣīfṭu līk d-dibānāj. | Ah! Dat is de reden. Niet starten! We sturen de sleepdienst."""),
        letop("Alarmnummers in Marokko: **19** (politie in de stad), **177** (gendarmerie op het platteland) en **15** (ambulance en brandweer).")),
]
oef = [
    ("Woorden herkennen", [
        ko(PE, "بيرمي | rijbewijs\nمخالفة | boete\nسرعة | snelheid\nأوطوروط | snelweg\nالسمطة | de gordel"),
        ko(PE, "المازوط | diesel\nليصانص | benzine\nالبطري | de accu\nلاصورانص | de verzekering\nالديباناج | de sleepdienst"),
        lu(PE, "جاب الله لابس السمطة", "Wat was er gelukkig zo?", ["Hij droeg een gordel.", "Hij reed langzaam.", "Hij had een verzekering."], "*lābəs s-səmṭa*."),
        mk(PE, "Je tank is leeg. Waar moet je heen?", ["محطة البنزين", "لاصورانص", "الديباناج"], "Het tankstation.", x="محطة البنزين"),
    ]),
    ("Oorzaak en gevolg", [
        iv(PE, "سدو الطريق ___ الكسيدة.", "Ze sloten de weg af vanwege het ongeluk.", ["على ود", "حيت", "داكشي علاش"], "Er volgt een ding.", x="على ود"),
        iv(PE, "عطاوني مخالفة ___ كنت كانهضر ف التيليفون.", "Ik kreeg een boete omdat ik aan het bellen was.", ["حيت", "بسباب", "على ود"], "Er volgt een zin.", x="مخالفة"),
        iv(PE, "نسيت الپيرمي، ___ رجعت للدار.", "Ik was mijn rijbewijs vergeten, daarom ging ik terug naar huis.", ["داكشي علاش", "حيت", "بسباب"], "Eerst oorzaak, dan gevolg.", x="داكشي علاش"),
        mk(PE, "Wat betekent «ما درتهاش بالعاني»?", ["Ik deed het niet expres.", "Ik deed het met opzet.", "Ik heb het niet gedaan."], "«بالعاني»: expres.", x="بالعاني"),
        mk(PE, "Wat klinkt als een verhaal, niet als een antwoord?", ["صبات الشتا، داكشي علاش تعطلت", "تعطلت حيت صبات الشتا", "على ود الشتا"], "Oorzaak → gevolg.", x="داكشي علاش"),
        lu(PE, "كل هادشي على ودك", "Wat zegt deze persoon?", ["Dit alles is voor jou.", "Dit is allemaal jouw schuld.", "Dit is allemaal van jou."], "*ʿla wəddək*: voor jou."),
    ]),
    ("Zinnen bouwen", [
        od(PE, "De flitser zag me omdat ik hard reed.", "الرادار شافني حيت كنت كانسوق بالزربة.", "«حيت» + zin.", ["حيت كنت كانسوق بالزربة الرادار شافني."]),
        od(PE, "Hij haalde me in en botste op een boom.", "تجاوزني ودخل ف واحد الشجرة.", "Twee gebeurtenissen."),
        lu(PE, "تفشات ليا الرويدة ف نص الليل", "Wat was de pech?", ["een lekke band", "een lege accu", "kapotte remmen"], "*tfəššat r-rwīda*."),
    ]),
    ("Vertalen", [
        an(PE, "وقفني البوليس على ود السمطة.", "wəqqəfni l-būlīs ʿla wədd s-səmṭa.", ["de politie hield me aan {vanwege/om/wegens} {de gordel/mijn gordel/de autogordel}", "de politie heeft me aangehouden {vanwege/om/wegens} {de gordel/mijn gordel}", "ik werd {door de politie /}aangehouden {vanwege/om/wegens} {de gordel/mijn gordel}{/ door de politie}"], "«على ود» + ding.", x="على ود"),
        an(PE, "خسر الفران، داكشي علاش ما قدرش يوقف.", "xsər l-frān, dākši ʿlāš ma qdərš ywqəf.", ["de rem {ging kapot/was kapot/is kapotgegaan/begaf het}{,/} daarom kon hij niet {stoppen/remmen}", "de remmen {gingen kapot/waren kapot/begaven het}{,/} daarom kon hij niet {stoppen/remmen}"], "Oorzaak, dan gevolg.", x="داكشي علاش"),
        na(PE, "Daarom kwam ik niet.", "{داكشي علاش/هادشي علاش/على داكشي} {/أنا }ما {جيتش/جيت}", "*dākši ʿlāš ma jītš*.", x="داكشي علاش"),
        na(PE, "Het was niet expres.", "{ماشي بالعاني/ما كانش بالعاني/ماشي بلعاني}", "*māši b l-ʿāni*.", x="بالعاني"),
        na(PE, "vanwege de regen", "{على ود/بسباب/على قبل} الشتا", "*ʿla wədd š-šta*.", x="على ود"),
    ]),
    ("Zelf spreken", [spreek(PE, "Je belt de verzekering na een kleine botsing. Vertel hardop: waar en wanneer, wat je aan het doen was, wat er gebeurde, waardoor, wat er kapot is en wat je wilt.",
        """البارح مع الستة كنت واقف ف الضو الحمر، ودخلات فيا طوموبيل من اللور. | l-bārəḥ mʿa s-sətta kunt wāqəf f ḍ-ḍu l-ḥmər, u dəxlat fiya ṭumubīl mən l-lūr. | Gisteren rond zes uur stond ik voor het rode licht en reed er een auto van achteren op me in.
المولا ديالها كان كايشوف ف التيليفون، داكشي علاش ما وقفش. | l-mūla dyālha kān kayšūf f t-tilifūn, dākši ʿlāš ma wqəfš. | De eigenaar keek op zijn telefoon, daarom stopte hij niet.""",
        ["Ik zei eerst wat er aan de gang was (*kunt kan-*).", "Ik gebruikte *b-sbāb* of *ʿla wədd* met een ding.", "Ik gebruikte *dākši ʿlāš*.", "Ik sloot af met een duidelijke vraag."],
        "Blijf na een aanrijding rustig, groet eerst en vraag «لاباس عليك؟». Daarna pas over de deuk.")]),
]
toets = [
    ko(PE, "رادار | flitser\nبسباب | door (toedoen van)\nجاب الله | gelukkig\nزلق | hij gleed uit\nكانتجاوز | ik haal in"),
    mk(PE, "Wat volgt er na «على ود»?", ["een ding of persoon", "een hele zin", "een werkwoord"], "Net als *vanwege*.", x="على ود"),
    mk(PE, "Welk woord past: «مرضت ___ الماكلة»?", ["بسباب", "حيت", "داكشي علاش"], "Door + ding.", x="بسباب"),
    mk(PE, "Je auto start niet na een koude nacht. Wat is er waarschijnlijk mis?", ["البطري", "السمطة", "الرادار"], "De accu.", x="البطري"),
    mk(PE, "Wat betekent «الموطور وقف ليا»?", ["De motor viel stil.", "De brommer stopte voor me.", "Ik stopte de motor."], "«ليا»: mij overkwam het.", x="وقف ليا"),
    lu(PE, "ما عندوش الپيرمي وكايسوق!", "Wat is het probleem?", ["Hij rijdt zonder rijbewijs.", "Hij rijdt zonder gordel.", "Hij rijdt zonder verzekering."], "*l-pirmi*."),
    lu(PE, "عمر ليا بميتين درهم د المازوط", "Wat vraagt deze persoon?", ["voor 200 dirham diesel", "voor 100 dirham benzine", "20 liter diesel"], "*b-mītayn dərhəm*."),
    iv(PE, "الطريق كانت مسدودة، ___ درنا من طريق أخرى.", "De weg was afgesloten, daarom namen we een andere weg.", ["داكشي علاش", "على ود", "بسباب"], "Gevolg.", x="داكشي علاش"),
    iv(PE, "كنت ___ ملي دخل فيا.", "Ik stond stil toen hij op me botste. (een man)", ["واقف", "وقفت", "نوقف"], "Achtergrond: deelwoord.", x="دخل ف"),
    od(PE, "Ze kochten een kleine auto vanwege de benzine.", "شراو طوموبيل صغيرة على ود ليصانص.", "«على ود» + ding.", ["على ود ليصانص شراو طوموبيل صغيرة."]),
    an(PE, "غادي تجيك المخالفة حتى للدار.", "ġādi tjīk l-muxālafa ḥtta l-d-dār.", ["je krijgt de {boete/bekeuring} thuis{/gestuurd/ gestuurd}", "de {boete/bekeuring} komt bij je thuis", "de {boete/bekeuring} wordt thuisbezorgd", "je krijgt de {boete/bekeuring} thuisgestuurd"], "*Ze komt tot aan je huis.*", x="مخالفة"),
    na(PE, "Ik was te laat vanwege de drukte.", "{/أنا }تعطلت {على ود/بسباب} الزحام", "*tʿəṭṭəlt ʿla wədd z-zḥām*.", x="على ود"),
    na(PE, "Doe de gordel om. (tegen een man)", "{دير/لبس} السمطة", "*dīr s-səmṭa*.", x="السمطة"),
]
les(2, 7, "L82", "Verkeer en pech", "Een voorval uitleggen", ["uitleggen wat er gebeurde en waardoor.", "*omdat, vanwege* en *daarom* goed kiezen.", "hulp vragen bij pech onderweg."], wd, gr, oef, toets)

# ───────────────────────────── L83 ─────────────────────────────
wd = woorden(2, 7, "L83", """
اللي فات مات | lli fāt māt | wat voorbij is, is voorbij | spreekwoord
دير الخير ونساه | dīr l-xīr u nsāh | doe goed en vergeet het | spreekwoord
الصبر مفتاح الفرج | ṣ-ṣbər məftāḥ l-faraj | geduld wordt beloond | spreekwoord
يد وحدة ما كاتصفقش | yədd wəḥda ma katṣəffəqš | samen sta je sterk | spreekwoord | Letterlijk: *één hand klapt niet*.
نقطة بنقطة كايحمل الواد | nuqṭa b-nuqṭa kayḥməl l-wād | vele kleintjes maken een grote | spreekwoord | Letterlijk: *druppel voor druppel zwelt de rivier*.
الجار قبل الدار | j-jār qbəl d-dār | een goede buur is belangrijker dan het huis | spreekwoord
كل تأخيرة فيها خيرة | kul taʾxīra fīha xīra | uitstel kan goed uitpakken | spreekwoord | | كل تاخيرة فيها خيرة
ما كاين دخان بلا عافية | ma kāyn duxxān bla ʿāfya | waar rook is, is vuur | spreekwoord
اللي عضو الحنش كايخاف من الحبل | lli ʿəḍḍu l-ḥnəš kayxāf mən l-ḥbəl | door schade word je schuw | spreekwoord | Letterlijk: *wie door de slang gebeten is, vreest het touw*.
ضربني وبكا، سبقني وشكا | ḍrəbni u bka, sbəqni u ška | de dader speelt het slachtoffer | spreekwoord | Letterlijk: *hij sloeg me en huilde, was me voor en klaagde*.
العين بصيرة واليد قصيرة | l-ʿīn bṣīra u l-yədd qṣīra | ik zou wel willen, maar ik kan het niet betalen | spreekwoord | Letterlijk: *het oog ziet, de hand is te kort*.
اللي زربو ماتو | lli zərbu mātu | haast is nooit goed | spreekwoord | Letterlijk: *wie haast hadden, zijn dood*.
الفلوس وسخ الدنيا | l-flūs wsəx d-dənya | geld is niet alles | spreekwoord
طلع تاكل الكرموس | ṭləʿ tākul l-kərmūs | dan weer dit, dan weer dat;tegenstrijdige bevelen | spreekwoord | Letterlijk: *klim en eet vijgen*. Vervolg: «نزل، شكون قالها ليك؟» (*kom eraf, wie zei dat?*).
ماشي كل ما كايلمع دهب | māši kul ma kaylməʿ dhəb | het is niet alles goud wat er blinkt | spreekwoord
حنش | ḥnəš | slang | zelfstandig naamwoord
كرموس | kərmūs | vijgen | zelfstandig naamwoord
دخان | duxxān | rook | zelfstandig naamwoord
""")
gr = [
    gram("Hoe zit een spreekwoord in elkaar?",
        tabel(["Bouw", "Voorbeeld", "Letterlijk"], [
            ["wie …, die …", "اللي فات مات|lli fāt māt", "wat voorbijging, stierf"], ["A is B", "الصبر مفتاح الفرج|ṣ-ṣbər məftāḥ l-faraj", "geduld is de sleutel van de uitkomst"], ["doe dit", "دير الخير ونساه|dīr l-xīr u nsāh", "doe het goede en vergeet het"], ["niet … zonder", "ما كاين دخان بلا عافية|ma kāyn duxxān bla ʿāfya", "geen rook zonder vuur"]], [1]),
        waarom("Een spreekwoord moet je één keer horen en nooit meer vergeten. Daarom is het **kort**, laat het alles weg wat gemist kan worden en **rijmt** het: *fāt – māt*, *taʾxīra – xīra*, *bka – ška*. «اللي» zonder zelfstandig naamwoord ervoor betekent *wie* of *wat*.")),
    gram("Wanneer zeg je welk?",
        tabel(["Situatie", "Spreekwoord"], [
            ["iemand piekert over vroeger", "اللي فات مات|lli fāt māt"], ["iemand wil alles alleen doen", "يد وحدة ما كاتصفقش|yədd wəḥda ma katṣəffəqš"], ["de trein is gemist", "كل تأخيرة فيها خيرة|kul taʾxīra fīha xīra"], ["iets is te duur", "العين بصيرة واليد قصيرة|l-ʿīn bṣīra u l-yədd qṣīra"], ["iemand rijdt te hard", "اللي زربو ماتو|lli zərbu mātu"]], [1]),
        waarom("Een spreekwoord is geen versiering, maar een **antwoord**. Het zegt: *dit is al vaker gebeurd, je bent niet de enige*. Vaak is het genoeg om de eerste helft te zeggen; de ander maakt hem af.")),
    gram("Een spreekwoord inleiden",
        vb("""كيما كايقولو: يد وحدة ما كاتصفقش. | kīma kayqūlu: yədd wəḥda ma katṣəffəqš. | Zoals ze zeggen: één hand klapt niet.
جداتي كانت ديما كاتقول: دير الخير ونساه. | jəddāti kānət dīma katqūl: dīr l-xīr u nsāh. | Mijn oma zei altijd: doe goed en vergeet het."""),
        waarom("Met «كيما كايقولو» kondig je aan dat er een spreekwoord komt. De luisteraar weet dan dat hij niet letterlijk moet luisteren. Het geeft jou ook een seconde om de woorden te zoeken."),
        letop("Eén spreekwoord per gesprek is raak. Drie is een toneelstuk.")),
    gram("Gesprek: de gemiste bus",
        vb("""مشا علينا الكار! غير بدقيقة! | mša ʿlīna l-kār! ġīr b-dqīqa! | We hebben de bus gemist! Op een minuut!
كل تأخيرة فيها خيرة. نشربو أتاي. | kul taʾxīra fīha xīra. nšərbu ʾatāy. | Wie weet is het ergens goed voor. Laten we thee drinken.
كون ما بقيتيش كاتجمعي الڤاليز… | kūn ma bqītīš katjəmʿi l-vālīz… | Als jij niet zo lang aan het inpakken was geweest…
اللي فات مات! وزيدون، اللي زربو ماتو. | lli fāt māt! u zīdūn, lli zərbu mātu. | Voorbij is voorbij! En bovendien, haast is nooit goed.
عندك مثل لكل حاجة! | ʿəndək matal l-kul ḥāja! | Jij hebt overal een spreekwoord voor!
جداتي علماتني. شوف، ها كار آخر، وخاوي! | jəddāti ʿəllmatni. šūf, ha kār āxur, u xāwi! | Dat heb ik van mijn oma. Kijk, daar is een andere bus, en hij is leeg!"""),
        letop("«مثل» (*matal*) is *spreekwoord*, meervoud «أمثال» (*ʾamtāl*).")),
]
oef = [
    ("Woorden herkennen", [
        ko(SW, "اللي فات مات | wat voorbij is, is voorbij\nالجار قبل الدار | een goede buur is belangrijker dan het huis\nالفلوس وسخ الدنيا | geld is niet alles\nاللي زربو ماتو | haast is nooit goed\nما كاين دخان بلا عافية | waar rook is, is vuur"),
        ko(SW, "الصبر | geduld\nالحنش | de slang\nالحبل | het touw\nالدخان | de rook\nالخير | het goede"),
        lu(SW, "ماشي كل ما كايلمع دهب", "Welk Nederlands spreekwoord past?", ["Het is niet alles goud wat er blinkt.", "Morgenstond heeft goud in de mond.", "Spreken is zilver, zwijgen is goud."], "*Niet alles wat blinkt is goud.*"),
        mk(SW, "Wat betekent «اللي» aan het begin van een spreekwoord?", ["wie, wat", "omdat", "als"], "«اللي فات»: wat voorbijging.", x="اللي"),
    ]),
    ("Welk spreekwoord past?", [
        mk(SW, "Je vriend wil in zijn eentje een kast van drie meter tillen.", ["يد وحدة ما كاتصفقش", "اللي فات مات", "الفلوس وسخ الدنيا"], "Samen lukt het.", x="يد وحدة ما كاتصفقش"),
        mk(SW, "Je zus ziet een prachtige, veel te dure jurk.", ["العين بصيرة واليد قصيرة", "الجار قبل الدار", "دير الخير ونساه"], "Het oog wil, de hand kan niet.", x="العين بصيرة واليد قصيرة"),
        mk(SW, "Je broertje slaat je en rent huilend naar je moeder.", ["ضربني وبكا، سبقني وشكا", "الصبر مفتاح الفرج", "كل تأخيرة فيها خيرة"], "De dader klaagt het eerst.", x="ضربني وبكا، سبقني وشكا"),
        mk(SW, "Iemand spaart elke week vijf euro.", ["نقطة بنقطة كايحمل الواد", "اللي زربو ماتو", "ما كاين دخان بلا عافية"], "Druppel voor druppel.", x="نقطة بنقطة كايحمل الواد"),
        iv(SW, "اللي عضو الحنش كايخاف من ___.", "Wie door de slang gebeten is, vreest het touw.", ["الحبل", "الدار", "الواد"], "Een touw lijkt op een slang.", x="حبل"),
        iv(SW, "الصبر ___ الفرج.", "Geduld is de sleutel van de uitkomst.", ["مفتاح", "باب", "دار"], "De sleutel.", x="الصبر مفتاح الفرج"),
    ]),
    ("Zinnen bouwen", [
        od(SW, "Doe goed en vergeet het.", "دير الخير ونساه.", "Twee opdrachten."),
        od(SW, "Zoals ze zeggen: de buur voor het huis.", "كيما كايقولو: الجار قبل الدار.", "Een inleiding en een spreekwoord."),
        lu(SW, "ندمت بزاف! — إيوا، اللي فات مات", "Wat raadt de tweede persoon aan?", ["het los te laten", "sorry te zeggen", "opnieuw te beginnen"], "*Voorbij is voorbij.*"),
    ]),
    ("Vertalen", [
        an(SW, "يد وحدة ما كاتصفقش.", "yədd wəḥda ma katṣəffəqš.", ["{een/één/1} hand {klapt niet/kan niet klappen/applaudisseert niet}", "met {een/één} hand kun je niet klappen", "samen sta je sterk"], "Letterlijk vertalen mag.", x="يد وحدة ما كاتصفقش"),
        an(SW, "ما كاين دخان بلا عافية.", "ma kāyn duxxān bla ʿāfya.", ["{er is geen/geen} rook zonder vuur", "waar rook is{,/} is vuur"], "Hetzelfde beeld als in het Nederlands.", x="ما كاين دخان بلا عافية"),
        na(SW, "Voorbij is voorbij.", "اللي فات مات", "*lli fāt māt*.", x="اللي فات مات"),
        na(SW, "Geduld is de sleutel van de uitkomst.", "الصبر مفتاح الفرج", "*ṣ-ṣbər məftāḥ l-faraj*.", x="الصبر مفتاح الفرج"),
        na(SW, "de slang en het touw", "الحنش والحبل", "*l-ḥnəš u l-ḥbəl*.", x="حنش"),
    ]),
    ("Zelf spreken", [spreek(SW, "Kies vijf spreekwoorden. Vertel bij elk hardop een klein voorval uit je leven (drie zinnen) en sluit af met het spreekwoord. Leg er daarna één uit aan iemand die het niet kent.",
        """خسرت الخدمة، ومن بعد لقيت وحدة حسن. كيما كايقولو: كل تأخيرة فيها خيرة. | xsərt l-xədma, u mən bəʿd lqīt wəḥda ḥsən. kīma kayqūlu: kul taʾxīra fīha xīra. | Ik verloor mijn baan en vond daarna een betere. Zoals ze zeggen: uitstel kan goed uitpakken.
هاد المثل كايعني بلي خاصنا نتعاونو. | had l-matal kayʿni bəlli xəṣṣna ntʿāwnu. | Dit spreekwoord betekent dat we elkaar moeten helpen.""",
        ["Ik gebruikte vijf spreekwoorden zonder te haperen.", "Bij elk hoorde een passend voorval.", "Ik leidde ze in met *kīma kayqūlu*.", "Ik legde er één uit met *kayʿni bəlli*."],
        "Zeg alleen de eerste helft tegen een Marokkaan en wacht. Maakt hij hem af? Dan heb je hem goed gezegd.")]),
]
toets = [
    ko(SW, "دير الخير ونساه | doe goed en vergeet het\nكل تأخيرة فيها خيرة | uitstel kan goed uitpakken\nيد وحدة ما كاتصفقش | samen sta je sterk\nالصبر مفتاح الفرج | geduld wordt beloond\nاللي عضو الحنش كايخاف من الحبل | door schade word je schuw"),
    mk(SW, "Waarom rijmen zoveel spreekwoorden?", ["zodat je ze makkelijk onthoudt", "omdat het moet van de grammatica", "omdat ze uit liedjes komen"], "*fāt – māt*."),
    mk(SW, "De baas zegt: ga zitten. En dan: waarom zit je? Wat denk jij?", ["طلع تاكل الكرموس، نزل شكون قالها ليك", "الجار قبل الدار", "الصبر مفتاح الفرج"], "Tegenstrijdige bevelen.", x="طلع تاكل الكرموس"),
    mk(SW, "Je zoekt een huis. Welk spreekwoord geeft goede raad?", ["الجار قبل الدار", "اللي زربو ماتو", "ضربني وبكا، سبقني وشكا"], "Eerst de buurman.", x="الجار قبل الدار"),
    mk(SW, "Hoe leid je een spreekwoord in?", ["كيما كايقولو", "بسباب", "على ود"], "*Zoals ze zeggen*."),
    mk(SW, "Een verkoper belooft een gouden horloge voor tien euro. Wat zeg je?", ["ماشي كل ما كايلمع دهب", "دير الخير ونساه", "نقطة بنقطة كايحمل الواد"], "Niet alles wat blinkt.", x="ماشي كل ما كايلمع دهب"),
    lu(SW, "الفلوس وسخ الدنيا", "Wat vindt deze persoon van geld?", ["Het is niet het belangrijkste.", "Je hebt er nooit genoeg van.", "Je moet het sparen."], "*Geld is het vuil van de wereld.*"),
    lu(SW, "اللي زربو ماتو، بشوية عليك", "Wat moet je doen?", ["het rustig aan doen", "opschieten", "vroeg opstaan"], "*b-šwiyya ʿlīk*."),
    iv(SW, "كل تأخيرة فيها ___.", "Uitstel kan goed uitpakken.", ["خيرة", "دخان", "حبل"], "Het rijmt.", x="كل تأخيرة فيها خيرة"),
    iv(SW, "نقطة ___ كايحمل الواد.", "Druppel voor druppel zwelt de rivier.", ["بنقطة", "بلا نقطة", "من نقطة"], "«ب»: voor.", x="نقطة بنقطة كايحمل الواد"),
    od(SW, "Wie door de slang gebeten is, vreest het touw.", "اللي عضو الحنش كايخاف من الحبل.", "«اللي»: wie."),
    an(SW, "الجار قبل الدار.", "j-jār qbəl d-dār.", ["{de buur/de buurman/eerst de buur/eerst de buurman/de buren} {voor/en dan/gaat voor} het huis", "een goede buur is belangrijker dan het huis"], "Kies eerst je buren.", x="الجار قبل الدار"),
    na(SW, "Doe goed en vergeet het. (tegen een man)", "دير الخير {ونساه/وانساه}", "*dīr l-xīr u nsāh*.", x="دير الخير ونساه"),
]
les(2, 7, "L83", "Spreekwoorden", "Vijftien wijsheden van oma", ["vijftien bekende spreekwoorden begrijpen.", "op het goede moment een spreekwoord gebruiken.", "een spreekwoord inleiden en uitleggen."], wd, gr, oef, toets)

# ───────────────────────────── L84 ─────────────────────────────
wd = woorden(2, 7, "L84", """
كانسجل | kansəjjəl | ik neem op, ik noteer | werkwoord
تسجيل | təsjīl | opname | zelfstandig naamwoord
واش ممكن نسجلك؟ | wāš mumkin nsəjjlək? | mag ik u opnemen? | uitdrukking
شكرا على وقتك | šukran ʿla wəqtək | bedankt voor uw tijd | uitdrukking
تقدر توضح ليا؟ | təqdər twəḍḍəḥ liya? | kunt u dat verduidelijken? | uitdrukking
من جهتو | mən jihtu | wat hem betreft | uitdrukking
حكا ليا | ḥka liya | hij vertelde me | werkwoord
كانلخص | kanləxxəṣ | ik vat samen | werkwoord
ملخص | mulaxxaṣ | samenvatting | zelfstandig naamwoord
تفاصيل | tafāṣīl | details | zelfstandig naamwoord (meervoud)
صراحة | ṣarāḥa | eerlijk gezegd | bijwoord | | بصراحة
كانركز | kanrəkkəz | ik concentreer me | werkwoord
ضيف ديالنا | ḍīf dyālna | onze gast | uitdrukking
مرحلة | mərḥala | fase, periode | zelfstandig naamwoord
خلاصة | xulāṣa | conclusie | zelfstandig naamwoord
""")
gr = [
    gram("Een goed interview: open vragen",
        tabel(["Gesloten: ja of nee", "Open: een verhaal"], [
            ["واش كنتي كاتقرا؟|wāš kunti katqra?", "كيفاش كانت المدرسة؟|kīfāš kānət l-mədrāsa?"], ["واش عجباتك هولندا؟|wāš ʿəjbātək hulanda?", "شنو عجبك ف الأول؟|šnu ʿəjbək f l-ʾuwwəl?"], ["واش كان صعيب؟|wāš kān ṣʿīb?", "عاود ليا على هاد المرحلة|ʿāwəd liya ʿla had l-mərḥala"]], [0, 1]),
        waarom("Met «واش» krijg je één woord. Met «كيفاش», «شنو» en «علاش» krijg je een **verhaal**. En «عاود ليا على…» (*vertel me over…*) is de beste vraag van allemaal, want het is er geen.")),
    gram("Doorvragen",
        vb("""ومن بعد، شنو وقع؟ | u mən bəʿd, šnu wqəʿ? | En toen, wat gebeurde er?
شنو كاتقصد بصعيب؟ | šnu katqṣəd b-ṣʿīb? | Wat bedoelt u met 'zwaar'?
كيفاش حسيتي ديك الساعة؟ | kīfāš ḥəssīti dīk s-sāʿa? | Hoe voelde u zich toen?"""),
        waarom("De mooiste antwoorden komen op de **tweede** vraag. Iemand noemt een los woord (*het was zwaar*) en gaat verder. Pak dat woord op en vraag ernaar. Zo hoort de ander dat je echt luistert.")),
    gram("Verslag doen",
        vb("""على حساب ما قال، هداك الوقت كان زوين. | ʿla ḥsāb ma qāl, hadāk l-wəqt kān zwīn. | Volgens hem was dat een mooie tijd.
حكا ليا بلي خدم ف المينا عشرين عام. | ḥka liya bəlli xdəm f l-mīna ʿəšrīn ʿām. | Hij vertelde me dat hij twintig jaar in de haven had gewerkt."""),
        tabel(["Deel van je verslag", "Zinnetje"], [
            ["wie", "هضرت مع…|hḍərt mʿa…"], ["wat hij vertelde", "حكا ليا بلي…|ḥka liya bəlli…"], ["wat hij vond", "على حساب ما قال…|ʿla ḥsāb ma qāl…"], ["wat jij onthoudt", "الخلاصة هي…|l-xulāṣa hiya…"]], [1]),
        waarom("In een verslag moet de lezer steeds weten **wie** iets vindt: hij of jij. Met «على حساب ما قال» leg je de mening bij hem neer. Zo blijf je eerlijk.")),
    gram("Een kort interview",
        vb("""السلام عليكم أ الحاجة. واش ممكن نسجلك؟ | s-salāmu ʿlīkum a l-ḥājja. wāš mumkin nsəjjlək? | Goedendag mevrouw. Mag ik u opnemen?
ممكن أ بنتي، سجلي. | mumkin a bənti, səjjli. | Dat mag, meisje, neem maar op.
عاودي ليا على الطفولة ديالك. | ʿāwdi liya ʿla ṭ-ṭufūla dyālək. | Vertelt u me over uw jeugd.
كبرت ف الجبل. كنا تسعود د الخوت ف بيت واحد. | kbərt f j-jbəl. kunna təsʿūd d l-xūt f bīt wāḥəd. | Ik ben opgegroeid in de bergen. We waren met negen kinderen in één kamer.
وكيفاش كنتو كاتعيشو؟ | u kīfāš kuntu katʿīšu? | En hoe leefden jullie?
الفلوس ما كانوش، ولكن الضحك كان ديما. الفلوس وسخ الدنيا. | l-flūs ma kānūš, walākin ḍ-ḍəḥk kān dīma. l-flūs wsəx d-dənya. | Geld was er niet, maar gelachen werd er altijd. Geld is niet alles.
شكرا على وقتك أ الحاجة، الله يطول ف عمرك. | šukran ʿla wəqtək a l-ḥājja, ḷḷāh yṭəwwəl f ʿəmrək. | Bedankt voor uw tijd, mevrouw. Moge God u een lang leven geven."""),
        letop("«الحاج» en «الحاجة» zijn beleefde woorden voor een oudere man of vrouw, ook als die nooit in Mekka was.")),
]
oef = [
    ("Woorden herkennen", [
        ko(IN, "تسجيل | opname\nتفاصيل | details\nمرحلة | fase\nخلاصة | conclusie\nملخص | samenvatting"),
        ko(IN, "كانسجل | ik neem op\nحكا ليا | hij vertelde me\nصراحة | eerlijk gezegd\nعلى حساب ما قال | volgens hem\nكانركز | ik concentreer me"),
        lu(IN, "تقدر توضح ليا هاد النقطة؟", "Wat vraagt de interviewer?", ["om uitleg", "om te stoppen", "om harder te praten"], "*twəḍḍəḥ*: verduidelijken."),
        mk(IN, "Wat vraag je altijd vóór je begint?", ["واش ممكن نسجلك؟", "شكرا على وقتك", "شنو هي الخلاصة؟"], "Toestemming voor de opname.", x="واش ممكن نسجلك؟"),
    ]),
    ("Vragen en verslaan", [
        mk(IN, "Welke vraag levert een verhaal op?", ["عاود ليا على أول نهار ف الخدمة", "واش كنتي خدام؟", "واش عجباتك الخدمة؟"], "Een open vraag.", x="حكا ليا"),
        mk(IN, "Iemand zegt: «كانت مرحلة صعيبة». Wat is een goede doorvraag?", ["علاش كانت صعيبة؟", "واش عندك ولاد؟", "شحال ف الساعة؟"], "Pak het woord op.", x="مرحلة"),
        iv(IN, "حكات ليا ___ تزوجات صغيرة.", "Ze vertelde me dat ze jong trouwde.", ["بلي", "واش", "باش"], "Doorvertellen: «بلي».", x="حكا ليا"),
        iv(IN, "على ___ ما قالت، كانت أحسن أيام.", "Volgens haar waren het de mooiste dagen.", ["حساب", "ود", "قد"], "«على حساب ما قالت».", x="على حساب ما قال"),
        vv(IN, "Hij zegt het, jij doet verslag met *hij*:", [("كبرت ف الدوار", "كبر ف الدوار", "kbər f d-duwwār"), ("خدمت ف المينا", "خدم ف المينا", "xdəm f l-mīna"), ("ما ندمتش", "ما ندمش", "ma ndəmš")], "De persoon verandert, de tijd blijft."),
        lu(IN, "صراحة، ف الأول ما عجبني حتى حاجة", "Hoe was het begin volgens deze persoon?", ["Niets beviel hem.", "Alles beviel hem.", "Hij herinnert het zich niet."], "*ma ʿjəbni ḥtta ḥāja*."),
    ]),
    ("Zinnen bouwen", [
        od(IN, "Vertel me over de eerste dag dat je hier kwam.", "عاود ليا على أول نهار جيتي فيه لهنا.", "«نهار … فيه»: de dag waarop."),
        od(IN, "Hij vertelde me dat hij de zee miste.", "حكا ليا بلي توحش البحر.", "«بلي» + zin."),
        lu(IN, "سجلت الهضرة كلها، ولكن نسيت نسولها على سميتها!", "Wat vergat de interviewer?", ["naar haar naam te vragen", "het gesprek op te nemen", "haar te bedanken"], "*nsəwwəlha ʿla smītha*."),
    ]),
    ("Vertalen", [
        an(IN, "صراحة، عمري ما هضرت على هادشي مع شي واحد.", "ṣarāḥa, ʿəmmri ma hḍərt ʿla hādši mʿa ši wāḥəd.", ["eerlijk gezegd{,/} heb ik {hier nooit/hier nog nooit/daar nooit/daar nog nooit} met iemand over gepraat", "eerlijk gezegd{,/} heb ik {hier nooit/hier nog nooit/daar nog nooit} met iemand over gesproken"], "Dan weet je dat je goed luistert.", x="صراحة"),
        an(IN, "الخلاصة هي بلي العائلة هي كلشي.", "l-xulāṣa hiya bəlli l-ʿāʾila hiya kulši.", ["de conclusie is dat {familie/de familie/het gezin} alles is"], "«بلي»: dat.", x="خلاصة"),
        na(IN, "Mag ik u opnemen? (tegen een man)", "واش {ممكن/نقدر/يمكن ليا} نسجلك", "*wāš mumkin nsəjjlək?*", x="واش ممكن نسجلك؟"),
        na(IN, "Bedankt voor uw tijd.", "شكرا على {وقتك/الوقت ديالك}", "*šukran ʿla wəqtək*.", x="شكرا على وقتك"),
        na(IN, "Hij vertelde me dat hij arm was.", "{حكا/حكى/عاود} ليا {بلي/باللي} {/هو }كان {فقير/مسكين}", "*ḥka liya bəlli kān fqīr*.", x="حكا ليا"),
    ]),
    ("Zelf spreken", [spreek(IN, "Het project: interview een Darija-spreker (familie, buur, collega of online), minstens vijf minuten. Bereid acht open vragen voor. Doe daarna hardop verslag in twee minuten: wie, wat, hoe voelde het, en jouw conclusie. Heb je niemand? Speel beide rollen.",
        """هضرت مع سي محمد، اللي عندو سبعة وسبعين عام. حكا ليا بلي جا بوحدو. | hḍərt mʿa Si Muḥəmməd, lli ʿəndu səbʿa u səbʿīn ʿām. ḥka liya bəlli ja b-wəḥdu. | Ik sprak met meneer Mohammed, die zevenenzeventig is. Hij vertelde me dat hij alleen kwam.
الخلاصة ديالي: الناس الكبار عندهم بزاف ما يعاودو، خاصنا غير نسولوهم. | l-xulāṣa dyāli: n-nās l-kbār ʿəndhum bəzzāf ma yʿāwdu, xəṣṣna ġīr nsəwwlūhum. | Mijn conclusie: oude mensen hebben veel te vertellen, we moeten het ze alleen vragen.""",
        ["Ik stelde minstens acht open vragen.", "Ik vroeg minstens drie keer door.", "Mijn verslag gebruikte *ḥka liya bəlli* en *ʿla ḥsāb ma qāl*.", "Ik gaf een eigen conclusie."],
        "Bewaar de opname. Over een jaar luister je hem terug en versta je twee keer zoveel.")]),
]
toets = [
    ko(IN, "شكرا على وقتك | bedankt voor uw tijd\nتقدر توضح ليا؟ | kunt u dat verduidelijken?\nضيف ديالنا | onze gast\nكانلخص | ik vat samen\nتفاصيل | details"),
    mk(IN, "Waarmee begint een open vraag?", ["كيفاش", "واش", "ياك"], "*Hoe*: een verhaal.", x="كيفاش"),
    mk(IN, "Hoe laat je zien dat een mening van de ander is?", ["على حساب ما قال", "ف نظري", "كانضن بلي"], "*Volgens hem*.", x="على حساب ما قال"),
    mk(IN, "Ze zegt: «أنا ما ندمتش». Wat schrijf je op?", ["قالت بلي ما ندماتش", "قالت بلي ما ندمتش", "قالت بلي ما ندمش"], "Zij: *ndmāt*.", x="ندمت"),
    mk(IN, "Wie noem je «الحاجة»?", ["een oudere vrouw", "een jong meisje", "een lerares"], "Beleefd, ook zonder pelgrimstocht."),
    lu(IN, "كبرت بلا با، ومي خدمات علينا", "Wat hoor je over zijn jeugd?", ["Hij groeide op zonder vader.", "Hij groeide op zonder moeder.", "Zijn vader werkte veel."], "*bla bba*."),
    lu(IN, "عاود ليا بالتفاصيل", "Wat wil de interviewer?", ["alle details", "een samenvatting", "een foto"], "*b t-tafāṣīl*."),
    iv(IN, "شنو ___ بالوقت الصعيب؟", "Wat bedoelt u met 'de moeilijke tijd'?", ["كاتقصد", "كاتسجل", "كاتلخص"], "Bedoelen.", x="شنو قصدك؟"),
    iv(IN, "هضرت مع مرا ___ عندها تمنين عام.", "Ik sprak met een vrouw van tachtig.", ["اللي", "بلي", "باش"], "Bijzin."),
    od(IN, "Volgens haar was het leven vroeger beter.", "على حساب ما قالت، الحياة كانت حسن شحال هادي.", "«حسن»: beter.", ["على حساب ما قالت، شحال هادي الحياة كانت حسن.", "على حساب ما قالت، الحياة شحال هادي كانت حسن."]),
    an(IN, "هادي مرحلة ما كايهضرش عليها بزاف.", "hādi mərḥala ma kayhḍərš ʿlīha bəzzāf.", ["{dit/dat} is een {periode/fase/tijd} waar hij niet {veel/vaak} over {praat/spreekt}", "{dit/dat} is een {periode/fase/tijd} waarover hij niet {veel/vaak} {praat/spreekt}"], "«عليها» wijst terug.", x="مرحلة"),
    na(IN, "En toen, wat gebeurde er?", "{ومن بعد/من بعد}{،/} {شنو وقع/شنو طرا/اش وقع}", "*u mən bəʿd, šnu wqəʿ?*", x="من بعد"),
    na(IN, "Volgens hem is het goed.", "على حساب ما {قال/كايقول}{،/} {/هادشي /هو }مزيان", "*ʿla ḥsāb ma qāl, məzyān*.", x="على حساب ما قال"),
]
les(2, 7, "L84", "Project: interview", "Een Darija-spreker interviewen", ["een interview voorbereiden met open vragen.", "doorvragen en verduidelijking vragen.", "verslag doen van wat iemand vertelde."], wd, gr, oef, toets)

# ───────────────────────────── H21 ─────────────────────────────
gr = [
    gram("Overzicht: periode 7 in één tabel",
        tabel(["Je wilt…", "Darija", "Les"], [
            ["iets wensen", "الله ي…|ḷḷāh y-…", "73"], ["condoleren", "البركة ف راسك|l-baraka f rāsək", "75"], ["klein en lief zeggen", "بنيتة|bnīta", "76"], ["even … als", "كبير قد…|kbīr qədd…", "77"], ["beginnen te", "بدا كا…|bda ka-…", "79"], ["nadruk geven", "الفيلم، شفتو|l-film, šəftu", "80"], ["al zo lang", "هادي عام وأنا…|hādi ʿām u āna…", "81"], ["daarom", "داكشي علاش|dākši ʿlāš", "82"]], [1]),
        waarom("Bijna alles in deze periode draait om **vertellen in lagen**: hoelang iets duurt, in welke fase het zit, waarom het zo is en wat het belangrijkst is. Losse zinnen worden zo een verhaal.")),
    gram("Overzicht: oorzaak, duur en fase combineren",
        vb("""هادي شهر وأنا كانتمشى للخدمة، على ود الصحة. | hādi šhər u āna kantməšša l-l-xədma, ʿla wədd ṣ-ṣəḥḥa. | Ik loop al een maand naar mijn werk, voor mijn gezondheid.
الطوموبيل خسرات، داكشي علاش وليت كانركب ف الترام. | ṭ-ṭumubīl xəsrat, dākši ʿlāš wəllīt kanrkəb f t-trām. | De auto ging kapot, daarom ga ik nu met de tram."""),
        waarom("Stapel ze niet allemaal in één zin. Twee lagen per zin is prettig, drie is druk. Begin met wat je luisteraar het eerst wil weten.")),
    gram("Een volledig gesprek",
        vb("""هادي ساعتين وأنا كانتسناك! | hādi sāʿtayn u āna kantsənnāk! | Ik wacht al twee uur op je!
سمح ليا! وقفات ليا الطوموبيل ف الأوطوروط. | sməḥ liya! wəqfat liya ṭ-ṭumubīl f l-uṭurūṭ. | Sorry! De auto viel stil op de snelweg.
والتيليفون، علاش ما جاوبتيش عليه؟ | u t-tilifūn, ʿlāš ma jāwəbtīš ʿlīh? | En je telefoon, waarom nam je die niet op?
طفا ليا. ولكن كل تأخيرة فيها خيرة: تلاقيت مع واحد الشيباني عجيب! | ṭfa liya. walākin kul taʾxīra fīha xīra: tlāqīt mʿa wāḥəd š-šībāni ʿajīb! | Die viel uit. Maar het was ergens goed voor: ik ontmoette een bijzondere oude man!
شكون هو؟ | škūn huwa? | Wie dan?
كان لاعب مشهور شحال هادي. بقا كايعاود ليا حتى جا الديباناج. | kān lāʿib məšhūr šḥāl hādi. bqa kayʿāwəd liya ḥtta ja d-dibānāj. | Hij was vroeger een beroemde speler. Hij bleef me verhalen vertellen tot de sleepdienst kwam."""),
        letop("Zoek op: een duur, iets wat vooropstaat, een spreekwoord, een fase met «بقا» en twee keer «ليا» van pech.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "هجرة | migratie\nمخالفة | boete\nدخان | rook\nتسجيل | opname\nحفاد | kleinkinderen"),
        ko(V, "بالعاني | expres\nصراحة | eerlijk gezegd\nبسباب | door (toedoen van)\nوالف | gewend\nعلى ود | vanwege, voor"),
        lu(MG, "هادي تلت شهور ما هضرنا", "Wat hoor je?", ["We hebben elkaar al drie maanden niet gesproken.", "We praatten drie maanden geleden.", "We praten al drie maanden."], "*ma* + verleden: al … niet."),
        mk(SW, "Je hebt je paraplu vergeten en vindt daardoor vijftig dirham.", ["كل تأخيرة فيها خيرة", "اللي زربو ماتو", "العين بصيرة واليد قصيرة"], "Ergens goed voor.", x="كل تأخيرة فيها خيرة"),
    ]),
    ("Kies de goede bouw", [
        iv(PE, "ما خرجناش ___ الجفاف والسخونية.", "We gingen niet naar buiten vanwege de droogte en de hitte.", ["على ود", "حيت", "داكشي علاش"], "Er volgt een ding.", x="على ود"),
        iv(MG, "هادي سيمانة ___ كايتريني كل نهار.", "Hij traint al een week elke dag.", ["وهو", "باش", "ما"], "«و» + wie.", x="كانتريني"),
        iv(NA_, "هاد القصة، عاود___ ليا جدي.", "Dit verhaal heeft mijn opa me verteld.", ["ها", "و", "هم"], "«قصة» is vrouwelijk.", x="قصة"),
        mk(IN, "Welke zin laat zien dat de mening van je gast is?", ["على حساب ما قالت، الهجرة صعيبة", "ف نظري، الهجرة صعيبة", "الهجرة صعيبة"], "Volgens haar.", x="على حساب ما قال"),
        mk(SP, "Wat betekent «ما بقاش والف البرد»?", ["Hij is de kou niet meer gewend.", "Hij is de kou nog niet gewend.", "Hij went aan de kou."], "«ما بقاش»: niet meer.", x="والف"),
    ]),
    ("Zinnen bouwen", [
        od(PE, "Hij gleed uit, daarom loopt hij langzaam.", "زلق، داكشي علاش كايتمشى بشوية.", "Oorzaak → gevolg."),
        od(MG, "Mijn oom woont al dertig jaar in het buitenland.", "هادي تلاتين عام وعمي ساكن ف الخارج.", "Klok, *en*, plaatje.", ["عمي هادي تلاتين عام وهو ساكن ف الخارج."]),
        lu(IN, "الضيف ديالنا اليوم مغني مشهور", "Wie is er vandaag te gast?", ["een beroemde zanger", "een beroemde acteur", "een beroemde speler"], "*muġənni məšhūr*."),
    ]),
    ("Vertalen", [
        an(MG, "ملي هاجر، بقات مرتو ف الدوار مع الدراري.", "məlli hājər, bqāt mrātu f d-duwwār mʿa d-drāri.", ["toen hij emigreerde{,/} bleef zijn vrouw {in het dorp met de kinderen/met de kinderen in het dorp}{/ achter}"], "Het verhaal van veel families.", x="هاجر"),
        an(PE, "كون ما كانش الرادار، كون كلشي كايزرب.", "kūn ma kānš r-radār, kūn kulši kayzrəb.", ["als er geen {flitser/flitsers} {was/waren/zou zijn/zouden zijn}{,/} zou iedereen {hard rijden/te hard rijden/haasten/racen/scheuren}", "zonder {flitser/flitsers} zou iedereen {hard rijden/te hard rijden/racen/scheuren}", "als er geen {flitser/flitsers} {was/waren}{,/} reed iedereen {hard/te hard}"], "«كون»: het is niet zo.", x="رادار"),
        na(PE, "Dat is waarom ik lach.", "{داكشي علاش/هادشي علاش} {/أنا }كانضحك", "*dākši ʿlāš kanḍḥək*.", x="داكشي علاش"),
        na(MG, "Zij woont al een jaar bij ons.", "هادي عام {وهي/و هي} {ساكنة/كاتسكن/عايشة} {معانا/عندنا}", "*hādi ʿām u hiya sākna mʿāna*."),
        na(SW, "Zoals ze zeggen: haast is nooit goed.", "{كيما/كيفما/بحال ما} كايقولو{:/،/} اللي زربو ماتو", "*kīma kayqūlu: lli zərbu mātu*.", x="اللي زربو ماتو"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop vijf minuten een familieverhaal: wie, hoelang geleden, waarom, wat ging er mis, wat werd er gevierd, en welke wijsheid blijft over. Gebruik minstens zes bouwstenen uit de tabel van periode 7.",
        """جدي، الله يرحمو، هاجر ف الستينات على ود الخدمة. | jəddi, ḷḷāh yrəḥmu, hājər f s-səttīnāt ʿla wədd l-xədma. | Mijn opa, moge God hem genadig zijn, emigreerde in de jaren zestig voor werk.
بدا كايخدم ف المينا، ومن بعد ولى عندو حانوت صغيور. نقطة بنقطة كايحمل الواد! | bda kayxdəm f l-mīna, u mən bəʿd wəlla ʿəndu ḥānūt ṣġīwər. nuqṭa b-nuqṭa kayḥməl l-wād! | Hij begon in de haven te werken en kreeg later een piepklein winkeltje. Vele kleintjes maken een grote!""",
        ["Ik sprak ongeveer vijf minuten.", "Ik gebruikte duur, fase en oorzaak.", "Ik zette twee keer iets voorop.", "Ik gebruikte een wens en een spreekwoord."],
        "Neem dit verhaal op en stuur het naar een familielid. De kans is groot dat je er een verhaal voor terugkrijgt.")]),
]
toets = [
    ko(V, "سرعة | snelheid\nحبل | touw\nرجعة | terugkeer\nخلاصة | conclusie\nسطل | emmer"),
    mk(MG, "Wat is het verschil tussen «هادي عام وأنا…» en «هادي عام باش…»?", ["*al een jaar* en *een jaar geleden*", "*een jaar geleden* en *over een jaar*", "er is geen verschil"], "Heden of verleden."),
    mk(PE, "Kies: «ما جاش ___ مرض».", ["حيت", "على ود", "بسباب"], "Er volgt een werkwoord.", x="حيت"),
    mk(SW, "Wat zegt iemand die te vaak bedrogen is?", ["اللي عضو الحنش كايخاف من الحبل", "دير الخير ونساه", "الجار قبل الدار"], "Door schade schuw.", x="اللي عضو الحنش كايخاف من الحبل"),
    mk(NA_, "Zet *de boete* voorop: «خلصت المخالفة».", ["المخالفة، خلصتها", "المخالفة، خلصت", "المخالفة، خلصتو"], "Vrouwelijk: *-ha*.", x="مخالفة"),
    lu(PE, "الكسيدة وقعات بسباب الضباب", "Waardoor kwam het ongeluk?", ["door de mist", "door de snelheid", "door de regen"], "*ḍ-ḍbāb*: mist."),
    lu(MG, "ولادي تزادو هنا، ولكن جدورهم تما", "Waar zijn de kinderen geboren?", ["hier", "daar", "op de boot"], "*tzādu hna*."),
    iv(PE, "الضو الحمر، ما شفت___!", "Het rode licht, dat zag ik niet!", ["وش", "هاش", "همش"], "Mannelijk: *ma šəftūš*.", x="ضو"),
    iv(SP, "من بعد الكسيدة، ما ___ كايسوق.", "Na het ongeluk reed hij geen auto meer.", ["بقاش", "بداش", "رجعش"], "Niet meer.", x="كسيدة"),
    vh(SP, "Vervoeg in het heden: «ربح» (winnen, verdienen)", "rbeh", "ana nti huma", "*kanrbəḥ, katrəbḥi, kayrəbḥu*."),
    vv(HM, "Maak het verkleinwoord:", [("دار", "دويرة", "dwīra"), ("ولد", "وليد", "wlīd"), ("كاس", "كويس", "kwīyyəs")], "*-ī-* van binnen."),
    od(IN, "Hij vertelde me dat hij al vijftig jaar visser is.", "حكا ليا بلي هادي خمسين عام وهو كايصيد الحوت.", "«بلي» + klok + plaatje."),
    an(KE, "ما كاين ما حسن من ماكلة طيباتها جداتك.", "ma kāyn ma ḥsən mən makla ṭəyybātha jəddātək.", ["er is niets {beters/lekkerders} dan eten dat je {oma/grootmoeder} {heeft gekookt/heeft gemaakt/gekookt heeft/gemaakt heeft/kookte}", "er is niets {beter/lekkerder} dan eten dat je {oma/grootmoeder} {heeft gekookt/heeft gemaakt/gekookt heeft/gemaakt heeft}", "niets is {beter/lekkerder} dan eten dat je {oma/grootmoeder} {heeft gekookt/heeft gemaakt/gekookt heeft/gemaakt heeft}"], "Onbekend: zonder «اللي».", x="ماكلة صحية"),
    na(PE, "Ik kwam voor jou. (tegen een man)", "{/أنا }جيت {/غير }{على ودك/على قبلك}", "*jīt ʿla wəddək*.", x="على ود"),
]
les(2, 7, "H21", "Herhaling periode 7", "Leven in Marokko", ["duur, fase, oorzaak en nadruk combineren.", "een familieverhaal van vijf minuten vertellen.", "formules en spreekwoorden op de goede plek zetten."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 81 tot en met 84 in je flashcards. Daarna ben je klaar voor periodetoets 7.")

# ───────────────────────────── PT7 ─────────────────────────────
toets = [
    ko(V, "رمضان | ramadan\nعريس | bruidegom\nجنازة | begrafenis\nفوطة | handdoek\nمرقة | saus"),
    ko(V, "جفاف | droogte\nحكم | scheidsrechter\nحلقة | aflevering\nمهاجر | migrant\nبيرمي | rijbewijs"),
    ko(V, "كانصوم | ik vast\nكانشطح | ik dans\nكانزرع | ik zaai\nكانغني | ik zing\nكانسجل | ik neem op"),
    ko(SW, "اللي فات مات | wat voorbij is, is voorbij\nالجار قبل الدار | een goede buur is belangrijker dan het huis\nيد وحدة ما كاتصفقش | samen sta je sterk\nالفلوس وسخ الدنيا | geld is niet alles\nالصبر مفتاح الفرج | geduld wordt beloond"),
    # Feesten, bruiloft, geboorte en rouw, hammam
    mk(FE, "Wat zeg je bij het begin van ramadan?", ["رمضان مبارك", "بالرفاه والبنين", "بصحة الحمام"], "Gezegende ramadan.", x="رمضان مبارك"),
    iv(FE, "الله ___ صيامكم.", "Moge God jullie vasten aannemen.", ["يتقبل", "تقبل ليا", "كايتقبل"], "Wens: *y-*.", x="تقبل الله"),
    lu(FE, "الحولي كبير، غادي نعطيو منو للجيران", "Bij welk feest hoort dit?", ["het offerfeest", "het suikerfeest", "Asjoera"], "*l-ḥəwli*: de ram."),
    iv(BI, "المرا اللي كاتزغرت ___ مّ العريس.", "De vrouw die joelt, is de moeder van de bruidegom.", ["هي", "هو", "هوما"], "Het bordje na de bijzin.", x="كانزغرت"),
    mk(BI, "Welke zin is goed?", ["كاين شي فيلم كايخلع", "كاين شي فيلم اللي كايخلع هو", "كاين الفيلم كايخلع"], "Onbekend: zonder «اللي».", x="فيلم"),
    iv(BR, "العروسة ما بانت ___ لنص الليل.", "De bruid verscheen pas om middernacht.", ["حتى", "غير", "قد"], "«ما … حتى»: pas.", x="عروسة"),
    mk(GR, "Je collega's vader is overleden. Wat zeg je?", ["البركة ف راسك", "الله يصلحو", "عقبى ليك"], "Gecondoleerd.", x="البركة ف راسك"),
    vv(GR, "Zeg \"moge God … genadig zijn\":", [("hem", "الله يرحمو", "ḷḷāh yrəḥmu"), ("haar", "الله يرحمها", "ḷḷāh yrəḥmha"), ("hen", "الله يرحمهم", "ḷḷāh yrəḥmhum")], "Alleen de uitgang verandert."),
    lu(GR, "السبوع نهار الحد، ما تنساوش تجيو", "Waarvoor word je uitgenodigd?", ["een geboortefeest", "een bruiloft", "een begrafenis"], "*s-sbūʿ*."),
    vv(HM, "Maak het verkleinwoord:", [("بنت", "بنيتة", "bnīta"), ("طرف", "طريف", "ṭrīyyəf"), ("دار", "دويرة", "dwīra")], "*-ī-* van binnen."),
    mk(HM, "Wat betekent «عينيك حميمرين»?", ["Je ogen zijn een beetje rood.", "Je ogen zijn heel rood.", "Je hebt kleine ogen."], "Verkleinen: een beetje.", x="حميمر"),
    # Vergelijken
    iv(KE, "بنتي طويلة ___ مها.", "Mijn dochter is even lang als haar moeder.", ["قد", "كتر", "د"], "Maat.", x="قد"),
    mk(KE, "Welke is goed?", ["أحسن مغني", "أحسن المغني", "الأحسن المغني"], "Zonder lidwoord.", x="مغني"),
    na(KE, "De meeste mensen weten het.", "{أغلبية/أغلب} الناس {كايعرفو/عارفين}{ها/ هادشي/}", "*ʾaġlabiyyət n-nās kayʿərfu*.", x="أغلبية"),
    iv(PL, "ف القرية كاين ___ د الصداع.", "In het dorp is er minder lawaai.", ["قل", "قد", "أحسن"], "«قل د».", x="قل"),
    an(PL, "من جهة قريب، ومن جهة أخرى غالي.", "mən jiha qrīb, u mən jiha uxra ġāli.", ["aan de ene kant {is het /}{dichtbij/dicht bij}{,/} {en /maar /}aan de andere kant {is het /}duur"], "Twee kanten.", x="من جهة"),
    lu(PL, "البقرات كايشربو من الواد", "Waaruit drinken de koeien?", ["uit de rivier", "uit de put", "uit een emmer"], "*mən l-wād*."),
    # Fases en nadruk
    iv(SP, "بدينا ___ مع التمنية.", "We begonnen om acht uur te eten.", ["كاناكلو", "كلينا", "كاياكلو"], "Wij + *ka-*.", x="تيران"),
    mk(SP, "Wat betekent «رجعات كاتخدم»?", ["Ze werkt weer.", "Ze kwam terug van haar werk.", "Ze werkt niet meer."], "«رجع» + *ka-*: weer.", x="رجع كايلعب"),
    vt(SP, "Zet «ربح» (winnen) in de verleden tijd:", "rbeh", "ana hiya huma", "*rbəḥt, rəbḥat, rəbḥu*."),
    vh(FI, "Vervoeg in het heden: «غنى» (zingen)", "ghenna", "ana hiya hna", "*kanġənni, katġənni, kanġənniw*."),
    iv(NA_, "ديك المسرحية، ما فهمت___.", "Dat toneelstuk begreep ik niet.", ["هاش", "وش", "همش"], "Vrouwelijk.", x="مسرحية"),
    na(NA_, "Deze film heb ik gezien.", "{هاد/هادا} الفيلم{،/} شفتو", "*had l-film, šəftu*.", x="شفتو"),
    mk(FI, "Welk oordeel is negatief?", ["ما فيه ما يتشاف", "كايستاهل", "خاصك تشوفو"], "Niks aan.", x="ما فيه ما يتشاف"),
    # Duur, oorzaak
    iv(MG, "هادي ست شهور ___ كانقلبو على دار.", "We zoeken al zes maanden een huis.", ["وحنا", "باش", "ما"], "«و» + wie."),
    mk(MG, "Wat betekent «هادي عام باش مات»?", ["Hij is een jaar geleden overleden.", "Hij is al een jaar ziek.", "Hij overlijdt over een jaar."], "«باش» + verleden: geleden.", x="مات"),
    na(MG, "Ik werk hier al drie jaar. (een man)", "هادي {تلت سنين/ثلاث سنين/تلات سنين} {وأنا/وانا} {خدام/كانخدم} هنا", "*hādi tlət snīn u āna xəddām hna*.", x="خدام"),
    iv(PE, "وقفني البوليس ___ السرعة.", "De politie hield me aan vanwege de snelheid.", ["على ود", "حيت", "داكشي علاش"], "Ding: «على ود».", x="سرعة"),
    od(PE, "De accu was leeg, daarom kwam ik te laat.", "البطري كان ميت، داكشي علاش جيت معطل.", "Oorzaak → gevolg."),
    lu(PE, "ماشي بالعاني، زلقات ليا من يدي", "Wat zegt deze persoon?", ["Het was niet expres, het gleed uit mijn hand.", "Het was expres, ik gooide het weg.", "Ik gleed uit op straat."], "*māši b l-ʿāni*."),
    # Spreekwoorden en interview
    mk(SW, "Iemand rijdt je bijna aan omdat hij haast heeft.", ["اللي زربو ماتو", "الجار قبل الدار", "الفلوس وسخ الدنيا"], "Haast is nooit goed.", x="اللي زربو ماتو"),
    iv(SW, "ما كاين ___ بلا عافية.", "Waar rook is, is vuur.", ["دخان", "حنش", "حبل"], "Rook.", x="دخان"),
    mk(IN, "Welke vraag is open?", ["كيفاش كانت أول سيمانة؟", "واش كنتي خايف؟", "واش جيتي ف الباطو؟"], "*Hoe*.", x="كيفاش"),
    an(IN, "حكات ليا بلي هاجرات بوحدها.", "ḥkāt liya bəlli hājrat b-wəḥdha.", ["{ze/zij} vertelde me dat {ze/zij} {alleen/in haar eentje} {emigreerde/was geëmigreerd/is geëmigreerd/geëmigreerd was}", "{ze/zij} heeft me verteld dat {ze/zij} {alleen/in haar eentje} {emigreerde/was geëmigreerd/is geëmigreerd/geëmigreerd is}"], "«بلي»: dat.", x="هاجر"),
    lu(IN, "على حساب ما قال، هو اللي ماركا البيت", "Wat hoor je?", ["Volgens hem scoorde hij.", "Volgens mij scoorde hij niet.", "Hij zag wie er scoorde."], "*ʿla ḥsāb ma qāl*."),
    na(IN, "Bedankt voor uw tijd.", "شكرا على {وقتك/الوقت ديالك}", "*šukran ʿla wəqtək*.", x="شكرا على وقتك"),
]
assert len(toets) == 40, len(toets)
les(2, 7, "PT7", "Periodetoets 7", "Alle leerdoelen van periode 7 (les 73 tot en met 84)", ["**Getoetst:** formules bij feest, bruiloft, geboorte en rouw (L73–L75).", "**Getoetst:** verkleinwoorden en vergelijken (L76–L78).", "**Getoetst:** fases, nadruk, duur en oorzaak (L79–L82).", "**Getoetst:** spreekwoorden en verslag doen (L83, L84).", "Geslaagd vanaf 70%. Maak eerst de herhalingslessen H19, H20 en H21."], [], [], [], toets, typ="periodetoets")
