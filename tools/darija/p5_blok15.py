"""Darija, jaar 2 periode 5 blok 15: L57 t/m L60, H15 en PT5.  Gebruik: py tools/darija/p5_blok15.py (na werkwoorden_p5.py)"""
from dlib import *
tags(da_nog="Al, nog, net en nog nooit", da_elkaar="Elkaar en jezelf", da_karakter="Karakter en gevoel", da_verteltijden="Alle verteltijden samen")
V, D, LE, LU, VE, VR, VT, HH, KA, GV = "da-woorden", "da-gesprek", "da-lezen", "da-luisteren", "da-vertellen", "da-vroeger", "da-verleden", "da-hem-haar", "da-kaal", "da-gevoel"
BI, OB, VO, BS, ZW = "da-bijzin", "da-onbepaald", "da-volgorde", "da-beschrijven", "da-zwak"
RC, VD, DB, WO, LY, RP = "da-recept", "da-verdubbeld", "da-dubbel", "da-wonen", "da-lijdend", "da-reparatie"
NO, EL, KR, VTT = "da-nog", "da-elkaar", "da-karakter", "da-verteltijden"

# ───────────────────────────── L57 ─────────────────────────────
wd = woorden(2, 5, "L57", """
مازال ما | māzāl ma | nog niet | uitdrukking
باقي ما | bāqi ma | nog niet | uitdrukking | Hetzelfde als «مازال ما»; vooral in en rond Casablanca.
عاد | ʿād | net, pas | bijwoord
يالاه جيت | yaḷḷāh jīt | ik kom net binnen | uitdrukking
عمرني ما | ʿəmmərni ma | ik heb nog nooit | uitdrukking | Hetzelfde als «عمري ما».
عمرك | ʿəmmrək | ooit (heb je ooit) | uitdrukking | In een vraag: *wāš ʿəmmrək …?*
شحال من مرة | šḥāl mən mərra | hoe vaak;al vaak | uitdrukking
من قبل | mən qbəl | eerder, vroeger | bijwoord
كيفما العادة | kīfma l-ʿāda | zoals gewoonlijk | uitdrukking
تجربة | təjriba | ervaring | zelfstandig naamwoord
متحف | mətḥəf | museum | zelfstandig naamwoord
صحرا | ṣəḥra | woestijn | zelfstandig naamwoord | | صحراء
جمل | jməl | kameel | zelfstandig naamwoord
شلال | šəllāl | waterval | zelfstandig naamwoord
قصبة | qaṣba | kasba, oude vesting | zelfstandig naamwoord
سيرك | sirk | circus | zelfstandig naamwoord
مغامرة | muġāmara | avontuur | zelfstandig naamwoord
تعرضت | tʿərrəḍt | ik kreeg te maken met | werkwoord | Met «ل»: «تعرضت لكسيدة».
سبق ليا | sbəq liya | ik heb al eens | uitdrukking
آخر مرة | āxir mərra | de laatste keer | uitdrukking
""")
gr = [
    gram("Nog wel en nog niet: māzāl",
        vb("""مازال كانقرا. | māzāl kanqra. | Ik studeer nog.
مازال ما كليت. | māzāl ma klīt. | Ik heb nog niet gegeten.
باقي ما جاش. | bāqi ma jāš. | Hij is er nog niet."""),
        tekst("«مازال» en «باقي» betekenen allebei *nog*. Komt er «ما» achter, dan is het *nog niet*. De «ش» mag dan weg: *māzāl ma klīt* of *māzāl ma klītš*."),
        waarom("Eigenlijk is «مازال» zelf al een ontkenning: *het hield niet op*. *Ik hield niet op met studeren* is *ik studeer nog*. Daarom is één extra «ما» genoeg om er *nog niet* van te maken."),
        letop("Op de vraag «كليتي؟» is «مازال» in je eentje een volledig antwoord: *nog niet*.")),
    gram("Net en pas: ʿād",
        vb("""عاد وصلت. | ʿād wṣəlt. | Ik ben net aangekomen.
يالاه خرج هادي دقيقة. | yaḷḷāh xrəj hādi dqīqa. | Hij is net weg, een minuut geleden.
غسل يديك عاد كول. | ġsəl yəddīk ʿād kūl. | Was je handen, dan pas mag je eten."""),
        tabel(["Woord", "Vraag die het beantwoordt", "Nederlands"], [
            ["عاد + verleden", "hoe kort geleden?", "net"], ["عاد + opdracht", "wat moet eerst?", "dan pas"], ["يالاه + verleden", "hoe kort geleden?", "net, nog maar net"]], []),
        waarom("*Net* en *pas* lijken twee dingen, maar het idee is één: het punt is **nu pas** bereikt. Bij een gebeurtenis is dat *zojuist*, bij een opdracht *niet eerder dan*.")),
    gram("Ooit en nooit",
        vb("""واش عمرك ركبتي على الجمل؟ | wāš ʿəmmrək rkəbti ʿla j-jməl? | Heb je ooit op een kameel gereden?
لا، عمرني ما ركبت عليه. | la, ʿəmmərni ma rkəbt ʿlīh. | Nee, ik heb er nog nooit op gereden.
إييه، ركبت شحال من مرة. | iyyəh, rkəbt šḥāl mən mərra. | Ja, ik heb het al vaak gedaan."""),
        tabel(["Wie", "Ooit?", "Nooit"], [
            ["ik", "عمرني|ʿəmmərni", "عمرني ما|ʿəmmərni ma"], ["jij", "عمرك|ʿəmmrək", "عمرك ما|ʿəmmrək ma"], ["hij", "عمرو|ʿəmmru", "عمرو ما|ʿəmmru ma"], ["zij", "عمرها|ʿəmmərha", "عمرها ما|ʿəmmərha ma"], ["wij", "عمرنا|ʿəmmərna", "عمرنا ما|ʿəmmərna ma"]], [1, 2]),
        waarom("«عمر» is *leven, leeftijd*. *Mijn leven niet zag ik de zee* is *ik heb de zee nog nooit gezien*. In een vraag zonder «ما» wordt het *in jouw leven?*, dus *ooit?*"),
        letop("Na «عمرني ما» komt **geen** «ش». Eén ontkenning is genoeg.")),
    gram("Gesprek: ervaringen uitwisselen",
        vb("""واش عمرك مشيتي للصحرا؟ | wāš ʿəmmrək mšīti l-ṣ-ṣəḥra? | Ben je ooit in de woestijn geweest?
لا، مازال. ونتا؟ | la, māzāl. u nta? | Nee, nog niet. En jij?
يالاه رجعت منها! نعسنا تحت النجوم. | yaḷḷāh rjəʿt mənha! nʿəsna təḥt n-njūm. | Ik kom er net vandaan! We sliepen onder de sterren.
وركبتي على الجمل؟ | u rkəbti ʿla j-jməl? | En heb je op een kameel gereden?
كيفما العادة، طحت منو! عمرني ما ضحكت بحال هاكداك. | kīfma l-ʿāda, ṭəḥt mənnu! ʿəmmərni ma ḍḥəkt bḥāl hākdāk. | Zoals gewoonlijk viel ik eraf! Ik heb nog nooit zo gelachen.
خاصني حتى أنا نمشي. باقي ما شفت والو ف المغرب. | xəṣṣni ḥtta āna nəmši. bāqi ma šəft wālu f l-məġrib. | Ik moet ook gaan. Ik heb nog niets van Marokko gezien."""),
        letop("«هاكداك» (*hākdāk*) is *zo, op die manier*; dichtbij zeg je «هاكدا» (*hākda*).")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "متحف | museum\nصحرا | woestijn\nجمل | kameel\nشلال | waterval\nمغامرة | avontuur"),
        ko(NO, "عاد | net, pas\nمن قبل | eerder\nآخر مرة | de laatste keer\nكيفما العادة | zoals gewoonlijk\nشحال من مرة | al vaak"),
        lu(NO, "باقي ما فطرتش", "Wat hoor je?", ["Ik heb nog niet ontbeten.", "Ik heb net ontbeten.", "Ik ontbijt nooit."], "*bāqi ma*: nog niet."),
        mk(NO, "Iemand vraagt «خرج كريم؟». Hij is er nog. Wat zeg je?", ["مازال", "عاد خرج", "عمرو"], "*Nog niet.*", x="مازال ما"),
    ]),
    ("Nog, net, nooit", [
        iv(NO, "___ ما شفت هاد الفيلم، يالاه نتفرجو فيه!", "Ik heb deze film nog niet gezien, laten we hem kijken!", ["مازال", "عاد", "ديما"], "*Nog niet*: «مازال ما».", x="مازال ما"),
        iv(NO, "الخبز سخون، ___ خرج من الفران.", "Het brood is warm, het komt net uit de oven.", ["عاد", "مازال", "عمرو"], "*Net*: «عاد».", x="عاد"),
        iv(NO, "ختي ___ ما ركبات ف الطيارة.", "Mijn zus heeft nog nooit gevlogen.", ["عمرها", "عمرني", "عمرو"], "Zij: *ʿəmmərha*.", x="عمرني ما"),
        mk(NO, "Welke zin is goed?", ["عمرني ما شربت القهوة", "عمرني شربتش القهوة", "ما عمرني القهوة"], "«عمرني ما» zonder «ش».", x="عمرني ما"),
        mk(NO, "Wat betekent «كمل خدمتك عاد خرج»?", ["Maak je werk af, dan pas mag je weg.", "Je bent net klaar en vertrokken.", "Ga weg en werk nog niet."], "«عاد» + opdracht: dan pas.", x="عاد"),
        lu(NO, "واش عمرك جربتي الحمام المغربي؟", "Wat wordt er gevraagd?", ["of je de hammam ooit hebt geprobeerd", "of je net uit de hammam komt", "of je nog naar de hammam gaat"], "*ʿəmmrək*: ooit."),
    ]),
    ("Zinnen bouwen", [
        od(NO, "We hebben de foto's nog niet gezien.", "مازال ما شفنا التصاور.", "«مازال» vooraan.", ["التصاور مازال ما شفنا."]),
        od(NO, "De laatste keer dat ik in Marokko was, was in de zomer.", "آخر مرة كنت ف المغرب كانت ف الصيف.", "«مرة» is vrouwelijk: *kānət*."),
        lu(NO, "سبق ليا زرت هاد المتحف", "Wat zegt deze persoon?", ["Ik ben hier al eens geweest.", "Ik ben hier nog nooit geweest.", "Ik wil hier graag heen."], "*sbəq liya*: het is me al voorgekomen."),
    ]),
    ("Vertalen", [
        an(NO, "عاد بديت كانفهم الدارجة.", "ʿād bdīt kanfhəm d-dārija.", ["ik {begin net/ben net begonnen/begin nu pas/begin pas} Darija te {begrijpen/verstaan}", "ik ben {net/nu pas/pas} begonnen Darija te {begrijpen/verstaan}"], "«عاد بديت»: ik ben net begonnen.", x="عاد"),
        an(NO, "عمرنا ما كلينا الجمل.", "ʿəmmərna ma klīna j-jməl.", ["{we/wij} hebben {nog /}nooit kameel gegeten", "{we/wij} aten nooit kameel"], "Wij: *ʿəmmərna*.", x="جمل"),
        na(NO, "Ik heb nog niet gegeten.", "{مازال/باقي} {/أنا }ما {كليت/كليتش}", "*māzāl ma klīt*.", x="مازال ما"),
        na(NO, "Ik ben net aangekomen.", "{عاد/يالاه} {وصلت/جيت}", "*ʿād wṣəlt*.", x="عاد"),
        na(NO, "Ben je ooit in Fes geweest? (tegen een man)", "{واش /}عمرك {مشيتي ل/كنتي ف}{ فاس/فاس}", "*wāš ʿəmmrək mšīti l-Fās?*", x="عمرك"),
    ]),
    ("Zelf spreken", [spreek(NO, "Stel hardop acht vragen met *wāš ʿəmmrək…?* en beantwoord ze zelf. Vertel daarna wat je nog niet hebt gedaan maar wel wilt, en wat je net hebt gedaan.",
        """واش عمرك شفتي الشلالات ديال أوزود؟ — لا، مازال ما مشيت. | wāš ʿəmmrək šəfti š-šəllālāt dyāl ʾŪzūd? — la, māzāl ma mšīt. | Heb je ooit de watervallen van Ouzoud gezien? — Nee, ik ben er nog niet geweest.
عاد كملت الدرس، ودابا غادي نرتاح. | ʿād kəmməlt d-dərs, u dāba ġādi nərtāḥ. | Ik heb net de les afgemaakt en nu ga ik uitrusten.""",
        ["Ik stelde acht vragen met *ʿəmmrək*.", "Ik antwoordde met *ʿəmmərni ma*, *māzāl* of *šḥāl mən mərra*.", "Ik vertelde iets met *ʿād*.", "Ik zette geen *-š* na *ʿəmmərni ma*."],
        "Een lekker spel voor onderweg: om de beurt iets noemen wat je nog nooit hebt gedaan.")]),
]
toets = [
    ko(V, "تجربة | ervaring\nقصبة | kasba\nسيرك | circus\nمغامرة | avontuur\nمتحف | museum"),
    mk(NO, "Wat betekent «مازال كايخدم»?", ["Hij werkt nog.", "Hij werkt nog niet.", "Hij is net begonnen."], "Zonder «ما»: *nog wel*.", x="مازال ما"),
    mk(NO, "Wat betekent «مازال ما خدم»?", ["Hij heeft nog niet gewerkt.", "Hij werkt nog.", "Hij heeft nooit gewerkt."], "Met «ما»: *nog niet*.", x="مازال ما"),
    mk(NO, "Welk woord betekent hetzelfde als «عاد» in «عاد جيت»?", ["يالاه", "مازال", "باقي"], "«يالاه جيت»: ik kom net binnen.", x="يالاه جيت"),
    mk(NO, "Hoe zeg je \"Hij heeft de zee nog nooit gezien\"?", ["عمرو ما شاف البحر", "عمرو شاف البحر", "عمري ما شاف البحر"], "Hij: *ʿəmmru ma*.", x="عمرني ما"),
    lu(NO, "شحال من مرة قلت ليك سد الباب!", "Wat zegt deze persoon?", ["Hoe vaak heb ik je gezegd de deur dicht te doen!", "Hoeveel deuren heb je dichtgedaan?", "Ik heb nooit gezegd dat de deur dicht moest."], "*šḥāl mən mərra*."),
    lu(NO, "جداتي عمرها ما خرجات من الدوار", "Wat hoor je over oma?", ["Ze is nog nooit uit het dorp geweest.", "Ze is net uit het dorp vertrokken.", "Ze woont niet meer in het dorp."], "*ʿəmmərha ma xərjat*."),
    iv(NO, "القهوة ___ سخونة، شربها!", "De koffie is nog warm, drink hem op!", ["مازال", "عاد", "عمرو"], "*Nog*: «مازال».", x="مازال ما"),
    iv(NO, "تسنى، ___ ما ساليت.", "Wacht, ik ben nog niet klaar.", ["باقي", "عاد", "من قبل"], "*Nog niet*: «باقي ما».", x="باقي ما"),
    od(NO, "Heb je hier eerder gewerkt?", "واش خدمتي هنا من قبل؟", "«من قبل» op het eind.", ["واش من قبل خدمتي هنا؟"]),
    an(NO, "هادي أول مرة كانشوف الصحرا.", "hādi ʾuwwəl mərra kanšūf ṣ-ṣəḥra.", ["dit is de eerste keer dat ik de woestijn zie", "het is de eerste keer dat ik de woestijn zie"], "Na «أول مرة» meteen het werkwoord.", x="صحرا"),
    na(NO, "Hij is net weggegaan.", "{/هو }{عاد/يالاه} {خرج/مشا}", "*ʿād xrəj*.", x="عاد"),
    na(NO, "Ik heb nog nooit op een kameel gereden.", "{عمرني/عمري} ما ركبت {على/ف/فوق} {الجمل/جمل/شي جمل}", "*ʿəmmərni ma rkəbt ʿla j-jməl*.", x="عمرني ما"),
]
les(2, 5, "L57", "Al, nog, nog nooit", "Over ervaringen praten", ["zeggen dat iets nog niet, net of nog nooit is gebeurd.", "vragen of iemand iets ooit heeft gedaan.", "ervaringen uitwisselen."], wd, gr, oef, toets)

