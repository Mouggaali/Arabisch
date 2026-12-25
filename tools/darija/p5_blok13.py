"""Darija, jaar 2 periode 5 blok 13: L49 t/m L52 en H13.  Gebruik: py tools/darija/p5_blok13.py (na werkwoorden_p5.py)"""
from dlib import *
tags(da_bijzin="Bijzinnen met lli", da_onbepaald="Een zekere, een of andere", da_volgorde="Een verhaal in volgorde", da_beschrijven="Mensen precies beschrijven")
V, D, LE, VE, VR, VT, HH = "da-woorden", "da-gesprek", "da-lezen", "da-vertellen", "da-vroeger", "da-verleden", "da-hem-haar"
BI, OB, VO, BS, KA, ZW = "da-bijzin", "da-onbepaald", "da-volgorde", "da-beschrijven", "da-kaal", "da-zwak"

# ───────────────────────────── L49 ─────────────────────────────
wd = woorden(2, 5, "L49", """
اللي | lli | die, dat;wie | voornaamwoord | Voor alles gelijk: man, vrouw, ding en meervoud. | لي
كانقصد | kanqṣəd | ik bedoel | werkwoord
كانهضر على | kanhḍər ʿla | ik heb het over | uitdrukking
عقلت على | ʿqəlt ʿla | ik herinner me | uitdrukking
تفكرت | tfəkkərt | ik herinnerde me ineens, het schoot me te binnen | werkwoord
نفس | nəfs | dezelfde, hetzelfde | bijvoeglijk naamwoord | Altijd met een lidwoord erachter: «نفس الراجل».
نوع | nūʿ | soort | zelfstandig naamwoord
شكل | škəl | vorm, uiterlijk | zelfstandig naamwoord
لاخر | l-āxur | de andere (mannelijk) | bijvoeglijk naamwoord | | الآخر;اللاخر
لاخرى | l-uxra | de andere (vrouwelijk) | bijvoeglijk naamwoord | | الأخرى;اللاخرى
اللول | l-luwwəl | de eerste | telwoord | Vrouwelijk: «اللولة» (*l-luwwla*). | الأول
التاني | t-tāni | de tweede | telwoord | Vrouwelijk: «التانية» (*t-tānya*). | الثاني
لحية | ləḥya | baard | zelfstandig naamwoord
موسطاش | musṭāš | snor | zelfstandig naamwoord
زعر | zʿər | blond | bijvoeglijk naamwoord | Vrouwelijk: «زعرة» (*zəʿra*).
سمر | smər | donker, getint | bijvoeglijk naamwoord | Vrouwelijk: «سمرة» (*səmra*).
قرع | qrəʿ | kaal | bijvoeglijk naamwoord
ضعيف | ḍʿīf | mager, slank | bijvoeglijk naamwoord
شاب | šābb | jongeman | zelfstandig naamwoord
شيباني | šībāni | oude man | zelfstandig naamwoord
""")
gr = [
    gram("Eén woord voor die, dat en wie: lli",
        vb("""الراجل اللي ساكن حدانا طبيب. | r-rājəl lli sākən ḥdāna ṭbīb. | De man die naast ons woont, is dokter.
الدار اللي ف القنت كبيرة. | d-dār lli f l-qənt kbīra. | Het huis dat op de hoek staat, is groot.
الناس اللي كايخدمو هنا ظراف. | n-nās lli kayxədmu hna ḍrāf. | De mensen die hier werken, zijn aardig."""),
        tekst("Met **«اللي»** plak je extra uitleg aan een woord. Het verandert nooit: niet voor een vrouw, niet voor een ding en niet voor een groep."),
        waarom("In het Nederlands kies je tussen *die* en *dat*, en het werkwoord springt naar achteren: *de man die naast ons woont*. In het Darija blijft de zin gewoon zoals hij was: *r-rājəl* + *lli* + *sākən ḥdāna*. Je zet er alleen een haakje tussen."),
        letop("Er staat bijna altijd een lidwoord voor «اللي», want je weet om wie het gaat. Bij *een man die …* laat je «اللي» weg: «شفت واحد الراجل كايبكي» (*ik zag een man die huilde*).")),
    gram("De man die ik zag: lli šəft-u",
        vb("""الراجل اللي شفتو البارح جا. | r-rājəl lli šəftu l-bārəḥ ja. | De man die ik gisteren zag, is gekomen.
الكسوة اللي شريتها غالية. | l-kəswa lli šrītha ġālya. | De jurk die ik heb gekocht, is duur."""),
        tabel(["Wie doet het?", "Darija", "Nederlands"], [
            ["de man", "الراجل اللي شافني|r-rājəl lli šāfni", "de man die mij zag"], ["ik", "الراجل اللي شفتو|r-rājəl lli šəftu", "de man die ik zag"], ["de vrouw", "المرا اللي شافتني|l-mra lli šāfətni", "de vrouw die mij zag"], ["ik", "المرا اللي شفتها|l-mra lli šəftha", "de vrouw die ik zag"]], [1]),
        waarom("Letterlijk zeg je *de man die ik zag hem*. Dat extra *-u* of *-ha* wijst terug: het vertelt dat de man niet zelf zag, maar gezien wérd. In korte zinnen laten mensen het soms weg («الراجل اللي شفت»), maar met het woordje erbij ben je altijd duidelijk.")),
    gram("Met een voorzetsel: over wie, bij wie",
        vb("""المرا اللي هضرت معاها أستاذة. | l-mra lli hḍərt mʿāha ustāda. | De vrouw met wie ik sprak, is lerares.
هادا هو الكتاب اللي قلت ليك عليه. | hāda huwa l-ktāb lli qəlt līk ʿlīh. | Dit is het boek waarover ik je vertelde."""),
        tekst("Het voorzetsel blijft achteraan staan en krijgt de uitgang: *lli … mʿāha*, *lli … ʿlīh*, *lli … fīha*."),
        waarom("Het Nederlands haalt het voorzetsel naar voren (*met wie, waarover*). Het Darija doet dat niet: eerst *lli*, dan de hele zin, en de uitgang houdt de lijn vast."),
        letop("«اللي» kan ook los staan: «اللي بغا يجي، يجي» (*wie wil komen, komt*).")),
    gram("Gesprek: wie bedoel je?",
        vb("""شفت كريم البارح. | šəft Karīm l-bārəḥ. | Ik heb Karim gisteren gezien.
شمن كريم؟ اللي عندو لحية؟ | šmən Karīm? lli ʿəndu ləḥya? | Welke Karim? Die met een baard?
لا، لاخر، الضعيف اللي كايخدم ف البنكة. | la, l-āxur, ḍ-ḍʿīf lli kayxdəm f l-bənka. | Nee, de andere, die magere die bij de bank werkt.
آه، تفكرت! خو البنت اللي تلاقينا معاها ف العرس. | āh, tfəkkərt! xu l-bənt lli tlāqīna mʿāha f l-ʿərs. | O, nu weet ik het weer! De broer van het meisje dat we op de bruiloft ontmoetten.
هو هداك! كانقصد هداك. | huwa hadāk! kanqṣəd hadāk. | Precies die! Die bedoel ik."""),
        letop("«اللي عندو» (*die … heeft*) is de handigste manier om iemand aan te wijzen: «اللي عندو نضاضر», «اللي عندها شعر طويل».")),
]
oef = [
    ("Woorden herkennen", [
        ko(BS, "لحية | baard\nموسطاش | snor\nقرع | kaal\nزعر | blond\nضعيف | mager"),
        ko(V, "شاب | jongeman\nشيباني | oude man\nنوع | soort\nنفس | dezelfde\nلاخر | de andere"),
        lu(V, "كانقصد", "Wat hoor je?", ["ik bedoel", "ik herinner me", "ik besluit"], "Je hoorde *kanqṣəd*."),
        mk(V, "Ineens weet je het weer. Wat zeg je?", ["تفكرت", "كانقصد", "نسيت"], "*Het schoot me te binnen.*", x="تفكرت"),
    ]),
    ("Zinnen met lli", [
        iv(BI, "البنت ___ كاتهضر دابا هي ختي.", "Het meisje dat nu praat, is mijn zus.", ["اللي", "هادي", "باش"], "Voor alles hetzelfde: «اللي».", x="اللي"),
        iv(BI, "فين الكتاب اللي ___؟", "Waar is het boek dat ik heb gekocht?", ["شريتو", "شريتها", "شراني"], "Terugwijzen naar «الكتاب»: *-u*.", x="شريتو"),
        iv(BI, "الطوموبيل اللي ___ خاسرة.", "De auto die ik heb gezien, is kapot.", ["شفتها", "شفتو", "شافتني"], "«طوموبيل» is vrouwelijk: *-ha*.", x="شفتها"),
        mk(BI, "Wat betekent «الراجل اللي شافني»?", ["de man die mij zag", "de man die ik zag", "ik zag de man"], "Hij doet het: *šāf-ni*.", x="شافني"),
        mk(BI, "Hoe zeg je \"het huis waarin ik woonde\"?", ["الدار اللي كنت ساكن فيها", "الدار فيها كنت ساكن", "الدار اللي كنت ساكن فيه"], "Het voorzetsel achteraan met *-ha*.", x="اللي"),
        lu(BI, "شكون المرا اللي عيطات ليك؟", "Wat hoor je?", ["Wie is de vrouw die je belde?", "Wie is de vrouw die jij belde?", "Waar is de vrouw die je belde?"], "Zij doet het: *ʿəyyṭat līk*."),
    ]),
    ("Zinnen bouwen", [
        od(BI, "De man die een blauw overhemd draagt, is mijn oom.", "الراجل اللي لابس قميجة زرقة هو عمي.", "Eerst de hele beschrijving, dan de rest."),
        od(BI, "Dit is de vrouw over wie ik je vertelde.", "هادي هي المرا اللي قلت ليك عليها.", "«عليها» achteraan."),
        iv(BI, "سكنا ف ___ الزنقة.", "We woonden in dezelfde straat.", ["نفس", "نوع", "لاخرى"], "«نفس» + lidwoord.", x="نفس"),
    ]),
    ("Vertalen", [
        an(BI, "الناس اللي كايسكنو ف الدوار كايعرفو بعضياتهم.", "n-nās lli kaysəknu f d-duwwār kayʿərfu bəʿḍiyyāthum.", ["de mensen die in het dorp wonen{,/} kennen elkaar"], "«بعضياتهم»: elkaar, letterlijk *hun elkaar*.", x="دوار"),
        an(BI, "عطيني داكشي اللي قلت ليك.", "ʿṭīni dākši lli qəlt līk.", ["geef me {wat/dat wat/datgene wat} ik {je/jou/tegen je} {heb gezegd/zei/gezegd heb/heb gevraagd/vroeg}"], "«داكشي اللي»: datgene wat.", x="اللي"),
        na(BI, "de man die hier woont", "الراجل اللي {ساكن/كايسكن} هنا", "*r-rājəl lli sākən hna*.", x="ساكن"),
        na(BI, "het meisje dat ik heb gezien", "البنت اللي {شفتها/شفت}", "*l-bənt lli šəftha*.", x="شفتها"),
        na(BI, "Ik bedoel de andere. (een man)", "{/أنا }كانقصد {لاخر/الآخر/اللاخر}", "*kanqṣəd l-āxur*.", x="كانقصد"),
    ]),
    ("Zelf spreken", [spreek(BI, "Beschrijf hardop zes mensen zonder hun naam te noemen: uiterlijk, kleding, werk en waar je ze van kent. Gebruik steeds *lli*. Laat iemand raden wie het is.",
        """كانقصد الراجل اللي عندو موسطاش كحل، اللي كايبيع الخضرة حدا الجامع. | kanqṣəd r-rājəl lli ʿəndu musṭāš kḥəl, lli kaybīʿ l-xəḍra ḥda j-jāmʿ. | Ik bedoel de man met de zwarte snor, die groente verkoopt bij de moskee.
والمرا اللي تلاقينا معاها السيمانة اللي فاتت؟ | u l-mra lli tlāqīna mʿāha s-sīmāna lli fātət? | En de vrouw die we vorige week ontmoetten?""",
        ["Ik gebruikte minstens acht keer *lli*.", "Ik wees terug met *-u* of *-ha* als ik zelf iets deed.", "Ik gebruikte *lli … mʿāha* of *lli … ʿlīh*.", "Ik beschreef het uiterlijk."],
        "Weet je een woord niet? Omschrijf het met «داكشي اللي…» (*dat ding dat …*). Zo kom je altijd verder.")]),
]
toets = [
    ko(V, "عقلت على | ik herinner me\nالتاني | de tweede\nاللول | de eerste\nشكل | vorm\nسمر | donker"),
    mk(BI, "Wanneer verandert «اللي»?", ["nooit", "bij een vrouw", "bij een groep"], "Eén vorm voor alles.", x="اللي"),
    mk(BI, "Wat betekent «المرا اللي شفتها»?", ["de vrouw die ik zag", "de vrouw die mij zag", "ik zag de vrouw"], "*-ha* wijst terug naar de vrouw.", x="شفتها"),
    mk(BI, "Hoe zeg je \"de vrienden met wie ik speelde\"?", ["الصحاب اللي لعبت معاهم", "الصحاب معاهم لعبت", "الصحاب اللي لعبت معاه"], "Het voorzetsel achteraan met *-hum*.", x="صحاب"),
    mk(BI, "Wat betekent «اللي بغا ياكل، ياكل»?", ["Wie wil eten, eet.", "Hij wil eten.", "Wat hij eet, wil ik ook."], "«اللي» los: *wie*.", x="اللي"),
    lu(BI, "الشيباني اللي گالس ف القهوة جدي", "Wie is de opa?", ["de oude man die in het café zit", "de oude man die koffie zet", "de jongeman die in het café zit"], "*š-šībāni lli gāləs f l-qəhwa*."),
    lu(BS, "هو طويل وقرع وعندو لحية", "Hoe ziet hij eruit?", ["lang, kaal, met een baard", "lang, blond, met een baard", "klein, kaal, met een snor"], "*ṭwīl u qrəʿ u ʿəndu ləḥya*."),
    iv(BI, "هادو هوما الصور اللي ___ ف طنجة.", "Dit zijn de foto's die ik in Tanger heb gemaakt.", ["درتهم", "درتو", "درتها"], "Meer dan één: *-hum*.", x="درت"),
    iv(BI, "الدوا اللي عطاني ___ مزيان.", "Het medicijn dat de dokter me gaf, is goed.", ["الطبيب", "طبيبة", "للطبيب"], "De dokter is wie het doet.", x="طبيب"),
    od(BI, "Waar is de sleutel die op tafel lag?", "فين الساروت اللي كان فوق الطبلة؟", "«اللي» + gewone zin."),
    an(BI, "ما كانعرفش الشاب اللي كاتهضر عليه.", "ma kanʿrəfš š-šābb lli kathḍər ʿlīh.", ["ik ken de {jongeman/jongen} {over wie je praat/over wie jij praat/waarover je praat/over wie je het hebt/waar je het over hebt} niet", "ik ken de {jongeman/jongen} niet {over wie je praat/waarover je praat/over wie je het hebt/waar je het over hebt}"], "*ʿlīh*: over hem.", x="شاب"),
    na(BI, "de vrouw die naast ons woont", "المرا اللي {ساكنة/كاتسكن} {حدانا/حدا دارنا}", "*l-mra lli sākna ḥdāna*.", x="ساكنة"),
    na(BI, "het boek dat ik heb gelezen", "الكتاب اللي {قريتو/قريت}", "*l-ktāb lli qrītu*.", x="قريت"),
]
les(2, 5, "L49", "De man die…", "Precies zeggen wie of wat ik bedoel", ["een persoon of ding precies aanwijzen met *lli*.", "terugwijzen met *-u, -ha, -hum*.", "iemands uiterlijk beschrijven."], wd, gr, oef, toets)