# ───────────────────────────── L58 ─────────────────────────────
wd = woorden(2, 5, "L58", """
بعضياتنا | bəʿḍiyyātna | elkaar (wij) | voornaamwoord | | بعضنا
بعضياتكم | bəʿḍiyyātkum | elkaar (jullie) | voornaamwoord | | بعضكم
بعضياتهم | bəʿḍiyyāthum | elkaar (zij) | voornaamwoord | | بعضهم
راسي | rāsi | mezelf;mijn hoofd | voornaamwoord
راسك | rāsək | jezelf;je hoofd | voornaamwoord
بوحدي | b-wəḥdi | in mijn eentje, zelf | bijwoord
تفاهمنا | tfāhəmna | we werden het eens;we konden het goed vinden | werkwoord
تعارفنا | tʿārəfna | we leerden elkaar kennen | werkwoord
تخاصمنا | txāṣəmna | we kregen ruzie | werkwoord
تصالحنا | tṣālḥna | we maakten het goed | werkwoord
تعاونا | tʿāwənna | we hielpen elkaar | werkwoord
تفارقنا | tfārəqna | we gingen uit elkaar | werkwoord
تعانقنا | tʿānəqna | we omhelsden elkaar | werkwoord
خطيبي | xṭībi | mijn verloofde (man) | zelfstandig naamwoord
خطيبتي | xṭībti | mijn verloofde (vrouw) | zelfstandig naamwoord
علاقة | ʿalāqa | relatie, band | zelfstandig naamwoord
ثقة | tiqa | vertrouwen | zelfstandig naamwoord | | تقة
كانتيق ف | kantīq f | ik vertrouw | uitdrukking
كانحتارم | kanḥtārəm | ik respecteer | werkwoord | | كانحترم
كانغير | kanġīr | ik ben jaloers | werkwoord
تهلا ف راسك | thəlla f rāsək | pas goed op jezelf | uitdrukking | | تهلا فراسك
سبب | səbəb | reden, oorzaak | zelfstandig naamwoord | | سبة
""")
gr = [
    gram("Samen iets doen: t- met een lange ā",
        vb("""تعارفنا ف الجامعة. | tʿārəfna f j-jāmiʿa. | We leerden elkaar kennen op de universiteit.
تخاصمو على والو. | txāṣmu ʿla wālu. | Ze kregen ruzie om niets."""),
        tekst("Je kent *tlāqa* (*elkaar ontmoeten*) al. Er is een hele familie: **t-** ervoor en een **lange ā** na de eerste letter. Het betekent: twee mensen doen het **over en weer**."),
        tabel(["Eén kant", "Over en weer", "Nederlands"], [
            ["عرف|ʿrəf", "تعارف|tʿārəf", "kennen / elkaar leren kennen"], ["فهم|fhəm", "تفاهم|tfāhəm", "begrijpen / het eens worden"], ["عاون|ʿāwən", "تعاون|tʿāwən", "helpen / elkaar helpen"], ["شاف|šāf", "تشاوف|tšāwəf", "zien / elkaar zien"]], [0, 1]),
        waarom("Het is weer die *t-* uit les 56: het komt naar je toe. Maar nu komt het van **twee kanten** tegelijk. De lange *ā* geeft als het ware ruimte voor die tweede persoon."),
        letop("Alleen gebruiken bij meer mensen: *tʿārəfna, tʿārəftu, tʿārfu*. Over één persoon zeg je met «مع» erbij: «تخاصمت مع خويا» (*ik kreeg ruzie met mijn broer*).")),
    gram("Elkaar: bəʿḍiyyāt-",
        vb("""كانبغيو بعضياتنا. | kanbġīw bəʿḍiyyātna. | We houden van elkaar.
كايهضرو مع بعضياتهم كل نهار. | kayhəḍru mʿa bəʿḍiyyāthum kul nhār. | Ze praten elke dag met elkaar."""),
        tekst("Heeft een werkwoord geen vorm met *t-ā*, gebruik dan **bəʿḍiyyāt** + uitgang: *-na, -kum, -hum*."),
        waarom("«بعض» is *sommigen, een deel*. *Het ene deel van ons houdt van het andere deel*: elkaar. De uitgang past bij wie het zijn, dus *wij … -na*, *zij … -hum*.")),
    gram("Mezelf en in mijn eentje",
        vb("""شفت راسي ف المراية. | šəft rāsi f l-mrāya. | Ik zag mezelf in de spiegel.
درت هادشي بوحدي. | dərt hādši b-wəḥdi. | Ik heb dit helemaal zelf gedaan.
تهلاي ف راسك! | thəllāy f rāsək! | Pas goed op jezelf! (tegen een vrouw)"""),
        tabel(["Wie", "Zelf", "In zijn eentje"], [
            ["ik", "راسي|rāsi", "بوحدي|b-wəḥdi"], ["jij", "راسك|rāsək", "بوحدك|b-wəḥdək"], ["hij", "راسو|rāsu", "بوحدو|b-wəḥdu"], ["zij", "راسها|rāsha", "بوحدها|b-wəḥdha"], ["wij", "راسنا|rāsna", "بوحدنا|b-wəḥdna"]], [1, 2]),
        waarom("*Rās* is je hoofd, en je hoofd staat voor jou. Het Nederlands doet iets vergelijkbaars met *lijf*: *iets aan den lijve ondervinden*. *Ik ken mijn hoofd* is dus gewoon *ik ken mezelf*.")),
    gram("Gesprek: hoe hebben jullie elkaar ontmoet?",
        vb("""كيفاش تعارفتو نتا ومراتك؟ | kīfāš tʿārəftu nta u mrātək? | Hoe hebben jij en je vrouw elkaar leren kennen?
كنا كانقراو مجموعين. ف اللول كنا غير كانتخاصمو! | kunna kanqrāw məjmūʿīn. f l-luwwəl kunna ġīr kantxāṣmu! | We studeerden samen. In het begin maakten we alleen maar ruzie!
وعلاش؟ | u ʿlāš? | Waarom?
كنت كانغير منها، حيت كانت حسن مني ف كلشي. | kunt kanġīr mənha, ḥīt kānət ḥsən mənni f kulši. | Ik was jaloers op haar, omdat ze in alles beter was dan ik.
ومن بعد؟ | u mən bəʿd? | En daarna?
واحد النهار تعاونا ف واحد المشروع، وتفاهمنا. | wāḥəd n-nhār tʿāwənna f wāḥəd l-məšrūʿ, u tfāhəmna. | Op een dag werkten we samen aan een project, en het klikte.
ودابا كانتيقو ف بعضياتنا. هادا هو السر! | u dāba kantīqu f bəʿḍiyyātna. hāda huwa s-sərr! | En nu vertrouwen we elkaar. Dat is het geheim!"""),
        letop("«كانغير من» is jaloers zijn **op** iemand; «كانغير على» is je geliefde of familie willen beschermen. Het verschil is groot!")),
]
oef = [
    ("Woorden herkennen", [
        ko(EL, "تعارفنا | we leerden elkaar kennen\nتخاصمنا | we kregen ruzie\nتصالحنا | we maakten het goed\nتفارقنا | we gingen uit elkaar\nتعانقنا | we omhelsden elkaar"),
        ko(V, "علاقة | relatie\nثقة | vertrouwen\nسبب | reden\nخطيبي | mijn verloofde (man)\nبوحدي | in mijn eentje"),
        lu(EL, "تهلا ف راسك", "Wat hoor je?", ["Pas goed op jezelf.", "Kijk naar jezelf.", "Doe het zelf."], "Een warme groet bij het afscheid."),
        mk(EL, "Wat is de goede volgorde?", ["تخاصمنا، ومن بعد تصالحنا", "تصالحنا، ومن بعد تعارفنا", "تفارقنا، ومن بعد تعارفنا"], "Eerst ruzie, dan goedmaken.", x="تصالحنا"),
    ]),
    ("Over en weer", [
        vt(EL, "Zet «تفاهم» (het eens worden) in de verleden tijd:", "tfahem", "hna ntuma huma", "*tfāhəmna, tfāhəmtu, tfāhmu*."),
        vh(EL, "Zet «تخاصم» (ruziemaken) in het heden:", "tkhasem", "ana hna huma", "*kantxāṣəm, kantxāṣmu*."),
        iv(EL, "خوتي كايتخاصمو مع ___ ديما.", "Mijn broers maken altijd ruzie met elkaar.", ["بعضياتهم", "بعضياتنا", "راسهم"], "Zij: *-hum*.", x="بعضياتهم"),
        iv(EL, "واش كاتعرفو ___؟", "Kennen jullie elkaar?", ["بعضياتكم", "بعضياتهم", "راسك"], "Jullie: *-kum*.", x="بعضياتكم"),
        mk(EL, "Hoe zeg je \"Ik kreeg ruzie met mijn zus\"?", ["تخاصمت مع ختي", "تخاصمت بعضياتنا", "تخاصمنا ختي"], "Eén persoon + «مع».", x="تخاصمنا"),
        mk(EL, "Wat betekent «كايهضر مع راسو»?", ["Hij praat tegen zichzelf.", "Hij praat over zijn hoofd.", "Ze praten met elkaar."], "«راسو»: zichzelf.", x="راسي"),
    ]),
    ("Zinnen bouwen", [
        od(EL, "We helpen elkaar altijd.", "حنا ديما كانتعاونو مع بعضياتنا.", "*T-ā* en «مع بعضياتنا».", ["حنا كانتعاونو ديما مع بعضياتنا.", "حنا كانتعاونو مع بعضياتنا ديما."]),
        od(EL, "Mijn dochter heeft zich helemaal zelf aangekleed.", "بنتي لبسات حوايجها بوحدها.", "«بوحدها»: in haar eentje."),
        lu(EL, "تصالحو حيت كايحتارمو بعضياتهم", "Waarom maakten ze het goed?", ["omdat ze elkaar respecteren", "omdat ze elkaar kennen", "omdat ze jaloers zijn"], "*kayḥtārmu bəʿḍiyyāthum*."),
    ]),
    ("Vertalen", [
        an(EL, "ما كانتيقوش ف بعضياتنا.", "ma kantīqūš f bəʿḍiyyātna.", ["{we/wij} vertrouwen elkaar niet"], "«كانتيق ف»: vertrouwen.", x="كانتيق ف"),
        an(EL, "كانعيش بوحدي ولكن ماشي بوحداني.", "kanʿīš b-wəḥdi walākin māši b-wəḥdāni.", ["ik woon alleen{,/} maar ik ben niet eenzaam", "ik leef alleen{,/} maar ik ben niet eenzaam", "ik {woon/leef} alleen{,/} maar niet eenzaam"], "«بوحداني»: eenzaam.", x="بوحدي"),
        na(EL, "We houden van elkaar.", "{/حنا }كانبغيو {بعضياتنا/بعضنا}", "*kanbġīw bəʿḍiyyātna*.", x="بعضياتنا"),
        na(EL, "Ik heb het zelf gedaan.", "{/أنا }{درتو/درتها/درت هادشي/درت هاد الشي} {بوحدي/براسي}", "*dərtu b-wəḥdi*.", x="بوحدي"),
        na(EL, "Hoe leerden jullie elkaar kennen?", "كيفاش تعارفتو{/ مع بعضياتكم}", "*kīfāš tʿārəftu?*", x="تعارفنا"),
    ]),
    ("Zelf spreken", [spreek(EL, "Vertel hardop het verhaal van een vriendschap of liefde: hoe jullie elkaar leerden kennen, een ruzie, hoe jullie het goedmaakten en waarom jullie elkaar vertrouwen.",
        """تعارفت مع صاحبي ف المدرسة. كنا كانلعبو الكورة مجموعين. | tʿārəft mʿa ṣāḥbi f l-mədrāsa. kunna kanləʿbu l-kūra məjmūʿīn. | Ik leerde mijn vriend op school kennen. We voetbalden samen.
مرة تخاصمنا وما هضرناش سيمانة. من بعد عيط ليا وتصالحنا. | mərra txāṣəmna u ma hḍərnāš sīmāna. mən bəʿd ʿəyyəṭ liya u tṣālḥna. | Eén keer kregen we ruzie en praatten we een week niet. Daarna belde hij me en maakten we het goed.""",
        ["Ik gebruikte vier werkwoorden met *t-* en een lange *ā*.", "Ik gebruikte *bəʿḍiyyātna* minstens twee keer.", "Ik gebruikte *rāsi* of *b-wəḥdi*.", "Mijn verhaal had een begin, midden en eind."],
        "Vraag een Marokkaans echtpaar hoe ze elkaar leerden kennen. Ze vertellen allebei een andere versie.")]),
]
toets = [
    ko(EL, "تعاونا | we hielpen elkaar\nتفاهمنا | we werden het eens\nراسك | jezelf\nخطيبتي | mijn verloofde (vrouw)\nكانغير | ik ben jaloers"),
    mk(EL, "Waaraan herken je een *over en weer*-werkwoord?", ["*t-* en een lange *ā*", "een dubbele middelste letter", "een *-ī-* voor de uitgang"], "*tʿārəf, tfāhəm, txāṣəm*."),
    mk(EL, "Wat betekent «تعاونو»?", ["Ze hielpen elkaar.", "Ze hielpen hem.", "Help hem."], "Over en weer.", x="تعاونا"),
    mk(EL, "Welke uitgang past: «حنا كانعرفو بعضيات…»?", ["نا", "هم", "كم"], "Wij: *-na*.", x="بعضياتنا"),
    mk(EL, "Wat zeg je bij een afscheid voor lange tijd?", ["تهلا ف راسك", "تخاصمنا", "بصحتك"], "*Pas goed op jezelf.*", x="تهلا ف راسك"),
    lu(EL, "تفارقو هادي عام، ولكن مازال صحاب", "Hoe is het nu tussen hen?", ["Ze zijn uit elkaar, maar nog vrienden.", "Ze zijn weer samen.", "Ze praten niet meer met elkaar."], "*māzāl ṣḥāb*: nog vrienden."),
    lu(EL, "بنتي كاتعرف تاكل بوحدها", "Wat kan de dochter?", ["zelf eten", "zelf koken", "alleen thuis blijven"], "*tākul b-wəḥdha*."),
    iv(EL, "تلاقاو ف المحطة و___.", "Ze ontmoetten elkaar op het station en omhelsden elkaar.", ["تعانقو", "تعانقنا", "تفارقو"], "Zij (groep): *-u*.", x="تعانقنا"),
    iv(EL, "خاصك تيق ف ___.", "Je moet in jezelf geloven.", ["راسك", "بعضياتكم", "بوحدك"], "*Vertrouw op je hoofd.*", x="راسك"),
    od(EL, "Wat is de reden dat jullie ruzie kregen?", "شنو هو السبب اللي تخاصمتو عليه؟", "«عليه» wijst terug naar «السبب»."),
    an(EL, "العلاقة بلا ثقة ما كاتدومش.", "l-ʿalāqa bla tiqa ma kaddūmš.", ["een {relatie/band} zonder vertrouwen {duurt niet/duurt niet lang/houdt geen stand/houdt niet lang stand}"], "«كاتدوم»: ze duurt.", x="ثقة"),
    na(EL, "We leerden elkaar op het werk kennen.", "{/حنا }تعارفنا ف الخدمة", "*tʿārəfna f l-xədma*.", x="تعارفنا"),
    na(EL, "Ik vertrouw je. (tegen een man)", "{/أنا }كانتيق {فيك/بيك}", "*kantīq fīk*.", x="كانتيق ف"),
]
les(2, 5, "L58", "Elkaar", "Over vriendschap en relaties", ["vertellen wat mensen met elkaar doen.", "*elkaar, mezelf* en *in mijn eentje* zeggen.", "over ruzie en goedmaken praten."], wd, gr, oef, toets)