# ───────────────────────────── L50 ─────────────────────────────
wd = woorden(2, 5, "L50", """
طفولة | ṭufūla | jeugd, kindertijd | zelfstandig naamwoord
عادة | ʿāda | gewoonte | zelfstandig naamwoord
موالف | mwāləf | gewend | bijvoeglijk naamwoord | «موالف ب» of «موالف ك…»: gewend aan, gewend om. | مولف
كل مرة | kul mərra | elke keer | bijwoord
ديك الساعة | dīk s-sāʿa | toen, in die tijd | bijwoord
درب | dərb | steegje, buurt | zelfstandig naamwoord
غميضة | ġəmmīḍa | verstoppertje | zelfstandig naamwoord
بي | bi | knikkers | zelfstandig naamwoord | Uit het Frans (*billes*). | البي
حبل | ḥbəl | touw | zelfstandig naamwoord
عروسة | ʿrūsa | bruid;pop | zelfstandig naamwoord
كانجري | kanjri | ik ren | werkwoord
كانبكي | kanbki | ik huil | werkwoord
كانخاف | kanxāf | ik ben bang | werkwoord
كانحشم | kanḥšəm | ik schaam me, ik ben verlegen | werkwoord
كانغوت | kanġəwwət | ik schreeuw | werkwoord
كانتخاصم | kantxāṣəm | ik maak ruzie | werkwoord
كانسرق | kansrəq | ik steel | werkwoord
معلمة | mʿəllma | juf, lerares | zelfstandig naamwoord
عصا | ʿṣa | stok | zelfstandig naamwoord
شيطان | šīṭān | ondeugend kind;duivel | zelfstandig naamwoord | Over een kind is het bijna een koosnaam.
""")
gr = [
    gram("Vroeger deed ik altijd: kunt + ka-",
        vb("""كنت كانلعب ف الدرب كل نهار. | kunt kanlʿəb f d-dərb kul nhār. | Ik speelde elke dag in de buurt.
جداتي كانت كاتحكي لينا القصص. | jəddāti kānət katḥki līna l-qiṣaṣ. | Mijn oma vertelde ons altijd verhalen.
كنا كانخافو من الضلام. | kunna kanxāfu mən ḍ-ḍlām. | We waren bang in het donker."""),
        tekst("Je kent dit uit les 28. Nu ga je het in alle personen vlot gebruiken. **Allebei** de werkwoorden krijgen de persoon:"),
        tabel(["Wie", "Darija", "Nederlands"], [
            ["ik", "كنت كانلعب|kunt kanlʿəb", "ik speelde altijd"], ["jij", "كنتي كاتلعب|kunti katlʿəb", "jij speelde altijd"], ["hij", "كان كايلعب|kān kaylʿəb", "hij speelde altijd"], ["zij", "كانت كاتلعب|kānət katlʿəb", "zij speelde altijd"], ["wij", "كنا كانلعبو|kunna kanləʿbu", "wij speelden altijd"], ["jullie", "كنتو كاتلعبو|kuntu katləʿbu", "jullie speelden altijd"], ["zij (groep)", "كانو كايلعبو|kānu kayləʿbu", "zij speelden altijd"]], [1]),
        waarom("*Kunt* zet de klok terug, *ka-* zegt dat het steeds weer gebeurde. Het Nederlands heeft maar één vorm (*ik speelde*) en moet er *altijd, vaak* of *vroeger* bij zeggen. In het Darija hoor je het aan het werkwoord zelf.")),
    gram("Gewoonte of één keer?",
        tabel(["Steeds weer", "Eén keer"], [
            ["كنت كانجري|kunt kanjri", "جريت|jrīt"], ["كانت كاتبكي|kānət katbki", "بكات|bkāt"], ["كنا كانتخاصمو|kunna kantxāṣmu", "تخاصمنا|txāṣəmna"], ["كانو كايزورونا|kānu kayzūrūna", "زارونا|zārūna"]], [0, 1]),
        tekst("Hoor je *kul nhār, dīma, kul mərra*? Dan *kunt* + *ka-*. Hoor je *wāḥəd n-nhār, l-bārəḥ, mərra wəḥda*? Dan de gewone verleden tijd."),
        waarom("Met de verkeerde vorm vertel je een ander verhaal: «سرقت التفاح» (*ik heb één keer appels gestolen*) of «كنت كانسرق التفاح» (*ik was een appeldief*)."),
        letop("Ontkennen doe je bij het eerste werkwoord: «ما كنتش كانخاف» (*ik was nooit bang*).")),
    gram("Gewend zijn, en nu niet meer",
        vb("""أنا موالف كانفيق بكري. | āna mwāləf kanfīq bəkri. | Ik ben gewend om vroeg op te staan.
ما بقيتش كانلعب الكورة. | ma bqītš kanlʿəb l-kūra. | Ik voetbal niet meer."""),
        tekst("«موالف» (vrouw «موالفة», groep «موالفين») + *ka-* is *gewend om*. *Niet meer* is **«ما بقيتش»** + *ka-*, letterlijk *ik bleef niet ik speel*."),
        waarom("Met deze twee maak je de brug van vroeger naar nu: *kunt kan-…, dāba ma bqītš kan-…* Precies wat je nodig hebt om over veranderingen te praten.")),
    gram("Gesprek: twee broers halen herinneringen op",
        vb("""عقلتي على الدرب القديم؟ | ʿqəlti ʿla d-dərb l-qdīm? | Weet je de oude buurt nog?
كيفاش ننسى! كنا كانلعبو الغميضة حتى لليل. | kīfāš nənsa! kunna kanləʿbu l-ġəmmīḍa ḥtta l-l-līl. | Hoe zou ik dat vergeten! We speelden verstoppertje tot het donker was.
نتا كنتي شيطان! كنتي كاتسرق التفاح ديال الجيران. | nta kunti šīṭān! kunti katsrəq t-təffāḥ dyāl j-jīrān. | Jij was een ondeugd! Je stal altijd de appels van de buren.
ونتا كنتي كاتبكي ملي مي كاتغوت! | u nta kunti katbki məlli mmi katġəwwət! | En jij huilde altijd als mama schreeuwde!
ديك الساعة ما كانش التيليفون، وكنا فرحانين. | dīk s-sāʿa ma kānš t-tilifūn, u kunna fərḥānīn. | Toen was er geen telefoon, en we waren gelukkig.
دابا ما بقاوش الولاد كايلعبو برا. | dāba ma bqāwš l-wlād kayləʿbu bərra. | Nu spelen de kinderen niet meer buiten."""),
        letop("«كيفاش ننسى!» is een retorische vraag: *hoe zou ik dat vergeten!* Met de kale vorm klinkt *hoe* als *hoe zou*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "طفولة | jeugd\nعادة | gewoonte\nغميضة | verstoppertje\nحبل | touw\nعصا | stok"),
        ko(V, "كانجري | ik ren\nكانبكي | ik huil\nكانخاف | ik ben bang\nكانغوت | ik schreeuw\nكانسرق | ik steel"),
        lu(V, "ديك الساعة", "Wat hoor je?", ["toen, in die tijd", "elke keer", "nu meteen"], "Je hoorde *dīk s-sāʿa*."),
        mk(V, "Een kind haalt steeds kattenkwaad uit. Hoe noem je het?", ["شيطان", "عروسة", "معلمة"], "Ondeugend.", x="شيطان"),
    ]),
    ("Kunt + ka-", [
        vv(VR, "Zet \"altijd spelen\" in de goede persoon:", [("ik", "كنت كانلعب", "kunt kanlʿəb"), ("hij", "كان كايلعب", "kān kaylʿəb"), ("wij", "كنا كانلعبو", "kunna kanləʿbu")], "Allebei de werkwoorden veranderen."),
        iv(VR, "ملي كانت صغيرة، ختي ___ كاتخاف من الكلاب.", "Toen ze klein was, was mijn zus bang voor honden.", ["كانت", "كان", "غادي"], "Zij: *kānət kat-*.", x="كانخاف"),
        iv(VR, "البارح ولدي ___ حيت طاح.", "Gisteren huilde mijn zoon omdat hij viel.", ["بكا", "كان كايبكي", "كايبكي"], "Eén keer: gewone verleden tijd.", x="كانبكي"),
        mk(VR, "Welke zin is een **gewoonte**?", ["كنا كانجريو ف الجردة", "جرينا ف الجردة", "غادي نجريو ف الجردة"], "*Kunna* + *kan-*.", x="كانجري"),
        mk(VR, "Hoe zeg je \"Ik rook niet meer\"?", ["ما بقيتش كانكمي", "ما كنتش كانكمي", "ما كميتش"], "*Niet meer*: «ما بقيتش».", x="كانكمي"),
        lu(VR, "با كان كايدينا للبحر كل جمعة", "Wat hoor je?", ["Papa nam ons elke vrijdag mee naar het strand.", "Papa nam ons vrijdag mee naar het strand.", "Papa gaat ons vrijdag meenemen naar het strand."], "*Kān kay-*: steeds weer."),
    ]),
    ("Zinnen bouwen", [
        od(VR, "Mijn opa vertelde ons elke avond een verhaal.", "جدي كان كايحكي لينا حكاية كل ليلة.", "Persoon, *kān*, *kay-*.", ["كل ليلة. جدي كان كايحكي لينا حكاية", "كان جدي كايحكي لينا حكاية كل ليلة."]),
        od(VR, "We waren niet gewend aan de kou.", "ما كناش موالفين بالبرد.", "*Aan*: «ب»."),
        iv(VR, "أنا ___ كانشرب القهوة بلا سكر.", "Ik ben gewend koffie zonder suiker te drinken. (een man)", ["موالف", "موالفين", "عادة"], "«موالف» + *ka-*.", x="موالف"),
    ]),
    ("Vertalen", [
        an(VR, "كنت كانحشم نهضر مع المعلمة.", "kunt kanḥšəm nəhḍər mʿa l-mʿəllma.", ["ik {durfde niet/schaamde me om/was te verlegen om/was verlegen om} met de {juf/lerares} te praten"], "Na *zich schamen* de kale vorm.", x="كانحشم"),
        an(VR, "ف الطفولة ديالي ما كانش عندنا أنترنيت.", "f ṭ-ṭufūla dyāli ma kānš ʿəndna ʾanṭirnit.", ["in mijn {jeugd/kindertijd} hadden {we/wij} geen internet"], "«ما كانش عندنا»: we hadden niet.", x="طفولة"),
        na(VR, "Ik speelde altijd met mijn broer.", "{/أنا }كنت {/ديما }كانلعب {/ديما }مع خويا", "*kunt kanlʿəb mʿa xūya*.", x="كنت"),
        na(VR, "Zij (één vrouw) werkte in een fabriek.", "{/هي }كانت {كاتخدم/خدامة} ف {معمل/واحد المعمل/شي معمل}", "*kānət katxdəm f məʿməl*.", x="معمل"),
        na(VR, "Ik was altijd bang.", "{/أنا }كنت {/ديما }{كانخاف/خايف/خايفة}{/ ديما}", "*kunt dīma kanxāf*.", x="كانخاف"),
    ]),
    ("Zelf spreken", [spreek(VR, "Vertel hardop twee minuten over je jeugd: waar je woonde, wat je elke dag deed, wat je leuk vond, waar je bang voor was en wat nu anders is.",
        """ملي كنت صغير، كنا ساكنين حدا البحر. كنت كانعوم كل نهار ف الصيف. | məlli kunt ṣġīr, kunna sāknīn ḥda l-bḥər. kunt kanʿūm kul nhār f ṣ-ṣīf. | Toen ik klein was, woonden we bij de zee. In de zomer zwom ik elke dag.
كنت كانخاف من الضلام. دابا ما بقيتش كانخاف! | kunt kanxāf mən ḍ-ḍlām. dāba ma bqītš kanxāf! | Ik was bang in het donker. Nu ben ik niet bang meer!""",
        ["Ik gebruikte *kunt / kunna* + *ka-* minstens acht keer.", "Ik vertelde ook één gebeurtenis in de gewone verleden tijd.", "Ik gebruikte *ma bqītš*.", "Ik gebruikte *dīk s-sāʿa* of *kul mərra*."],
        "Vraag dit ook aan een oudere Marokkaanse buurman of oma. Je krijgt prachtige verhalen en hoort deze vorm honderd keer.")]),
]
toets = [
    ko(V, "معلمة | juf\nعروسة | bruid\nدرب | steegje\nكانحشم | ik schaam me\nكانتخاصم | ik maak ruzie"),
    mk(VR, "Welk woord hoort bij een gewoonte?", ["كل نهار", "واحد النهار", "البارح"], "*Elke dag.*", x="كل نهار"),
    mk(VR, "Wat betekent «كانت كاتغوت بزاف»?", ["Zij schreeuwde altijd veel.", "Zij schreeuwde één keer.", "Zij gaat veel schreeuwen."], "*Kānət kat-*: gewoonte.", x="كانغوت"),
    mk(VR, "Waar komt de «ش» in \"wij speelden nooit buiten\"?", ["aan «كنا»", "aan «كانلعبو»", "nergens"], "«ما كناش كانلعبو برا».", x="كنا"),
    mk(VR, "Wat betekent «ما بقيتش كاناكل اللحم»?", ["Ik eet geen vlees meer.", "Ik at nooit vlees.", "Ik heb nog geen vlees gegeten."], "«ما بقيتش»: niet meer.", x="بقيت"),
    lu(VR, "كنا كانتخاصمو على البي", "Waarover maakten ze ruzie?", ["knikkers", "de pop", "het touw"], "*l-bi*: knikkers."),
    lu(VR, "ما كنتش كانقرا مزيان", "Wat hoor je?", ["Ik leerde vroeger niet goed.", "Ik leer niet meer goed.", "Hij leerde vroeger niet goed."], "*ma kuntš kan-*: ik, vroeger."),
    iv(VR, "الواليدين ديالي كانو ___ بزاف.", "Mijn ouders werkten altijd veel.", ["كايخدمو", "خدمو", "كايخدم"], "*Kānu* + *kay-…-u*.", x="الواليدين"),
    vv(VR, "Zet \"altijd huilen\" in de goede persoon:", [("jij", "كنتي كاتبكي", "kunti katbki"), ("zij (één vrouw)", "كانت كاتبكي", "kānət katbki"), ("zij (groep)", "كانو كايبكيو", "kānu kaybkiw")], "Allebei de werkwoorden."),
    od(VR, "In die tijd ging iedereen te voet naar school.", "ديك الساعة كلشي كان كايمشي للمدرسة على رجليه.", "«كلشي» is hier *iedereen*, enkelvoud."),
    an(VR, "كل مرة كنت كاننسى الساروت.", "kul mərra kunt kannsa s-sārūt.", ["{elke/iedere} keer vergat ik de sleutel", "ik vergat {elke/iedere} keer de sleutel"], "«كل مرة» + gewoonte.", x="كل مرة"),
    na(VR, "Wij woonden in een dorp.", "{/حنا }كنا ساكنين ف {دوار/واحد الدوار/شي دوار/قرية/واحد القرية}", "*kunna sāknīn f duwwār*.", x="دوار"),
    na(VR, "Mijn moeder kookte elke dag.", "{مي/الواليدة} كانت كاتطيب كل نهار", "*mmi kānət kaṭṭəyyəb kul nhār*.", x="كل نهار"),
]
les(2, 5, "L50", "Toen ik klein was", "Over gewoontes van vroeger vertellen", ["vertellen wat ik vroeger altijd deed.", "een gewoonte onderscheiden van één gebeurtenis.", "zeggen dat iets niet meer zo is."], wd, gr, oef, toets)