# ───────────────────────────── L59 ─────────────────────────────
wd = woorden(2, 5, "L59", """
طبع | ṭbəʿ | karakter, aard | zelfstandig naamwoord
شخصية | šəxṣiyya | persoonlijkheid | zelfstandig naamwoord
كريم | krīm | gul | bijvoeglijk naamwoord
بخيل | bxīl | gierig | bijvoeglijk naamwoord | | زحمان
حنين | ḥnīn | lief, warmhartig | bijvoeglijk naamwoord
قاصح | qāṣəḥ | streng, hard | bijvoeglijk naamwoord
معگاز | məʿgāz | lui | bijvoeglijk naamwoord | | معكاز
مجتهد | mujtahid | ijverig | bijvoeglijk naamwoord
حشومي | ḥšūmi | verlegen | bijvoeglijk naamwoord
ضحوكي | ḍḥūki | vrolijk, lacherig | bijvoeglijk naamwoord
هضار | həḍḍār | praatgraag, een kletskous | bijvoeglijk naamwoord
عنيد | ʿnīd | koppig | bijvoeglijk naamwoord | | راسو قاصح
صبور | ṣbūr | geduldig | bijvoeglijk naamwoord | | صابر
مأدب | mʾəddəb | beleefd, welopgevoed | bijvoeglijk naamwoord | | مؤدب;مدب
مزعج | muzʿij | vervelend, irritant | bijvoeglijk naamwoord
واعر | wāʿər | geweldig, straf;moeilijk | bijvoeglijk naamwoord | Jongerentaal: *vet*.
حزين | ḥzīn | verdrietig | bijvoeglijk naamwoord
مصدوم | məṣdūm | geschokt | bijvoeglijk naamwoord
محرج | məḥrəj | in verlegenheid, opgelaten | bijvoeglijk naamwoord
متفائل | mutafāʾil | optimistisch | bijvoeglijk naamwoord
مضغوط | məḍġūṭ | gestrest, onder druk | bijvoeglijk naamwoord | | مسطريسي
كاعي | kāʿi | boos | bijvoeglijk naamwoord | | مگلوب
غيور | ġyūr | jaloers | bijvoeglijk naamwoord
قلبو بيض | qəlbu byəḍ | hij heeft een goed hart | uitdrukking | Letterlijk: *zijn hart is wit*.
""")
gr = [
    gram("Hoe iemand is en hoe iemand zich voelt",
        tabel(["Karakter (altijd)", "Gevoel (nu)", "Nederlands"], [
            ["عصبي|ʿaṣabi", "معصب|mʿəṣṣəb", "opvliegend / boos"], ["حشومي|ḥšūmi", "حشمان|ḥəšmān", "verlegen / beschaamd"], ["ضحوكي|ḍḥūki", "فرحان|fərḥān", "vrolijk / blij"], ["غيور|ġyūr", "كايغير|kayġīr", "jaloers van aard / nu jaloers"]], [0, 1]),
        waarom("Eén keer boos zijn maakt je geen boos mens. Het Darija heeft er aparte vormen voor. Met «ديما» kun je van een gevoel wel een karakter maken: «ديما معصب» (*altijd boos*).")),
    gram("Het patroon m-…: iets heeft het met je gedaan",
        vb("""أنا مضغوط هاد السيمانة. | āna məḍġūṭ had s-sīmāna. | Ik ben gestrest deze week.
كانت مصدومة ملي سمعات الخبار. | kānət məṣdūma məlli səmʿat l-xbār. | Ze was geschokt toen ze het nieuws hoorde."""),
        tabel(["Werkwoord", "Woord met m-", "Nederlands"], [
            ["سد|sədd", "مسدود|məsdūd", "gesloten"], ["كتب|ktəb", "مكتوب|məktūb", "geschreven"], ["صدم|ṣdəm", "مصدوم|məṣdūm", "geschokt"], ["عصب|ʿəṣṣəb", "معصب|mʿəṣṣəb", "boos (gemaakt)"], ["قلق|qəlləq", "مقلق|mqəlləq", "bezorgd (gemaakt)"]], [0, 1]),
        waarom("Zo'n *m-* maakt van een werkwoord een eigenschap: *gesloten, geschreven, geschokt*. Het Nederlands zet er *ge-* voor. Er zijn twee smaken: bij een gewone stam *mə-CC-ū-C* (*məktūb*), bij een dubbele letter alleen *m-* (*mʿəṣṣəb*)."),
        letop("Vrouw *-a*, groep *-īn*: *məṣdūma, məṣdūmīn*.")),
    gram("Iemand met het hoofd en het hart beschrijven",
        vb("""خويا راسو قاصح، ولكن قلبو بيض. | xūya rāsu qāṣəḥ, walākin qəlbu byəḍ. | Mijn broer is koppig, maar hij heeft een goed hart.
يدها طويلة! | yəddha ṭwīla! | Ze heeft lange vingers! (ze steelt)
دمو خفيف. | dəmmu xfīf. | Hij is grappig. (zijn bloed is licht)"""),
        tekst("Het patroon is: **persoon + lichaamsdeel met uitgang + eigenschap**: *mijn broer, zijn hoofd is hard*."),
        waarom("Karakter zit in het lichaam: een hard hoofd, een wit hart, licht bloed. Het Nederlands doet het ook: *hij is hardleers*, *zij heeft een groot hart*. In het Darija zet je de persoon los vooraan en zeg je dan iets over een stukje van hem.")),
    gram("Gesprek: de nieuwe chef",
        vb("""كي داير المدير الجديد؟ | ki dāyər l-mudīr j-jdīd? | Hoe is de nieuwe directeur?
شوية قاصح، ولكن معقول. ما كايغوتش. | šwiyya qāṣəḥ, walākin məʿqūl. ma kayġəwwətš. | Een beetje streng, maar eerlijk. Hij schreeuwt niet.
حسن من القديم! هداك كان ديما كاعي. | ḥsən mən l-qdīm! hadāk kān dīma kāʿi. | Beter dan de oude! Die was altijd boos.
إييه، وبخيل! عمرو ما خلص لينا قهوة. | iyyəh, u bxīl! ʿəmmru ma xəlləṣ līna qəhwa. | Ja, en gierig! Hij heeft nog nooit koffie voor ons betaald.
ونتي؟ كاتباني ليا مضغوطة. | u nti? katbāni liya məḍġūṭa. | En jij? Je lijkt me gestrest.
شوية. خاصني نكون صبورة. | šwiyya. xəṣṣni nkūn ṣbūra. | Een beetje. Ik moet geduldig zijn."""),
        letop("«كاتبان ليا…» (*katbān liya*) is *je lijkt me…*, tegen een vrouw «كاتباني ليا». Zo zeg je voorzichtig wat je ziet.")),
]
oef = [
    ("Woorden herkennen", [
        ko(KR, "كريم | gul\nبخيل | gierig\nمعگاز | lui\nمجتهد | ijverig\nعنيد | koppig"),
        ko(KR, "حزين | verdrietig\nمصدوم | geschokt\nمضغوط | gestrest\nمحرج | opgelaten\nكاعي | boos"),
        lu(KR, "قلبو بيض", "Wat voor iemand is hij?", ["iemand met een goed hart", "iemand die ziek is", "iemand die verlegen is"], "Een wit hart is een goed hart."),
        mk(KR, "Iemand praat de hele dag. Hoe noem je hem?", ["هضار", "حشومي", "صبور"], "Van «هضر»: praten.", x="هضار"),
    ]),
    ("Tegenstellingen en patronen", [
        mk(KR, "Wat is het tegenovergestelde van «بخيل»?", ["كريم", "عنيد", "مزعج"], "Gierig en gul.", x="كريم"),
        mk(KR, "Wat is **karakter**, geen gevoel van nu?", ["حشومي", "حشمان", "معصب"], "*ḥšūmi*: verlegen van aard.", x="حشومي"),
        iv(KR, "ختي ___، عمرها ما كاتعصب.", "Mijn zus is geduldig, ze wordt nooit boos.", ["صبورة", "صبور", "كاعية"], "Vrouw: *-a*.", x="صبور"),
        iv(KR, "كنا ___ ملي سمعنا الخبار.", "We waren geschokt toen we het nieuws hoorden.", ["مصدومين", "مصدوم", "مصدومة"], "Groep: *-īn*.", x="مصدوم"),
        vv(KR, "Maak het woord met *m-* (man):", [("سد (sluiten)", "مسدود", "məsdūd"), ("كتب (schrijven)", "مكتوب", "məktūb"), ("صدم (schokken)", "مصدوم", "məṣdūm")], "*mə-CC-ū-C*."),
        od(KR, "Mijn oom is streng, maar hij heeft een goed hart.", "عمي قاصح ولكن قلبو بيض.", "*Zijn hart is wit.*"),
    ]),
    ("Over mensen praten", [
        lu(KR, "كانت حشومية ف الصغر، ودابا ولات هضارة", "Hoe is zij veranderd?", ["van verlegen naar praatgraag", "van praatgraag naar verlegen", "van lui naar ijverig"], "*wəllāt həḍḍāra*."),
        lu(KR, "كاتبان ليا حزين اليوم. مالك؟", "Wat ziet deze persoon?", ["dat je verdrietig bent", "dat je boos bent", "dat je moe bent"], "*katbān liya ḥzīn*."),
        od(KR, "Ik ken niemand die zo koppig is als jij.", "ما كانعرف حتى واحد عنيد بحالك.", "«بحالك»: zoals jij."),
    ]),
    ("Vertalen", [
        an(KR, "الراجل اللي راسو قاصح ما كايسمع لحتى واحد.", "r-rājəl lli rāsu qāṣəḥ ma kaysməʿ l-ḥtta wāḥəd.", ["{de/een} man die koppig is{,/} luistert naar niemand", "{de/een} koppige man luistert naar niemand"], "Hard hoofd: koppig.", x="قاصح"),
        an(KR, "ولدي ذكي ولكن معگاز شوية.", "wəldi dki walākin məʿgāz šwiyya.", ["mijn zoon is {slim/intelligent}{,/} maar {een beetje lui/wat lui}"], "«شوية» achteraan.", x="معگاز"),
        na(KR, "Zij is gul.", "{/هي }كريمة", "*krīma*.", x="كريم"),
        na(KR, "Ik ben gestrest. (een man)", "{/أنا }{مضغوط/مسطريسي}", "*āna məḍġūṭ*.", x="مضغوط"),
        na(KR, "Waarom ben je boos? (tegen een man)", "علاش {/نتا }{كاعي/معصب/مگلوب/مقلق}", "*ʿlāš kāʿi?*", x="كاعي"),
    ]),
    ("Zelf spreken", [spreek(KR, "Beschrijf hardop het karakter van vijf mensen uit je familie, met een klein bewijs bij elke eigenschap. Vertel daarna hoe je je deze week voelde en waarom.",
        """جدي كريم بزاف: ديما كايعطي الفلوس للدراري. | jəddi krīm bəzzāf: dīma kayʿṭi l-flūs l-d-drāri. | Mijn opa is heel gul: hij geeft de kinderen altijd geld.
هاد السيمانة كنت مضغوط ف الخدمة، ولكن البارح ضحكت بزاف مع صحابي. | had s-sīmāna kunt məḍġūṭ f l-xədma, walākin l-bārəḥ ḍḥəkt bəzzāf mʿa ṣḥābi. | Deze week was ik gestrest op het werk, maar gisteren heb ik veel gelachen met mijn vrienden.""",
        ["Ik gebruikte minstens tien eigenschappen.", "Ik gaf bij elke eigenschap een voorbeeld.", "Ik maakte vrouwelijke vormen goed.", "Ik gebruikte *rāsu qāṣəḥ* of *qəlbu byəḍ*."],
        "Negatief over iemand? Begin met «ما نكدبش عليك» (*ik zal niet liegen*) en eindig met iets goeds: «ولكن قلبو بيض».")]),
]
toets = [
    ko(KR, "حنين | lief\nقاصح | streng\nمأدب | beleefd\nمتفائل | optimistisch\nغيور | jaloers"),
    mk(KR, "Wat betekent «راسو قاصح»?", ["Hij is koppig.", "Hij heeft hoofdpijn.", "Hij is slim."], "Een hard hoofd.", x="عنيد"),
    mk(KR, "Je neemt je oma overal mee naartoe en luistert altijd. Wat ben je?", ["صبور", "بخيل", "مزعج"], "Geduldig.", x="صبور"),
    mk(KR, "Welk woord hoort bij «كتب»?", ["مكتوب", "مسدود", "مضغوط"], "*Geschreven.*", x="كتبت"),
    mk(KR, "Wat betekent «دمو خفيف»?", ["Hij is grappig.", "Hij is ziek.", "Hij is mager."], "Licht bloed: humor.", x="ضحوكي"),
    lu(KR, "البنات ديالو مجتهدات ومأدبات", "Hoe zijn zijn dochters?", ["ijverig en beleefd", "lui maar beleefd", "ijverig maar verlegen"], "*mujtahidāt u mʾəddbāt*."),
    lu(KR, "كنت محرجة حيت نسيت سميتو", "Waarom voelde zij zich opgelaten?", ["Ze was zijn naam vergeten.", "Ze was te laat.", "Ze was haar geld vergeten."], "*nsīt smiytu*."),
    iv(KR, "جداتي ___، كاتعطينا ديما الحلوة.", "Oma is lief, ze geeft ons altijd snoep.", ["حنينة", "بخيلة", "كاعية"], "*ḥnīna*: warm van hart.", x="حنين"),
    iv(KR, "المدير ___ علينا حيت تعطلنا.", "De directeur is boos op ons omdat we te laat waren.", ["كاعي", "حزين", "متفائل"], "Boos op: «على».", x="كاعي"),
    od(KR, "Hij is streng, maar hij heeft nog nooit geschreeuwd.", "هو قاصح، ولكن عمرو ما غوت.", "«عمرو ما»: nog nooit."),
    an(KR, "نتي ضحوكية بحال ماماك.", "nti ḍḥūkiyya bḥāl māmāk.", ["{je/jij} bent {vrolijk/lacherig} {zoals/net als} je {moeder/mama}", "{je/jij} bent {net zo/even/zo} vrolijk als je {moeder/mama}"], "«بحال»: zoals.", x="ضحوكي"),
    na(KR, "Mijn broer is lui.", "خويا {معگاز/معكاز}", "*xūya məʿgāz*.", x="معگاز"),
    na(KR, "Zij was verdrietig.", "{/هي }كانت حزينة", "*kānət ḥzīna*.", x="حزين"),
]
les(2, 5, "L59", "Gevoelens en karakter", "Mensen van binnen beschrijven", ["iemands karakter beschrijven met voorbeelden.", "zeggen hoe ik me voel en waarom.", "woorden met *m-* herkennen, zoals *məktūb* en *mʿəṣṣəb*."], wd, gr, oef, toets)

# ───────────────────────────── L60 ─────────────────────────────
wd = woorden(2, 5, "L60", """
ذكرى | dikra | herinnering | zelfstandig naamwoord | | دكرى
عمري ما ننسى | ʿəmmri ma nənsa | ik zal nooit vergeten | uitdrukking
بحال إلا | bḥāl īla | alsof | voegwoord | | بحال يلا
مفاجأة | mufājaʾa | verrassing | zelfstandig naamwoord
تفاجأت | tfājəʾt | ik was verrast | werkwoord | | تفاجئت
حظ | ḥəḍḍ | geluk, het lot | zelfstandig naamwoord | | زهر
محظوظ | məḥḍūḍ | iemand die geluk heeft | bijvoeglijk naamwoord
ميداليا | midalya | medaille | zelfstandig naamwoord
سباق | sibāq | wedstrijd, race | zelfstandig naamwoord
فريق | farīq | team | zelfstandig naamwoord
جمهور | jumhūr | publiek | zelfstandig naamwoord
كانصفق | kanṣəffəq | ik klap, ik applaudisseer | werkwoord
دموع | dmūʿ | tranen | zelfstandig naamwoord (meervoud)
حضن | ḥḍən | hij omhelsde | werkwoord | | عنق
شعور | šuʿūr | gevoel | zelfstandig naamwoord
لحظة | ləḥḍa | moment | zelfstandig naamwoord
وداع | wadāʿ | afscheid | zelfstandig naamwoord
من نهار | mən nhār | sinds de dag dat | uitdrukking
""")
gr = [
    gram("Alle verteltijden op een rij",
        tabel(["Wat wil je zeggen?", "Vorm", "Voorbeeld"], [
            ["het gebeurde", "verleden", "ربحنا|rbəḥna"], ["het was aan de gang", "kunt + ka-", "كنت كانجري|kunt kanjri"], ["zo was de toestand", "kunt + deelwoord", "كنت گالس|kunt gāləs"], ["het was al gebeurd", "kunt + verleden", "كان مشا|kān mša"], ["het zou gebeuren", "kunt + ġādi", "كنت غادي نمشي|kunt ġādi nəmši"]], [2]),
        waarom("Al deze vormen beginnen met *kunt*, behalve de eerste. *Kunt* zet de camera op een moment in het verleden; het tweede woord zegt wat je op dat moment ziet: iets wat bezig is, een houding, iets wat al klaar is of iets wat nog moet komen.")),
    gram("Al gebeurd, en bijna gebeurd",
        vb("""ملي وصلنا، كان التران مشا. | məlli wṣəlna, kān t-trān mša. | Toen we aankwamen, was de trein al vertrokken.
كنت غادي نعيط ليك، ولكن نسيت. | kunt ġādi nʿəyyəṭ līk, walākin nsīt. | Ik zou je bellen, maar ik vergat het."""),
        tekst("*Kunt* + **verleden** = *had al*. *Kunt* + **ġādi** = *zou, was van plan*."),
        waarom("Voor *had gedaan* hoef je dus geen nieuwe vorm te leren. Je stapelt twee vormen die je allang kent: *ik was* + *ik vertrok* = *ik was al vertrokken*."),
        letop("Allebei de werkwoorden krijgen de persoon: *kunna mšīna, kānu mšāw*.")),
    gram("Alsof, en ik zal nooit vergeten",
        vb("""كانعقل عليه بحال إلا وقع البارح. | kanʿqəl ʿlīh bḥāl īla wqəʿ l-bārəḥ. | Ik herinner het me alsof het gisteren gebeurde.
عمري ما ننسى هداك النهار. | ʿəmmri ma nənsa hadāk n-nhār. | Ik zal die dag nooit vergeten.
من نهار تزوجنا، ما تفارقناش. | mən nhār tzəwwəjna, ma tfārəqnāš. | Sinds de dag dat we trouwden, zijn we niet uit elkaar geweest."""),
        waarom("«عمري ما» met verleden tijd is *ik heb nog nooit*; met de kale vorm is het *ik zal nooit*. De tijd van het tweede werkwoord draait de blik om, van achterom naar vooruit.")),
    gram("Een verhaal: de dag van de race",
        vb("""عمري ما ننسى النهار اللي ربحت فيه السباق. | ʿəmmri ma nənsa n-nhār lli rbəḥt fīh s-sibāq. | Ik zal de dag dat ik de race won nooit vergeten.
كان عندي سطاش العام. كانت الشمس طالعة والجمهور كايغوت. | kān ʿəndi səṭṭāš l-ʿām. kānət š-šəms ṭālʿa u j-jumhūr kayġəwwət. | Ik was zestien. De zon scheen en het publiek schreeuwde.
كنت كانجري اللول، وفجأة طحت! | kunt kanjri l-luwwəl, u fəjʾa ṭəḥt! | Ik liep voorop, en plotseling viel ik!
كانو كاملين دازو مني. كنت غادي نحبس. | kānu kāmlīn dāzu mənni. kunt ġādi nəḥbəs. | Iedereen was me al voorbij. Ik wilde ermee stoppen.
ساعتها شفت با كايصفق. نضت وجريت بحال إلا ما وقع والو. | sāʿətha šəft bba kayṣəffəq. nəḍt u jrīt bḥāl īla ma wqəʿ wālu. | Toen zag ik mijn vader klappen. Ik stond op en rende alsof er niets was gebeurd.
ف التالي وصلت اللول! با حضني والدموع ف عينيه. | f t-tāli wṣəlt l-luwwəl! bba ḥḍənni u d-dmūʿ f ʿīnīh. | Uiteindelijk kwam ik als eerste aan! Mijn vader omhelsde me met tranen in zijn ogen."""),
        letop("Zoek in dit verhaal alle vijf de vormen uit het eerste punt. Ze staan er bijna allemaal in.")),
]
T1 = "عمري ما ننسى النهار اللي تزادت فيه بنتي. كانت الربعة د الصباح وكانت كاتصب الشتا. كنا غاديين للسبيطار، والطوموبيل حبسات ف نص الطريق! كنت غادي نبكي. واحد الشيفور د الطاكسي وقف وعاوننا. ملي وصلنا، تزادت البنت من بعد عشرة د الدقايق. سميناها شتا؟ لا، سميناها نور!"
oef = [
    ("Woorden herkennen", [
        ko(V, "مفاجأة | verrassing\nحظ | geluk\nفريق | team\nجمهور | publiek\nدموع | tranen"),
        ko(V, "ذكرى | herinnering\nسباق | race\nلحظة | moment\nوداع | afscheid\nشعور | gevoel"),
        lu(VTT, "بحال إلا وقع البارح", "Wat hoor je?", ["alsof het gisteren gebeurde", "het gebeurde gisteren", "zoals gisteren"], "*bḥāl īla*: alsof."),
        mk(V, "Je team wint. Wat doet het publiek?", ["كايصفق", "كايبكي بالحزن", "كاينعس"], "Klappen.", x="كانصفق"),
    ]),
    ("De goede verteltijd", [
        iv(VTT, "ملي وصلت، كان الفيلم ___.", "Toen ik aankwam, was de film al begonnen.", ["بدا", "كايبدا", "يبدا"], "Al gebeurd: *kān* + verleden.", x="ملي"),
        iv(VTT, "كنت ___ نعيط ليك ولكن طفا التيليفون.", "Ik wilde je bellen, maar mijn telefoon viel uit.", ["غادي", "كان", "عاد"], "*Kunt ġādi*: ik zou.", x="غادي"),
        mk(VTT, "Wat betekent «كانو خرجو»?", ["Ze waren al weg.", "Ze gingen altijd weg.", "Ze zouden weggaan."], "*Kānu* + verleden.", x="خرجت"),
        mk(VTT, "Wat betekent «عمري ما نرجع ليه»?", ["Ik ga er nooit meer naartoe terug.", "Ik ben er nog nooit teruggegaan.", "Ik ging er altijd naar terug."], "Kale vorm: vooruit.", x="عمري ما ننسى"),
        vv(VTT, "Zeg het met «مشا» (gaan):", [("ik was al gegaan", "كنت مشيت", "kunt mšīt"), ("zij (één vrouw) was al gegaan", "كانت مشات", "kānət mšāt"), ("wij waren al gegaan", "كنا مشينا", "kunna mšīna")], "Allebei de werkwoorden krijgen de persoon."),
    ]),
    ("Een verhaal lezen", [
        mk(LE, "Wat gebeurde er onderweg?", ["De auto stopte ermee.", "Ze raakten de weg kwijt.", "Ze kregen een ongeluk."], "*ṭ-ṭumubīl ḥəbsat*.", ar=T1),
        mk(LE, "Wie hielp?", ["een taxichauffeur", "een politieman", "een buurman"], "*wāḥəd š-šifūr d ṭ-ṭaksi*.", ar=T1),
        mk(LE, "Wanneer werd het meisje geboren?", ["tien minuten na aankomst", "in de auto", "de volgende dag"], "*mən bəʿd ʿəšra d d-dqāyəq*.", ar=T1),
        od(VTT, "Sinds de dag dat ik hem leerde kennen, lach ik elke dag.", "من نهار عرفتو، كانضحك كل نهار.", "«من نهار» + verleden.", ["كانضحك كل نهار من نهار عرفتو،"]),
        lu(VTT, "كنا غاديين نتفارقو، ولكن تصالحنا", "Wat hoor je?", ["Ze zouden uit elkaar gaan, maar maakten het goed.", "Ze gingen uit elkaar en maakten het later goed.", "Ze gaan uit elkaar."], "*kunna ġādyīn*: we zouden."),
    ]),
    ("Vertalen", [
        an(VTT, "كانت أحسن مفاجأة ف حياتي.", "kānət ʾaḥsən mufājaʾa f ḥyāti.", ["het was de {beste/mooiste/leukste} verrassing {van/in} mijn leven"], "«أحسن» + zelfstandig naamwoord: de beste.", x="مفاجأة"),
        an(VTT, "كانعقل على ديك اللحظة بحال إلا كانت اليوم.", "kanʿqəl ʿla dīk l-ləḥḍa bḥāl īla kānət l-yūm.", ["ik herinner me dat moment alsof het vandaag was"], "«بحال إلا»: alsof.", x="بحال إلا"),
        na(VTT, "Ik zal die dag nooit vergeten.", "{عمري/عمرني} ما {ننسى/غادي ننسى} {هداك/داك} النهار", "*ʿəmmri ma nənsa hadāk n-nhār*.", x="عمري ما ننسى"),
        na(VTT, "De trein was al vertrokken.", "{كان التران مشا/التران كان مشا/كان مشا التران}", "*kān t-trān mša*.", x="تران"),
        na(VTT, "Ik zou komen, maar ik was ziek. (een man)", "{/أنا }كنت غادي نجي{،/} ولكن كنت مريض", "*kunt ġādi nji, walākin kunt mrīḍ*.", x="غادي"),
    ]),
    ("Zelf spreken", [spreek(VTT, "Vertel hardop over een dag die je nooit vergeet, minstens twee minuten. Zet eerst de achtergrond neer, laat iets onverwachts gebeuren en vertel wat je voelde. Neem jezelf op en luister terug.",
        """عمري ما ننسى النهار اللي مشيت فيه للجامعة أول مرة. | ʿəmmri ma nənsa n-nhār lli mšīt fīh l-j-jāmiʿa ʾuwwəl mərra. | Ik zal de dag dat ik voor het eerst naar de universiteit ging nooit vergeten.
كنت خايف وما كنت كانعرف حتى واحد. كنت غادي نرجع للدار! | kunt xāyəf u ma kunt kanʿrəf ḥtta wāḥəd. kunt ġādi nərjəʿ l-d-dār! | Ik was bang en kende niemand. Ik stond op het punt naar huis te gaan!""",
        ["Ik begon met *ʿəmmri ma nənsa*.", "Ik gebruikte minstens vier verschillende verteltijden.", "Ik vertelde wat ik voelde.", "Ik gebruikte *bḥāl īla* of *mən nhār*.", "Ik luisterde mijn opname terug."],
        "Bewaar de opname. Aan het eind van het jaar luister je hem terug en hoor je hoe ver je bent gekomen.")]),
]
toets = [
    ko(V, "ميداليا | medaille\nمحظوظ | iemand die geluk heeft\nتفاجأت | ik was verrast\nحضن | hij omhelsde\nكانصفق | ik klap"),
    mk(VTT, "Welke vorm betekent *had al gedaan*?", ["*kunt* + verleden tijd", "*kunt* + *ka-*", "*kunt* + *ġādi*"], "Twee verleden tijden op elkaar."),
    mk(VTT, "Wat betekent «كنت غادي نبكي»?", ["Ik moest bijna huilen.", "Ik huilde altijd.", "Ik had gehuild."], "*Ik zou huilen*, dus bijna.", x="كانبكي"),
    mk(VTT, "Welke zin is achtergrond?", ["كان الجمهور كايغوت", "الجمهور غوت", "الجمهور غادي يغوت"], "*Kān kay-*: aan de gang.", x="جمهور"),
    mk(LE, "Waarom reden ze midden in de nacht?", ["Ze gingen naar het ziekenhuis.", "Ze gingen naar het vliegveld.", "Ze kwamen van een feest."], "*kunna ġādyīn l-s-sbīṭār*.", ar=T1),
    lu(VTT, "على ما رجعنا، كانو الدراري نعسو", "Wat hoor je?", ["Tegen de tijd dat we terugkwamen, sliepen de kinderen al.", "Toen we terugkwamen, gingen de kinderen slapen.", "De kinderen sliepen altijd als we terugkwamen."], "*kānu nəʿsu*: ze waren al in slaap."),
    lu(VTT, "الفريق ديالنا خسر، ولكن الجمهور صفق ليه", "Wat gebeurde er?", ["Ons team verloor, maar kreeg applaus.", "Ons team won en kreeg applaus.", "Ons team verloor en het publiek was boos."], "*xsər … ṣəffəq līh*."),
    iv(VTT, "كانت ___ ملي عيطت ليها.", "Ze sliep toen ik haar belde.", ["ناعسة", "تنعس", "ناعس"], "Toestand: *kānət* + deelwoord.", x="ناعس"),
    iv(VTT, "كايهضر معايا ___ إلا كايعرفني.", "Hij praat met me alsof hij me kent.", ["بحال", "باش", "حيت"], "«بحال إلا»: alsof.", x="بحال إلا"),
    od(VTT, "Toen we aankwamen, was iedereen al vertrokken.", "ملي وصلنا، كان كلشي مشا.", "*Kān* + verleden.", ["كان كلشي مشا. ملي وصلنا،"]),
    an(VTT, "كنت محظوظ حيت لقيت خدمة دغيا.", "kunt məḥḍūḍ ḥīt lqīt xədma dəġya.", ["ik {had geluk/was gelukkig/had mazzel/bofte}{,/} {omdat/want} ik {snel/vlug} werk {vond/had gevonden/heb gevonden}", "ik {had geluk/had mazzel/bofte} {dat/omdat} ik {snel/vlug} werk {vond/had gevonden}"], "«محظوظ»: iemand die geluk heeft.", x="محظوظ"),
    na(VTT, "Ik was al weggegaan.", "{/أنا }كنت {خرجت/مشيت}", "*kunt xrəjt*.", x="خرجت"),
    na(VTT, "Het was een mooie verrassing.", "كانت {مفاجأة زوينة/واحد المفاجأة زوينة}", "*kānət mufājaʾa zwīna*.", x="مفاجأة"),
]
les(2, 5, "L60", "Een dag om te onthouden", "Een lang verhaal vertellen met alle verteltijden", ["een belangrijke dag uitgebreid vertellen.", "zeggen dat iets al gebeurd was of bijna gebeurde.", "vertellen wat ik voelde."], wd, gr, oef, toets)