# ───────────────────────────── L51 ─────────────────────────────
wd = woorden(2, 5, "L51", """
واحد الراجل | wāḥəd r-rājəl | een (zekere) man | uitdrukking
شي نهار | ši nhār | ooit, op een of andere dag | uitdrukking
واحد الليلة | wāḥəd l-līla | op een nacht | uitdrukking
قصة | qiṣṣa | verhaal | zelfstandig naamwoord
وقع | wqəʿ | het gebeurde, er gebeurde | werkwoord | | طرا
شنو وقع؟ | šnu wqəʿ? | wat is er gebeurd? | uitdrukking | | شنو طرا؟
فجأة | fəjʾa | plotseling | bijwoord | | فجاة
على غفلة | ʿla ġəfla | onverwacht, ineens | uitdrukking
بالصدفة | b ṣ-ṣudfa | toevallig | bijwoord
داز | dāz | hij kwam langs;hij ging voorbij | werkwoord
جرا | jra | hij rende | werkwoord | | جرى
تخلعت | txləʿt | ik schrok | werkwoord
ضلام | ḍlām | donker, duisternis | zelfstandig naamwoord | | ظلام
غابة | ġāba | bos | zelfstandig naamwoord
قرية | qərya | dorp | zelfstandig naamwoord
حس | ḥəss | geluid, lawaai | zelfstandig naamwoord
سكات | skāt | stilte | zelfstandig naamwoord
ما عرفت ما ندير | ma ʿrəft ma ndīr | ik wist niet wat ik moest doen | uitdrukking
حقيقي | ḥaqīqi | echt, waar gebeurd | bijvoeglijk naamwoord
كمل ليا | kəmməl liya | vertel verder | uitdrukking
""")
gr = [
    gram("Een zekere man, een of andere man",
        vb("""واحد الراجل دق ف الباب. | wāḥəd r-rājəl dəqq f l-bāb. | Een man klopte op de deur.
شي راجل سول عليك. | ši rājəl səwwəl ʿlīk. | Een of andere man vroeg naar je.
راجل ومرا | rājəl u mra | een man en een vrouw"""),
        tabel(["Vorm", "Voorbeeld", "Betekenis"], [
            ["wāḥəd + lidwoord", "واحد البنت|wāḥəd l-bənt", "een bepaald meisje, dat ik in gedachten heb"], ["ši, geen lidwoord", "شي بنت|ši bənt", "een of ander meisje, ik weet niet wie"], ["niets", "بنت|bənt", "een meisje, het maakt niet uit"]], [1]),
        waarom("Het Nederlandse *een* kan alle drie betekenen. In het Darija laat je horen wat je weet. Begin je een verhaal, dan is het altijd «واحد»: jij kent de hoofdpersoon al, de luisteraar nog niet."),
        letop("«واحد» blijft gelijk voor man en vrouw: *wāḥəd l-bənt*. Bij een groep: «شي ناس» (*ši nās*), een paar mensen.")),
    gram("Toen: məlli, en ineens",
        vb("""ملي حليت الباب، ما كان حتى واحد. | məlli ḥəllīt l-bāb, ma kān ḥtta wāḥəd. | Toen ik de deur opendeed, was er niemand.
كنت ناعس، وفجأة سمعت واحد الحس. | kunt nāʿəs, u fəjʾa sməʿt wāḥəd l-ḥəss. | Ik sliep, en plotseling hoorde ik een geluid."""),
        tekst("«ملي» + verleden tijd is *toen*. Voor spanning zet je eerst rustig de achtergrond neer (*kunt nāʿəs*) en laat je dan iets **ineens** gebeuren: «فجأة», «على غفلة», «وهو يجي…»."),
        waarom("Een schrik werkt alleen als het daarvoor stil was. Goede vertellers nemen de tijd voor de achtergrond en maken de gebeurtenis kort."),
        letop("«شنو» in een bijzin wordt vaak «ما» of «آش»: «ما عرفت ما ندير» (*ik wist niet wat ik moest doen*).")),
    gram("Je luisteraar vasthouden",
        tabel(["Verteller", "Luisteraar"], [
            ["سمع شنو وقع ليا!|sməʿ šnu wqəʿ liya!", "شنو وقع؟|šnu wqəʿ?"], ["واحد النهار…|wāḥəd n-nhār…", "إييه، كمل ليا!|iyyəh, kəmməl liya!"], ["ما غاديش تيقني!|ma ġādīš ttīqni!", "والله؟|wəllāh?"], ["وف اللخر…|u f l-ləxxər…", "يا سلام!|ya salām!"]], [0, 1]),
        waarom("Een verhaal in het Darija maak je samen. De luisteraar zwijgt niet beleefd, maar vraagt, roept en lacht. Zwijg je, dan denkt de verteller dat je hem niet volgt."),
        letop("«ما غاديش تيقني» is *je zult me niet geloven*.")),
    gram("Een verhaal: het geluid in de nacht",
        vb("""واحد الليلة كنت بوحدي ف الدار. كان الضلام والسكات. | wāḥəd l-līla kunt b-wəḥdi f d-dār. kān ḍ-ḍlām u s-skāt. | Op een nacht was ik alleen thuis. Het was donker en stil.
فجأة سمعت واحد الحس ف الكوزينة. تخلعت! | fəjʾa sməʿt wāḥəd l-ḥəss f l-kuzīna. txləʿt! | Plotseling hoorde ik een geluid in de keuken. Ik schrok!
ما عرفت ما ندير. خديت واحد العصا ومشيت بشوية. | ma ʿrəft ma ndīr. xdīt wāḥəd l-ʿṣa u mšīt b-šwiyya. | Ik wist niet wat ik moest doen. Ik pakte een stok en liep er zachtjes heen.
ملي شعلت الضو، شفت شي حاجة كاتجري. | məlli šʿəlt ḍ-ḍu, šəft ši ḥāja katjri. | Toen ik het licht aandeed, zag ik iets rennen.
كان غير القط ديال الجيران، كاياكل الحوت ديالي! | kān ġīr l-qəṭṭ dyāl j-jīrān, kayākul l-ḥūt dyāli! | Het was alleen de kat van de buren, die mijn vis opat!"""),
        letop("Zie je de bouw? Tijd, achtergrond, schrik, actie, ontknoping. Vijf zinnen zijn genoeg voor een goed verhaal.")),
]
T1 = "واحد النهار با كان غادي للخدمة. ف الطريق لقى واحد البزطام فيه بزاف د الفلوس. ما عرف ما يدير. سول الناس، ولكن حتى واحد ما عرف ديالمن. من بعد جا واحد الشيباني كايبكي. البزطام كان ديالو! عطاه با البزطام، والشيباني عطاه تفاحة."
oef = [
    ("Woorden herkennen", [
        ko(V, "قصة | verhaal\nغابة | bos\nقرية | dorp\nضلام | duisternis\nسكات | stilte"),
        ko(VE, "فجأة | plotseling\nبالصدفة | toevallig\nتخلعت | ik schrok\nداز | hij kwam langs\nجرا | hij rende"),
        lu(VE, "شنو وقع؟", "Wat hoor je?", ["Wat is er gebeurd?", "Wat zei hij?", "Wie kwam er langs?"], "Je hoorde *šnu wqəʿ?*"),
        mk(D, "Je wilt dat iemand doorvertelt. Wat zeg je?", ["كمل ليا", "سكات", "ما عرفت ما ندير"], "*Vertel verder.*", x="كمل ليا"),
    ]),
    ("Een, een zekere, een of andere", [
        mk(OB, "Je begint een verhaal over een vrouw. Wat zeg je?", ["واحد المرا", "شي مرا", "المرا"], "De hoofdpersoon die jij al kent.", x="واحد الراجل"),
        mk(OB, "Iemand belde, je weet niet wie. Wat zeg je?", ["شي واحد عيط", "الواحد عيط", "حتى واحد ما عيط"], "«شي واحد»: iemand.", x="شي واحد"),
        iv(OB, "واحد ___ كان ساكن ف الغابة.", "Een man woonde in het bos.", ["الراجل", "راجل", "رجال"], "«واحد» + lidwoord.", x="غابة"),
        iv(OB, "واش عندك ___ فكرة؟", "Heb je een of ander idee?", ["شي", "واحد", "هاد"], "«شي» zonder lidwoord.", x="فكرة"),
        iv(VE, "كنا كاناكلو، و___ دخل واحد القط.", "We waren aan het eten en ineens kwam er een kat binnen.", ["على غفلة", "كل مرة", "ديما"], "Ineens: «على غفلة».", x="على غفلة"),
    ]),
    ("Een verhaal lezen", [
        mk(LE, "Wat vond vader?", ["een portemonnee met geld", "een tas met appels", "een telefoon"], "*wāḥəd l-bəẓṭām fīh bəzzāf d l-flūs*.", ar=T1),
        mk(LE, "Van wie was het?", ["van een oude man", "van een buurman", "niemand wist het"], "*l-bəẓṭām kān dyālu*.", ar=T1),
        mk(LE, "Wat kreeg vader?", ["een appel", "geld", "niets"], "*š-šībāni ʿṭāh təffāḥa*.", ar=T1),
        od(VE, "Toen ik de deur opendeed, zag ik een oude man.", "ملي حليت الباب، شفت واحد الشيباني.", "«ملي» + verleden tijd.", ["شفت واحد الشيباني. ملي حليت الباب،"]),
        lu(VE, "تلاقيت معاه بالصدفة ف المطار", "Waar ontmoetten ze elkaar toevallig?", ["op het vliegveld", "op het station", "in de haven"], "*f l-maṭār*."),
    ]),
    ("Vertalen", [
        an(OB, "شي نهار غادي نسكن حدا البحر.", "ši nhār ġādi nəskən ḥda l-bḥər.", ["ooit {ga ik/zal ik} {bij de zee/aan zee/naast de zee} wonen", "op een dag {ga ik/zal ik} {bij de zee/aan zee/naast de zee} wonen"], "«شي نهار» in de toekomst: ooit.", x="شي نهار"),
        an(VE, "سمعت واحد الحس وتخلعت.", "sməʿt wāḥəd l-ḥəss u txləʿt.", ["ik hoorde een {geluid/lawaai} en {/ik }schrok"], "*txləʿt*: ik schrok.", x="تخلعت"),
        na(VE, "Wat is er gebeurd?", "{شنو/آشنو/آش} {وقع/طرا}", "*šnu wqəʿ?*", x="شنو وقع؟"),
        na(OB, "Op een nacht hoorde ik een geluid.", "واحد الليلة {/أنا }سمعت {واحد الحس/شي حس/حس/واحد الصوت}", "*wāḥəd l-līla sməʿt wāḥəd l-ḥəss*.", x="واحد الليلة"),
        na(VE, "Ik wist niet wat ik moest doen.", "{/أنا }ما {عرفت ما ندير/عرفتش شنو ندير/عرفتش ما ندير/عرفت شنو ندير}", "*ma ʿrəft ma ndīr*.", x="ما عرفت ما ندير"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop een klein spannend verhaal dat je echt is overkomen, in minstens acht zinnen: tijd, achtergrond, iets wat ineens gebeurt, wat je deed en hoe het afliep.",
        """واحد النهار كنت غادي بالبيسكليت. كان الضباب وما شفت والو. | wāḥəd n-nhār kunt ġādi b l-bisklīt. kān ḍ-ḍbāb u ma šəft wālu. | Op een dag was ik op de fiets. Het was mistig en ik zag niets.
على غفلة خرج واحد الكلب! تخلعت وطحت ف الما. | ʿla ġəfla xrəj wāḥəd l-kəlb! txləʿt u ṭəḥt f l-ma. | Ineens kwam er een hond tevoorschijn! Ik schrok en viel in het water.""",
        ["Ik begon met *wāḥəd n-nhār* of *wāḥəd l-līla*.", "Ik zette eerst de achtergrond neer met *kunt*.", "Er gebeurde iets met *fəjʾa* of *ʿla ġəfla*.", "Ik eindigde met een ontknoping."],
        "Vertel hetzelfde verhaal drie keer. De derde keer hoef je niet meer over de woorden na te denken en kun je het spannend maken.")]),
]
toets = [
    ko(VE, "حس | geluid\nحقيقي | waar gebeurd\nواحد الليلة | op een nacht\nعلى غفلة | onverwacht\nوقع | het gebeurde"),
    mk(OB, "Wat is het verschil tussen «واحد الراجل» en «شي راجل»?", ["de verteller kent hem, of juist niet", "één man of meer mannen", "er is geen verschil"], "«واحد»: bepaald; «شي»: een of andere.", x="واحد الراجل"),
    mk(OB, "Welke vorm is goed?", ["واحد البنت", "واحد بنت", "واحدة البنت"], "«واحد» + lidwoord, altijd gelijk.", x="بنت"),
    mk(VE, "Wat zeg je om iemand nieuwsgierig te maken?", ["سمع شنو وقع ليا!", "صافي، ما كاين والو.", "ما عنديش الوقت."], "*Luister wat mij is overkomen!*", x="وقع"),
    mk(LE, "Aan wie vroeg vader van wie de portemonnee was?", ["aan de mensen", "aan de politie", "aan zijn baas"], "*səwwəl n-nās*.", ar=T1),
    lu(VE, "واحد الراجل داز وسول عليك", "Wat hoor je?", ["Een man kwam langs en vroeg naar je.", "Een man belde en vroeg naar je.", "Een vrouw kwam langs en vroeg naar je."], "*dāz u səwwəl ʿlīk*."),
    lu(VE, "هادي قصة حقيقية", "Wat zegt de verteller?", ["Het verhaal is waar gebeurd.", "Het verhaal is verzonnen.", "Het verhaal is lang."], "*ḥaqīqiyya*: echt."),
    iv(VE, "___ وصلت للدار، لقيت الباب محلول.", "Toen ik thuiskwam, vond ik de deur open.", ["ملي", "كل مرة", "باش"], "*Toen*: «ملي».", x="ملي"),
    iv(VE, "كنت ناعسة، و___ طاح السرجم.", "Ik sliep, en plotseling viel het raam eruit.", ["فجأة", "ديما", "شي نهار"], "Plotseling.", x="فجأة"),
    vt(ZW, "Zet «جرا» (rennen) in de verleden tijd:", "jra", "ana huwa huma", "*jrīt, jra, jrāw*."),
    od(VE, "Op een nacht liep een man door het bos.", "واحد الليلة واحد الراجل كان غادي ف الغابة.", "Tijd, hoofdpersoon, achtergrond.", ["واحد الراجل واحد الليلة كان غادي ف الغابة."]),
    an(VE, "كنا بوحدنا وما عرفنا ما نديرو.", "kunna b-wəḥdna u ma ʿrəfna ma ndīru.", ["{we/wij} waren alleen en {/we /wij }wisten niet wat {we/wij} moesten doen"], "Kale vorm na «ما».", x="ما عرفت ما ندير"),
    na(OB, "Een vrouw kwam langs.", "{واحد المرا/شي مرا} {دازت/جات}", "*wāḥəd l-mra dāzət*.", x="داز"),
]
les(2, 5, "L51", "Eén keer…", "Een verhaal beginnen en opbouwen", ["een verhaal beginnen met een hoofdpersoon.", "spanning opbouwen met een achtergrond en iets wat ineens gebeurt.", "als luisteraar goed reageren."], wd, gr, oef, toets)