# ───────────────────────────── H15 ─────────────────────────────
gr = [
    gram("Overzicht: wat je dit blok leerde",
        tabel(["Wat?", "Darija", "Nederlands"], [
            ["nog", "مازال، باقي|māzāl, bāqi", "nog (niet)"], ["net", "عاد، يالاه|ʿād, yaḷḷāh", "net, pas"], ["nooit", "عمرني ما|ʿəmmərni ma", "nog nooit"], ["elkaar", "بعضياتنا|bəʿḍiyyātna", "elkaar"], ["zelf", "راسي، بوحدي|rāsi, b-wəḥdi", "mezelf, in mijn eentje"], ["alsof", "بحال إلا|bḥāl īla", "alsof"]], [1]),
        waarom("Dit zijn kleine woorden met grote kracht. Een beginner vertelt **wat** er gebeurde. Met deze woorden vertel je ook **hoe het voelde**: te vroeg, te laat, samen, alleen, voor het eerst.")),
    gram("Overzicht: vijf patronen van één stam",
        tabel(["Patroon", "Voorbeeld", "Betekenis"], [
            ["gewoon", "فهم|fhəm", "begrijpen"], ["dubbel midden", "فهّم|fəhhəm", "laten begrijpen, uitleggen"], ["t- + lange ā", "تفاهم|tfāhəm", "elkaar begrijpen"], ["m-", "مفهوم|məfhūm", "begrepen, duidelijk"], ["t-", "تفهم|ttəfhəm", "begrepen worden"]], [1]),
        waarom("Vijf woorden voor de prijs van één. Hoor je een onbekend woord, pel dan af: is er een *t-*, een *m-*, een dubbele letter of een lange *ā*? Wat overblijft, ken je misschien al.")),
    gram("Een volledig gesprek",
        vb("""فين هو كريم؟ مازال ما جاش؟ | fīn huwa Karīm? māzāl ma jāš? | Waar is Karim? Is hij er nog niet?
عاد عيط ليا. تخاصم مع خطيبتو. | ʿād ʿəyyəṭ liya. txāṣəm mʿa xṭībtu. | Hij belde me net. Hij heeft ruzie gehad met zijn verloofde.
مسكين! وشنو السبب؟ | məskīn! u šnu s-səbəb? | Arme jongen! En wat is de reden?
نسا عيد ميلادها. ملي تفكر، كانت هي نعسات! | nsa ʿīd mīlādha. məlli tfəkkər, kānət hiya nəʿsat! | Hij was haar verjaardag vergeten. Toen hij eraan dacht, was zij al gaan slapen!
راها حنينة، غادي تسمح ليه. | rāha ḥnīna, ġādi tsməḥ līh. | Ze is lief, ze vergeeft hem wel.
إييه، ولكن راسها قاصح بحالو! | iyyəh, walākin rāsha qāṣəḥ bḥālu! | Ja, maar ze is net zo koppig als hij!"""),
        letop("«راها» is *ze is … hoor*: een duwtje extra. In les 72 leer je dat precies.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "صحرا | woestijn\nثقة | vertrouwen\nطبع | karakter\nدموع | tranen\nمتحف | museum"),
        ko(KR, "بخيل | gierig\nصبور | geduldig\nكاعي | boos\nحنين | lief\nمعگاز | lui"),
        lu(NO, "يالاه تصالحو", "Wat hoor je?", ["Ze hebben het net goedgemaakt.", "Laten we het goedmaken.", "Ze hebben het nog niet goedgemaakt."], "*yaḷḷāh* + verleden: net."),
        mk(V, "Wat krijg je als je een race wint?", ["ميداليا", "وداع", "سبب"], "Een medaille.", x="ميداليا"),
    ]),
    ("De goede vorm", [
        iv(NO, "واش ___ كليتي الحوت بالشرمولة؟", "Heb je ooit vis met chermoula gegeten?", ["عمرك", "عاد", "مازال"], "*Ooit*: «عمرك».", x="عمرك"),
        iv(EL, "ما ___ على والو!", "Maak geen ruzie om niets! (tegen meer mensen)", ["تخاصموش", "تخاصمتوش", "كاتخاصموش"], "Verbod: *ma ttxāṣmūš*.", x="تخاصمنا"),
        iv(VTT, "على ما جبت التيكي، ___ التران مشا.", "Tegen de tijd dat ik een kaartje had, was de trein al weg.", ["كان", "غادي", "مازال"], "*Kān* + verleden.", x="على ما"),
        mk(KR, "Wat betekent «كاتبان ليا مقلقة»?", ["Ze lijkt me bezorgd.", "Ik ben bezorgd om haar.", "Ze maakt me bezorgd."], "«كاتبان ليا»: ze lijkt me.", x="مقلق"),
        vt(EL, "Zet «تفاهم» in de verleden tijd:", "tfahem", "ana hna huma", "*tfāhəmt, tfāhəmna, tfāhmu*."),
    ]),
    ("Zinnen bouwen", [
        od(EL, "Mijn ouders respecteren elkaar.", "الواليدين ديالي كايحتارمو بعضياتهم.", "Zij: *-hum*."),
        od(NO, "Dit is de eerste keer dat ik in mijn eentje reis.", "هادي أول مرة كانسافر بوحدي.", "«أول مرة» + werkwoord."),
        lu(VTT, "كنت غادي نشري الطوموبيل، ولكن تباعت", "Waarom kocht hij de auto niet?", ["Hij was al verkocht.", "Hij was te duur.", "Hij was kapot."], "*ttbāʿət*: hij is verkocht."),
    ]),
    ("Vertalen", [
        an(NO, "مازال ما تعارفناش مزيان.", "māzāl ma tʿārəfnāš məzyān.", ["{we/wij} {kennen elkaar nog niet goed/hebben elkaar nog niet goed leren kennen}"], "Nog niet + elkaar leren kennen.", x="تعارفنا"),
        an(KR, "كان كايغوت بحال إلا حنا طرش.", "kān kayġəwwət bḥāl īla ḥna ṭərš.", ["hij schreeuwde alsof {we/wij} doof {waren/zijn}"], "«طرش»: doof (meervoud).", x="بحال إلا"),
        na(NO, "Ik ben nog niet klaar.", "{مازال/باقي} {/أنا }ما {ساليت/ساليتش/كملت/كملتش}", "*māzāl ma sālīt*.", x="مازال ما"),
        na(EL, "Pas goed op jezelf! (tegen een man)", "تهلا ف راسك", "*thəlla f rāsək*.", x="تهلا ف راسك"),
        na(KR, "Hij is streng, maar lief.", "{/هو }قاصح{،/} ولكن {/هو }{حنين/ظريف}", "*qāṣəḥ, walākin ḥnīn*.", x="قاصح"),
    ]),
    ("Zelf spreken", [spreek(VTT, "Vertel hardop over iemand die veel voor je betekent: hoe jullie elkaar leerden kennen, hoe zijn of haar karakter is, een ruzie, een mooi moment en hoe het nu is.",
        """جداتي كانت حنينة وصبورة. عمرها ما غوتات علينا. | jəddāti kānət ḥnīna u ṣbūra. ʿəmmərha ma ġəwwtat ʿlīna. | Mijn oma was lief en geduldig. Ze heeft nooit tegen ons geschreeuwd.
مازال كانعقل على الصوت ديالها بحال إلا سمعتو البارح. | māzāl kanʿqəl ʿla ṣ-ṣūt dyālha bḥāl īla sməʿtu l-bārəḥ. | Ik herinner me haar stem nog alsof ik hem gisteren hoorde.""",
        ["Ik beschreef het karakter met voorbeelden.", "Ik gebruikte *māzāl, ʿād* of *ʿəmmər… ma*.", "Ik gebruikte *bəʿḍiyyātna* of een werkwoord met *t-ā*.", "Ik gebruikte drie verteltijden."],
        "Je hebt nu alles in huis om een echt verhaal te vertellen. De periodetoets kijkt of het ook vanzelf gaat.")]),
]
toets = [
    ko(V, "مغامرة | avontuur\nعلاقة | relatie\nشخصية | persoonlijkheid\nوداع | afscheid\nجمل | kameel"),
    mk(NO, "Wat betekent «باقي كايقرا»?", ["Hij studeert nog.", "Hij heeft nog niet gestudeerd.", "Hij is net klaar met studeren."], "*Bāqi* zonder «ما».", x="باقي ما"),
    mk(EL, "Welke zin betekent \"Ze belden elkaar\"?", ["عيطو لبعضياتهم", "عيطو لراسهم", "عيطو بوحدهم"], "*Elkaar*: «بعضياتهم».", x="بعضياتهم"),
    mk(KR, "Welk rijtje is helemaal positief?", ["كريم، صبور، مأدب", "بخيل، حنين، مجتهد", "عنيد، مزعج، كريم"], "Gul, geduldig, beleefd.", x="مأدب"),
    mk(VTT, "Wat betekent «كنا غاديين نتعشاو ملي جاو»?", ["We gingen net eten toen ze kwamen.", "We hadden al gegeten toen ze kwamen.", "We aten altijd als ze kwamen."], "*Kunna ġādyīn*: we stonden op het punt.", x="تعشيت"),
    lu(NO, "عمرني ما كنت مضغوط بحال هاد السيمانة", "Wat zegt deze persoon?", ["Ik ben nog nooit zo gestrest geweest als deze week.", "Ik ben deze week niet gestrest.", "Ik ben altijd gestrest."], "*ʿəmmərni ma kunt*."),
    lu(EL, "تفاهمو على التمن وتسالمو", "Wat deden ze?", ["Ze werden het eens over de prijs en gaven elkaar een hand.", "Ze kregen ruzie over de prijs en gingen weg.", "Ze betaalden de prijs en omhelsden elkaar."], "*tfāhmu*: ze werden het eens."),
    iv(KR, "ختي ___، كاتبكي ف كل فيلم.", "Mijn zus is gevoelig en lief, ze huilt bij elke film.", ["حنينة", "قاصحة", "بخيلة"], "Warm van hart.", x="حنين"),
    iv(VTT, "من ___ سكنت هنا، وأنا فرحان.", "Sinds de dag dat ik hier kwam wonen, ben ik gelukkig.", ["نهار", "عاد", "مرة"], "«من نهار»: sinds de dag dat.", x="من نهار"),
    vh(EL, "Zet «تفاهم» in het heden:", "tfahem", "ana huwa hna", "*kantfāhəm, kaytfāhəm, kantfāhmu*."),
    vv(NO, "Zeg \"nog nooit\" bij de goede persoon:", [("ik", "عمرني ما", "ʿəmmərni ma"), ("zij (één vrouw)", "عمرها ما", "ʿəmmərha ma"), ("wij", "عمرنا ما", "ʿəmmərna ma")], "«عمر» + uitgang + «ما»."),
    od(VTT, "Toen ik thuiskwam, had mijn man al gekookt.", "ملي رجعت للدار، كان راجلي طيب.", "*Kān* + verleden.", ["كان راجلي طيب. ملي رجعت للدار،"]),
    an(EL, "خاصنا نتعاونو باش نساليو بكري.", "xəṣṣna ntʿāwnu bāš nsālīw bəkri.", ["{we/wij} moeten {elkaar helpen/samenwerken} {om op tijd klaar te zijn/om vroeg klaar te zijn/zodat we vroeg klaar zijn/zodat we op tijd klaar zijn}"], "«باش» + doel.", x="تعاونا"),
    na(NO, "Hij is er nog niet.", "{مازال/باقي} {/هو }ما {جا/جاش/وصل/وصلش}", "*māzāl ma jāš*.", x="مازال ما"),
]
les(2, 5, "H15", "Herhaling periode 5", "Vertellen en uitleggen", ["vertellen wat nog niet, net of nooit is gebeurd.", "over mensen en hun band met elkaar praten.", "alle verteltijden door elkaar gebruiken."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 57 tot en met 60 in je flashcards. Daarna ben je klaar voor periodetoets 5.")

# ───────────────────────────── PT5 ─────────────────────────────
toets = [
    ko(V, "طفولة | jeugd\nغابة | bos\nوصفة | recept\nعمارة | flatgebouw\nعلاقة | relatie"),
    ko(V, "دقيق | meel\nموس | mes\nفاتورة | rekening\nروبيني | kraan\nصحرا | woestijn"),
    ko(KR, "كريم | gul\nعنيد | koppig\nحزين | verdrietig\nمجتهد | ijverig\nكاعي | boos"),
    ko(VO, "قبل ما | voordat\nبعد ما | nadat\nبينما | terwijl\nف التالي | uiteindelijk\nفجأة | plotseling"),
    # Bijzin
    iv(BI, "الطبيب ___ شفت البارح ظريف.", "De dokter die ik gisteren zag, is aardig.", ["اللي", "هداك", "باش"], "«اللي»: die.", x="اللي"),
    iv(BI, "فين التصاور اللي ___؟", "Waar zijn de foto's die je hebt gemaakt?", ["درتيهم", "درتيها", "درتيه"], "Meer dan één: *-hum*.", x="تصاور"),
    mk(BI, "Wat betekent «المرا اللي عاونتني»?", ["de vrouw die mij hielp", "de vrouw die ik hielp", "ik hielp de vrouw"], "*ʿāwnəttni*: zij hielp mij.", x="اللي"),
    na(BI, "het huis waarin ik woon", "الدار اللي {/أنا }{ساكن/ساكنة/كانسكن} فيها", "*d-dār lli sākən fīha*.", x="ساكن"),
    # Vroeger
    vv(VR, "Zeg \"altijd werken\" in het verleden:", [("ik", "كنت كانخدم", "kunt kanxdəm"), ("zij (één vrouw)", "كانت كاتخدم", "kānət katxdəm"), ("zij (groep)", "كانو كايخدمو", "kānu kayxədmu")], "*Kunt* + *ka-*."),
    mk(VR, "Hoe zeg je \"Ik speel niet meer\"?", ["ما بقيتش كانلعب", "ما كنتش كانلعب", "عمرني ما لعبت"], "«ما بقيتش»: niet meer.", x="بقيت"),
    iv(VR, "ملي كنا صغار، كنا ___ من الضلام.", "Toen we klein waren, waren we bang in het donker.", ["كانخافو", "خفنا", "نخافو"], "Gewoonte: *kunna kan-*.", x="كانخاف"),
    # Een zekere, vertellen
    mk(OB, "Hoe begin je: \"Een man had een ezel\"?", ["واحد الراجل كان عندو حمار", "شي راجل كان عندو حمار", "الراجل كان عندو حمار"], "De hoofdpersoon: «واحد».", x="واحد الراجل"),
    od(VE, "Op een nacht hoorden we een geluid in de tuin.", "واحد الليلة سمعنا واحد الحس ف الجردة.", "Tijd vooraan.", ["سمعنا واحد الحس ف الجردة واحد الليلة."]),
    na(VE, "Wat is er gebeurd?", "{شنو/آشنو/آش} {وقع/طرا}", "*šnu wqəʿ?*", x="شنو وقع؟"),
    # Volgorde
    iv(VO, "كول قبل ما ___ الماكلة.", "Eet voordat het eten koud wordt.", ["تبرد", "بردات", "كاتبرد"], "Kaal werkwoord.", x="قبل ما"),
    iv(VO, "بعد ما ___ الدرس، خرجنا.", "Nadat de les was afgelopen, gingen we naar buiten.", ["سالا", "يسالي", "كايسالي"], "Verleden tijd.", x="بعد ما"),
    mk(VO, "Wat betekent «تسنيتك حتى عييت»?", ["Ik wachtte op je tot ik moe was.", "Ik wacht op je, ook al ben ik moe.", "Ik was moe en wachtte niet."], "«حتى» + verleden: totdat.", x="حتى"),
    # Keuken
    vh(RC, "Geef de opdracht van «خلط» (mengen):", "khellet", "nta nti ntuma", "*xəlləṭ, xəllṭi, xəllṭu*.", tijd="gebiedend"),
    iv(RC, "سخن الطنجرة ودير ___ الزيت.", "Verhit de pan en doe er olie in.", ["فيها", "فيه", "عليه"], "«طنجرة» is vrouwelijk.", x="طنجرة"),
    lu(RC, "خليه يطيب نص ساعة على العافية بشوية", "Hoelang moet het koken?", ["een half uur zachtjes", "een uur zachtjes", "een half uur op hoog vuur"], "*nəṣṣ sāʿa … b-šwiyya*."),
    # Laten, dubbel eind, t-
    mk(VD, "Hoe klinkt \"Ik maakte hem wakker\"?", ["*fiyyəqtu*", "*fəqt*", "*tfiyyəq*"], "Laten: dubbel midden.", x="فيقني"),
    iv(VD, "هاد الفيلم ___ بزاف.", "Deze film maakte ons erg aan het lachen.", ["ضحكنا", "ضحكهم", "ضحكو"], "*ḍəḥḥəkna*: hij liet ons lachen.", x="ضحكني"),
    na(VD, "Leg het me uit. (tegen een man)", "{فهمني/شرح ليا}", "*fəhhəmni*.", x="فهمني"),
    vt(DB, "Zet «حل» (openen) in de verleden tijd:", "hell", "ana huwa hna", "*ḥəllīt, ḥəll, ḥəllīna*."),
    mk(DB, "Welke zin is goed?", ["سدينا السراجم", "سدنا السراجم", "سداتنا السراجم"], "Dubbel eind: *-ī-*.", x="سديت"),
    mk(LY, "Wat betekent «الطوموبيل تسرقات»?", ["De auto is gestolen.", "Zij stal de auto.", "Steel de auto niet."], "*T-*: geen dader.", x="تسرق"),
    iv(LY, "الباب ما ___، خاسر.", "De deur gaat niet dicht, hij is kapot.", ["كايتسدش", "كايسدش", "تسدش"], "Heden met *t-*.", x="تسد"),
    lu(RP, "الشوفو ما كايخدمش، عيط للپلومبي", "Wie moet je bellen?", ["de loodgieter", "de elektricien", "de monteur"], "*l-plumbi*."),
    # Wonen
    lu(WO, "برطمة مفروشة، قريبة من البحر، بتلت آلاف درهم", "Wat hoor je over het appartement?", ["gemeubileerd en dicht bij zee", "leeg en dicht bij zee", "gemeubileerd en dicht bij het station"], "*məfrūša, qrība mən l-bḥər*."),
    na(WO, "Hoeveel is de huur?", "{شحال/بشحال} {/هو }الكرا", "*šḥāl l-kra?*", x="كرا"),
    # Nog, net, nooit
    na(NO, "Ik heb nog niet gegeten.", "{مازال/باقي} {/أنا }ما {كليت/كليتش}", "*māzāl ma klīt*.", x="مازال ما"),
    iv(NO, "تسنى شوية، ___ وصلت.", "Wacht even, ik kom net binnen.", ["عاد", "مازال", "عمرني"], "*Net*: «عاد».", x="عاد"),
    mk(NO, "Hoe vraag je of iemand ooit in de woestijn is geweest?", ["واش عمرك مشيتي للصحرا؟", "واش عاد مشيتي للصحرا؟", "واش مازال ف الصحرا؟"], "*Ooit*: «عمرك».", x="عمرك"),
    # Elkaar
    iv(EL, "حنا جيران وكانتعاونو مع ___.", "We zijn buren en helpen elkaar.", ["بعضياتنا", "بعضياتهم", "راسنا"], "Wij: *-na*.", x="بعضياتنا"),
    vt(EL, "Zet «تخاصم» (ruziemaken) in de verleden tijd:", "tkhasem", "ana hna huma", "*txāṣəmt, txāṣəmna, txāṣmu*."),
    lu(EL, "طيبت العشا بوحدي", "Wat hoor je?", ["Ik heb het avondeten in mijn eentje gekookt.", "Ik heb het avondeten alleen gegeten.", "We hebben samen gekookt."], "*b-wəḥdi*."),
    # Karakter en verteltijden
    an(KR, "ختي راسها قاصح ولكن قلبها بيض.", "xti rāsha qāṣəḥ walākin qəlbha byəḍ.", ["mijn zus is koppig{,/} maar {ze/zij} heeft een goed hart", "mijn zus is koppig{,/} maar heeft een goed hart"], "Een hard hoofd en een wit hart.", x="قلبو بيض"),
    iv(VTT, "ملي وصلت، ___ الماتش سالا.", "Toen ik aankwam, was de wedstrijd al afgelopen.", ["كان", "غادي", "عاد"], "*Kān* + verleden.", x="سالا"),
    mk(VTT, "Wat betekent «كنت غادي نقول ليك»?", ["Ik wilde het je vertellen.", "Ik had het je verteld.", "Ik vertelde het je altijd."], "*Kunt ġādi*: ik zou.", x="غادي"),
    na(VTT, "Ik zal die dag nooit vergeten.", "{عمري/عمرني} ما {ننسى/غادي ننسى} {هداك/داك} النهار", "*ʿəmmri ma nənsa hadāk n-nhār*.", x="عمري ما ننسى"),
]
assert len(toets) == 40, len(toets)
les(2, 5, "PT5", "Periodetoets 5", "Alle leerdoelen van periode 5 (les 49 tot en met 60)", ["**Getoetst:** bijzinnen met *lli* en vertellen over vroeger (L49, L50).", "**Getoetst:** een verhaal beginnen en in volgorde vertellen (L51, L52).", "**Getoetst:** koken, laten doen, wonen en repareren (L53–L56).", "**Getoetst:** *nog, net, nooit*, *elkaar*, karakter en alle verteltijden (L57–L60).", "Geslaagd vanaf 70%. Maak eerst de herhalingslessen H13, H14 en H15."], [], [], [], toets, typ="periodetoets")