# ───────────────────────────── L52 ─────────────────────────────
wd = woorden(2, 5, "L52", """
قبل ما | qbəl ma | voordat | voegwoord
بعد ما | bəʿd ma | nadat | voegwoord | | من بعد ما;مورا ما
حتى | ḥtta | totdat;zelfs | voegwoord
على ما | ʿla ma | tegen de tijd dat | voegwoord
بينما | binama | terwijl | voegwoord
أول حاجة | ʾuwwəl ḥāja | het eerste, om te beginnen | uitdrukking | | اول حاجة
من بعدها | mən bəʿdha | daarna | bijwoord
ف التالي | f t-tāli | uiteindelijk, aan het eind | uitdrukking | | فالتالي
ديك اللحظة | dīk l-ləḥḍa | op dat moment | uitdrukking
شوية بشوية | šwiyya b-šwiyya | stap voor stap, geleidelijk | uitdrukking
بالزربة | b z-zərba | gehaast, snel | bijwoord
خطوة | xəṭwa | stap | zelfstandig naamwoord
وجدت | wəjjədt | ik maakte klaar, ik bereidde voor | werkwoord | Familie van «واجد».
رتبت | rəttəbt | ik ruimde op | werkwoord
نقيت | nəqqīt | ik maakte schoon | werkwoord | Familie van «نقي».
غسلت | ġsəlt | ik waste | werkwoord
لبست | lbəst | ik trok aan | werkwoord
تعشيت | tʿəššīt | ik at 's avonds | werkwoord
ساليت | sālīt | ik was klaar, ik rondde af | werkwoord
سالا | sāla | het was afgelopen, hij was klaar | werkwoord | | سالى
""")
gr = [
    gram("Voordat, nadat, totdat",
        vb("""غسلت يدي قبل ما ناكل. | ġsəlt yəddi qbəl ma nākul. | Ik waste mijn handen voordat ik ging eten.
خرجنا بعد ما كلينا. | xrəjna bəʿd ma klīna. | We gingen weg nadat we hadden gegeten.
تسنيت حتى جا الطوبيس. | tsənnīt ḥtta ja ṭ-ṭūbīs. | Ik wachtte totdat de bus kwam."""),
        tabel(["Woord", "Wat volgt?", "Voorbeeld"], [
            ["قبل ما|qbəl ma", "kaal werkwoord", "قبل ما نمشي|qbəl ma nəmši"], ["بعد ما|bəʿd ma", "verleden tijd", "بعد ما مشيت|bəʿd ma mšīt"], ["حتى|ḥtta", "verleden: gebeurd", "حتى جا|ḥtta ja"], ["حتى|ḥtta", "kaal: moet nog", "حتى يجي|ḥtta yji"]], [0, 2]),
        waarom("Denk aan het moment zelf. Bij *voordat* is het tweede ding nog niet gebeurd: kaal werkwoord, ook als het hele verhaal gisteren was. Bij *nadat* is het al klaar: verleden tijd. Bij *totdat* kan het allebei."),
        letop("Het «ما» in «قبل ما» is **niet** *niet*. Er komt ook geen «ش» achter.")),
    gram("De wegwijzers van een verhaal",
        tabel(["Plaats", "Darija", "Nederlands"], [
            ["begin", "أول حاجة|ʾuwwəl ḥāja", "om te beginnen"], ["midden", "من بعد، من بعدها|mən bəʿd, mən bəʿdha", "daarna"], ["tegelijk", "ديك اللحظة|dīk l-ləḥḍa", "op dat moment"], ["tegelijk", "بينما|binama", "terwijl"], ["langzaam", "شوية بشوية|šwiyya b-šwiyya", "geleidelijk"], ["eind", "ف التالي، ف اللخر|f t-tāli, f l-ləxxər", "uiteindelijk"]], [1]),
        waarom("Beginners vertellen met *en toen, en toen, en toen* (*u mən bəʿd, u mən bəʿd*). Met drie verschillende wegwijzers klinkt hetzelfde verhaal ineens volwassen.")),
    gram("Klaar zijn: sālīt",
        vb("""ملي ساليت الخدمة، مشيت للدار. | məlli sālīt l-xədma, mšīt l-d-dār. | Toen ik klaar was met werken, ging ik naar huis.
الفيلم سالا مع الحداش. | l-film sāla mʿa l-ḥḍāš. | De film was om elf uur afgelopen.
على ما وصلنا، سالات الحفلة. | ʿla ma wṣəlna, sālāt l-ḥəfla. | Tegen de tijd dat we aankwamen, was het feest afgelopen."""),
        waarom("«سالا» is een echt werkwoord: een mens **rondt af**, een film **loopt af**. Het hoort bij «مسالي» (*klaar, vrij*) uit les 45. Eén familie, drie keer nuttig.")),
    gram("Een dag die misging, in volgorde",
        vb("""أول حاجة، فقت معطل حيت التيليفون كان طافي. | ʾuwwəl ḥāja, fəqt mʿəṭṭəl ḥīt t-tilifūn kān ṭāfi. | Om te beginnen werd ik te laat wakker omdat mijn telefoon uit stond.
لبست حوايجي بالزربة وخرجت قبل ما نفطر. | lbəst ḥwāyji b z-zərba u xrəjt qbəl ma nəfṭər. | Ik trok gehaast mijn kleren aan en ging weg zonder te ontbijten.
على ما وصلت للمحطة، مشا التران. | ʿla ma wṣəlt l-l-məḥəṭṭa, mša t-trān. | Tegen de tijd dat ik op het station was, was de trein weg.
تسنيت ساعة، ومن بعدها صبات الشتا. | tsənnīt sāʿa, u mən bəʿdha ṣəbbat š-šta. | Ik wachtte een uur en daarna begon het te regenen.
ف التالي وصلت للخدمة، ولقيت الباب مسدود. كان نهار الحد! | f t-tāli wṣəlt l-l-xədma, u lqīt l-bāb məsdūd. kān nhār l-ḥədd! | Uiteindelijk kwam ik op mijn werk aan en vond ik de deur dicht. Het was zondag!"""),
        letop("«قبل ما نفطر» vertaal je hier het best met *zonder te ontbijten*: ik ging weg vóór het ontbijt, en dat kwam er niet meer van.")),
]
oef = [
    ("Woorden herkennen", [
        ko(VO, "قبل ما | voordat\nبعد ما | nadat\nبينما | terwijl\nف التالي | uiteindelijk\nأول حاجة | om te beginnen"),
        ko(V, "وجدت | ik maakte klaar\nرتبت | ik ruimde op\nنقيت | ik maakte schoon\nلبست | ik trok aan\nساليت | ik was klaar"),
        lu(VO, "شوية بشوية", "Wat hoor je?", ["stap voor stap", "gehaast", "op dat moment"], "Je hoorde *šwiyya b-šwiyya*."),
        mk(VO, "Welk woord is het tegenovergestelde van «بشوية»?", ["بالزربة", "بينما", "حتى"], "Rustig en gehaast.", x="بالزربة"),
    ]),
    ("Voordat, nadat, totdat", [
        iv(VO, "طفيت الضو قبل ما ___.", "Ik deed het licht uit voordat ik wegging.", ["نخرج", "خرجت", "كانخرج"], "Na «قبل ما»: kaal werkwoord.", x="قبل ما"),
        iv(VO, "بعد ما ___، غسلنا الطباسل.", "Nadat we hadden gegeten, deden we de afwas.", ["كلينا", "ناكلو", "كاناكلو"], "Na «بعد ما»: verleden tijd.", x="بعد ما"),
        iv(VO, "گلس هنا حتى ___ الطبيب.", "Blijf hier zitten tot de dokter komt.", ["يجي", "جا", "كايجي"], "Moet nog gebeuren: kaal.", x="حتى"),
        iv(VO, "بقينا ف القهوة حتى ___ الماتش.", "We bleven in het café tot de wedstrijd was afgelopen.", ["سالا", "يسالي", "كايسالي"], "Al gebeurd: verleden tijd.", x="سالا"),
        mk(VO, "Wat betekent «قبل ما ننعس»?", ["voordat ik ga slapen", "voordat ik niet slaap", "ik slaap eerder niet"], "«ما» is hier geen *niet*.", x="قبل ما"),
        vt(ZW, "Zet «سالا» (klaar zijn) in de verleden tijd:", "sala", "ana hiya hna", "*sālīt, sālāt, sālīna*."),
    ]),
    ("In volgorde", [
        lu(VO, "أول حاجة نقيت الدار، ومن بعدها طيبت", "Wat deed deze persoon eerst?", ["schoonmaken", "koken", "eten"], "*ʾuwwəl ḥāja nəqqīt d-dār*."),
        lu(VO, "قبل ما نمشي للسوق، دزت عند جداتي", "Waar ging deze persoon eerst heen?", ["naar oma", "naar de markt", "naar huis"], "Vóór de markt: langs oma."),
        od(VO, "Terwijl mijn moeder kookte, ruimde ik de kamer op.", "بينما كانت مي كاتطيب، رتبت البيت.", "Achtergrond na «بينما».", ["رتبت البيت. بينما كانت مي كاتطيب،"]),
        od(VO, "Uiteindelijk vonden we de weg.", "ف التالي لقينا الطريق.", "Het slot van een verhaal.", ["لقينا الطريق. ف التالي"]),
    ]),
    ("Vertalen", [
        an(VO, "وجدت كلشي قبل ما يجيو الضياف.", "wəjjədt kulši qbəl ma yjiw ḍ-ḍyāf.", ["ik {maakte alles klaar/heb alles klaargemaakt/had alles klaargemaakt/bereidde alles voor} voordat de gasten {kwamen/aankwamen}"], "Kaal werkwoord, maar in het Nederlands verleden tijd.", x="وجدت"),
        an(VO, "على ما فقت، كانو خرجو كاملين.", "ʿla ma fəqt, kānu xərju kāmlīn.", ["tegen de tijd dat ik wakker werd{,/} waren ze {allemaal/allen} {weg/vertrokken/weggegaan/naar buiten gegaan}"], "«كانو خرجو»: ze waren al weg.", x="على ما"),
        na(VO, "Ik waste mijn handen voordat ik at.", "{/أنا }غسلت يدي قبل ما ناكل", "*ġsəlt yəddi qbəl ma nākul*.", x="غسلت"),
        na(VO, "Toen ik klaar was, ging ik naar huis.", "{ملي/بعد ما} ساليت{،/} مشيت {للدار/لدارنا/ل الدار}", "*məlli sālīt, mšīt l-d-dār*.", x="ساليت"),
        na(VO, "Daarna aten we.", "{من بعدها/من بعد/ومن بعد} {/حنا }كلينا", "*mən bəʿdha klīna*.", x="من بعدها"),
    ]),
    ("Zelf spreken", [spreek(VO, "Vertel hardop wat je gisteren deed, van wakker worden tot slapen, in de goede volgorde. Gebruik geen enkele keer twee keer achter elkaar *u mən bəʿd*.",
        """أول حاجة درت الدوش، ومن بعدها فطرت مع الدراري. | ʾuwwəl ḥāja dərt d-dūš, u mən bəʿdha fṭərt mʿa d-drāri. | Eerst nam ik een douche en daarna ontbeet ik met de kinderen.
قبل ما ندخل للدار، شريت الخبز. ف التالي نعست بكري. | qbəl ma ndxəl l-d-dār, šrīt l-xubz. f t-tāli nʿəst bəkri. | Voordat ik naar huis ging, kocht ik brood. Uiteindelijk ging ik vroeg slapen.""",
        ["Ik gebruikte vijf verschillende wegwijzers.", "Na *qbəl ma* gebruikte ik de kale vorm.", "Na *bəʿd ma* gebruikte ik de verleden tijd.", "Mijn verhaal had een duidelijk eind."],
        "Schrijf de zes wegwijzers op een kaartje en leg het naast je. Vink ze af terwijl je vertelt.")]),
]
toets = [
    ko(VO, "على ما | tegen de tijd dat\nديك اللحظة | op dat moment\nمن بعدها | daarna\nخطوة | stap\nتعشيت | ik at 's avonds"),
    mk(VO, "Welke vorm volgt op «قبل ما»?", ["het kale werkwoord", "de verleden tijd", "het heden met *ka-*"], "Het was nog niet gebeurd.", x="قبل ما"),
    mk(VO, "Welke zin is goed?", ["بعد ما ساليت، خرجت", "بعد ما نسالي، خرجت", "بعد ما كانسالي، خرجت"], "Na «بعد ما»: verleden tijd.", x="بعد ما"),
    mk(VO, "Welk woord sluit een verhaal af?", ["ف التالي", "أول حاجة", "بينما"], "*Uiteindelijk.*", x="ف التالي"),
    mk(VO, "Wat betekent «تسنى حتى نجي»?", ["Wacht tot ik kom.", "Hij wachtte tot ik kwam.", "Wacht, ik kom niet."], "Opdracht + kale vorm.", x="حتى"),
    lu(VO, "بعد ما تعشينا، تفرجنا ف واحد الفيلم", "Wat deden ze na de film?", ["Dat hoor je niet.", "Ze aten.", "Ze gingen slapen."], "Eerst eten, dan de film; daarna hoor je niets."),
    lu(VO, "الدرس كايسالي مع الربعة ونص", "Hoe laat is de les afgelopen?", ["half vijf", "half vier", "vier uur"], "*r-rəbʿa u nəṣṣ*."),
    iv(VO, "غسلي سنانك قبل ما ___.", "Poets je tanden voordat je gaat slapen. (tegen een vrouw)", ["تنعسي", "نعستي", "كاتنعسي"], "Kaal, jij-vrouw.", x="سنان"),
    iv(VO, "___ كنت كانقرا، ختي كانت كاتلعب.", "Terwijl ik leerde, speelde mijn zus.", ["بينما", "قبل ما", "باش"], "*Terwijl*.", x="بينما"),
    od(VO, "Nadat het feest was afgelopen, maakten we het huis schoon.", "بعد ما سالات الحفلة، نقينا الدار.", "«حفلة» is vrouwelijk.", ["نقينا الدار. بعد ما سالات الحفلة،"]),
    an(VO, "تعلمت الدارجة شوية بشوية.", "tʿəlləmt d-dārija šwiyya b-šwiyya.", ["ik {heb stap voor stap Darija geleerd/leerde stap voor stap Darija/heb Darija stap voor stap geleerd/leerde Darija stap voor stap/heb geleidelijk Darija geleerd/leerde geleidelijk Darija}"], "«شوية بشوية»: stap voor stap.", x="شوية بشوية"),
    na(VO, "Bel me voordat je komt. (tegen een man)", "عيط ليا قبل ما تجي", "*ʿəyyəṭ liya qbəl ma tji*.", x="عيط ليا"),
    na(VO, "Ik wachtte tot hij kwam.", "{/أنا }تسنيت{/و} حتى جا", "*tsənnīt ḥtta ja*.", x="حتى"),
]
les(2, 5, "L52", "Eerst, daarna, uiteindelijk", "Een verhaal in volgorde vertellen", ["een verhaal in de goede volgorde vertellen.", "*voordat, nadat* en *totdat* gebruiken.", "afwisselen met verschillende wegwijzers."], wd, gr, oef, toets)

# ───────────────────────────── H13 ─────────────────────────────
gr = [
    gram("Overzicht: het gereedschap van de verteller",
        tabel(["Wat wil je?", "Gereedschap", "Voorbeeld"], [
            ["iemand introduceren", "wāḥəd + lidwoord", "واحد المرا|wāḥəd l-mra"], ["iemand aanwijzen", "lli", "المرا اللي شفتها|l-mra lli šəftha"], ["achtergrond", "kunt + ka-", "كنت كانقرا|kunt kanqra"], ["ineens", "fəjʾa + verleden", "فجأة دخل|fəjʾa dxəl"], ["ervoor", "qbəl ma + kaal", "قبل ما نجي|qbəl ma nji"], ["erna", "bəʿd ma + verleden", "بعد ما جيت|bəʿd ma jīt"]], [2]),
        waarom("Je introduceert iemand met «واحد», en vanaf dan heet hij «الراجل اللي…». De luisteraar kent hem nu. Dat is precies het verschil tussen *een* en *de*, maar dan als vertelkunst.")),
    gram("Een verhaal om na te vertellen",
        vb("""كان واحد الشيباني كايبيع التمر ف السوق كل نهار. | kān wāḥəd š-šībāni kaybīʿ t-tmər f s-sūq kul nhār. | Er was een oude man die elke dag dadels verkocht op de markt.
واحد النهار جا عندو ولد صغير ما عندوش الفلوس. | wāḥəd n-nhār ja ʿəndu wəld ṣġīr ma ʿəndūš l-flūs. | Op een dag kwam er een kleine jongen bij hem die geen geld had.
الشيباني عطاه كيلو د التمر وقال ليه: سير، نتلاقاو شي نهار. | š-šībāni ʿṭāh kīlu d t-tmər u qāl lih: sīr, nətlāqāw ši nhār. | De oude man gaf hem een kilo dadels en zei: ga maar, we zien elkaar ooit weer.
داز عشرين عام. الشيباني مرض، ومشا للسبيطار. | dāz ʿəšrīn ʿām. š-šībāni mrəḍ, u mša l-s-sbīṭār. | Er gingen twintig jaar voorbij. De oude man werd ziek en ging naar het ziekenhuis.
الطبيب اللي داواه ما بغاش الفلوس. | ṭ-ṭbīb lli dāwāh ma bġāš l-flūs. | De dokter die hem behandelde, wilde geen geld.
قال ليه: أنا هو الولد اللي عطيتيه التمر! | qāl lih: āna huwa l-wəld lli ʿṭītīh t-tmər! | Hij zei: ik ben de jongen aan wie je de dadels gaf!"""),
        letop("Lees het verhaal drie keer, leg het weg en vertel het na in je eigen woorden. Kijk daarna of je «اللي» en «واحد» goed gebruikte.")),
    gram("Reageren op een verhaal",
        tabel(["Gevoel", "Darija", "Nederlands"], [
            ["verbazing", "والله؟|wəllāh?", "echt waar?"], ["medelijden", "مسكين!|məskīn!", "arme man!"], ["nieuwsgierig", "وشنو درتي؟|u šnu dərti?", "en wat deed je?"], ["bewondering", "تبارك الله!|tbārk ḷḷāh!", "wat goed!"], ["ongeloof", "ما يمكنش!|ma yəmkənš!", "dat kan niet!"]], [1]),
        waarom("Met vijf reacties voer je al een half gesprek. Ze geven jou tijd om na te denken en de ander het gevoel dat je meeleeft.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "طفولة | jeugd\nلحية | baard\nغابة | bos\nخطوة | stap\nعادة | gewoonte"),
        ko(VE, "بالصدفة | toevallig\nفجأة | plotseling\nبينما | terwijl\nموالف | gewend\nنفس | dezelfde"),
        lu(BI, "البنت اللي كاتجري هي بنتي", "Wie is de dochter?", ["het meisje dat rent", "het meisje dat huilt", "het meisje dat schreeuwt"], "*lli katjri*."),
        mk(V, "Welk woord past bij «شيباني»?", ["عندو تمانين عام", "عندو عشر سنين", "عندو عشرين عام"], "Een oude man.", x="شيباني"),
    ]),
    ("De goede vorm", [
        iv(BI, "الناس ___ عرضونا ظراف.", "De mensen die ons uitnodigden, zijn aardig.", ["اللي", "باش", "بينما"], "«اللي»: die.", x="اللي"),
        iv(VR, "ملي كان صغير، كان ___ غير الحلوة.", "Toen hij klein was, at hij alleen snoep.", ["كاياكل", "كلا", "ياكل"], "Gewoonte: *kān kay-*.", x="حلوة"),
        iv(VO, "سد الباب قبل ما ___.", "Doe de deur dicht voordat je weggaat. (tegen een man)", ["تخرج", "خرجتي", "كاتخرج"], "Kaal werkwoord.", x="قبل ما"),
        mk(OB, "Hoe begin je een verhaal over een meisje?", ["واحد البنت كانت ساكنة ف قرية…", "شي بنت ساكنة ف قرية…", "البنت ساكنة ف قرية…"], "«واحد» voor de hoofdpersoon.", x="قرية"),
        vv(HH, "Vul aan met de terugwijzende vorm van «شريت»:", [("الكتاب اللي …", "شريتو", "šrītu"), ("الكسوة اللي …", "شريتها", "šrītha"), ("السراول اللي …", "شريتهم", "šrīthum")], "*-u, -ha, -hum*."),
    ]),
    ("Verhalen bouwen", [
        od(VE, "Op een dag vond ik de foto die ik zocht.", "واحد النهار لقيت التصويرة اللي كنت كانقلب عليها.", "«عليها» wijst terug naar de foto."),
        od(VO, "We bleven zitten tot de regen ophield.", "بقينا گالسين حتى حبسات الشتا.", "«حبس»: ophouden."),
        lu(VO, "قبل ما نتزوج، كنت ساكن مع خويا", "Wanneer woonde hij bij zijn broer?", ["voor zijn huwelijk", "na zijn huwelijk", "nu"], "*qbəl ma nətzəwwəj*."),
        mk(D, "Iemand vertelt dat hij is gevallen. Hoe reageer je?", ["مسكين! وشنو درتي؟", "مبروك!", "بالصحة!"], "Meeleven en doorvragen.", x="وقع"),
    ]),
    ("Vertalen", [
        an(BI, "نسيت سمية الراجل اللي هضرت معاه.", "nsīt smiyt r-rājəl lli hḍərt mʿāh.", ["ik ben de naam vergeten van de man met wie ik {sprak/heb gesproken/gesproken heb/praatte}", "ik {vergat/ben} de naam van de man met wie ik {sprak/heb gesproken/gesproken heb/praatte}{/ vergeten}"], "«معاه» achteraan.", x="نسيت"),
        an(VE, "كنت كانطيب، وفجأة سمعت شي واحد كايغوت.", "kunt kanṭəyyəb, u fəjʾa sməʿt ši wāḥəd kayġəwwət.", ["ik was aan het koken{,/} en {plotseling/ineens/opeens} hoorde ik iemand schreeuwen", "ik kookte{,/} en {plotseling/ineens/opeens} hoorde ik iemand schreeuwen"], "Achtergrond en gebeurtenis.", x="فجأة"),
        na(BI, "de vrouw die ik gisteren zag", "المرا اللي {شفتها/شفت} البارح", "*l-mra lli šəftha l-bārəḥ*.", x="شفتها"),
        na(VR, "Wij speelden altijd buiten.", "{/حنا }كنا {/ديما }كانلعبو {/ديما }برا", "*kunna kanləʿbu bərra*.", x="كنا"),
        na(VO, "Nadat ik had gegeten, sliep ik.", "{بعد ما/من بعد ما/ملي} كليت{،/} نعست", "*bəʿd ma klīt, nʿəst*.", x="بعد ما"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop het verhaal van de dadelverkoper na in je eigen woorden. Bedenk daarna een ander einde.",
        """كان واحد الشيباني كايبيع التمر. عطا التمر لواحد الولد اللي ما كانش عندو الفلوس. | kān wāḥəd š-šībāni kaybīʿ t-tmər. ʿṭa t-tmər l-wāḥəd l-wəld lli ma kānš ʿəndu l-flūs. | Er was een oude man die dadels verkocht. Hij gaf dadels aan een jongen die geen geld had.
من بعد عشرين عام تلاقاو. الولد ولى طبيب! | mən bəʿd ʿəšrīn ʿām tlāqāw. l-wəld wəlla ṭbīb! | Na twintig jaar kwamen ze elkaar tegen. De jongen was dokter geworden!""",
        ["Ik introduceerde de personen met *wāḥəd*.", "Ik gebruikte *lli* minstens drie keer.", "Ik vertelde in de goede volgorde.", "Ik bedacht een eigen einde."],
        "Navertellen is de beste oefening die er is: de inhoud krijg je cadeau, dus je hoofd is vrij voor de taal.")]),
]
toets = [
    ko(V, "حبل | touw\nموسطاش | snor\nقصة | verhaal\nسكات | stilte\nنوع | soort"),
    mk(BI, "Wat betekent «الراجل اللي عاوناه»?", ["de man die we hielpen", "de man die ons hielp", "de mannen die hielpen"], "*ʿāwənnāh*: wij hielpen hem.", x="اللي"),
    mk(VR, "Wat betekent «ما بقاش كايخدم»?", ["Hij werkt niet meer.", "Hij heeft nooit gewerkt.", "Hij werkt nog niet."], "«ما بقاش»: niet meer.", x="بقيت"),
    mk(VO, "Welke volgorde klopt bij «نعست بعد ما قريت»?", ["eerst lezen, dan slapen", "eerst slapen, dan lezen", "tegelijk"], "*Nadat ik had gelezen.*", x="بعد ما"),
    mk(OB, "Wat betekent «شي ناس»?", ["een paar mensen", "alle mensen", "één mens"], "«شي»: een of andere, een paar.", x="الناس"),
    lu(VE, "على غفلة طفا الضو وبقينا ف الضلام", "Wat gebeurde er?", ["Het licht ging uit.", "Het licht ging aan.", "De deur ging dicht."], "*ṭfa ḍ-ḍu*."),
    lu(BI, "شكون الشاب اللي لابس كاسكيطة حمرة؟", "Naar wie vraagt deze persoon?", ["de jongeman met de rode pet", "de jongeman met de rode jas", "de oude man met de rode pet"], "*kaskīṭa ḥəmra*."),
    iv(VR, "جداتي كانت ديما ___ لينا الحلوة.", "Mijn oma gaf ons altijd snoep.", ["كاتعطي", "عطات", "تعطي"], "Gewoonte: *kānət kat-*.", x="جداتي"),
    iv(VO, "تسناو هنا حتى ___ عليكم.", "Wacht hier tot ik jullie roep.", ["نعيط", "عيطت", "كانعيط"], "Moet nog gebeuren: kaal.", x="حتى"),
    vt(ZW, "Zet «بكا» (huilen) in de verleden tijd:", "bka", "ana hiya huma", "*bkīt, bkāt, bkāw*."),
    vv(VR, "Zet \"altijd rennen\" in de goede persoon:", [("ik", "كنت كانجري", "kunt kanjri"), ("zij (één vrouw)", "كانت كاتجري", "kānət katjri"), ("wij", "كنا كانجريو", "kunna kanjriw")], "*Kunt* + *ka-*."),
    od(BI, "Dit is het verhaal dat mijn opa ons vertelde.", "هادي هي القصة اللي حكا لينا جدي.", "«اللي» + gewone zin.", ["هادي هي القصة اللي جدي حكا لينا."]),
    an(VE, "تلاقينا بالصدفة ف نفس الأوطيل.", "tlāqīna b ṣ-ṣudfa f nəfs l-uṭīl.", ["{we/wij} {ontmoetten elkaar toevallig/kwamen elkaar toevallig tegen/hebben elkaar toevallig ontmoet} in hetzelfde hotel", "{we/wij} hebben elkaar toevallig in hetzelfde hotel ontmoet", "{we/wij} kwamen elkaar toevallig in hetzelfde hotel tegen"], "«نفس» + lidwoord.", x="بالصدفة"),
    na(BI, "Dat is de man die ik ken.", "{هداك/هادا} {/هو }الراجل اللي {كانعرفو/كانعرف}", "*hadāk huwa r-rājəl lli kanʿərfu*.", x="كانعرفو"),
]
les(2, 5, "H13", "Herhaling blok 13", "Bijzinnen en vertelvolgorde", ["mensen en dingen precies aanwijzen.", "een verhaal opbouwen en in volgorde vertellen.", "een verhaal navertellen en erop reageren."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 49 tot en met 52 in je flashcards.")
