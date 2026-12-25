"""Darija, jaar 2 periode 7 blok 19: L73 t/m L76 en H19.  Gebruik: py tools/darija/p7_blok19.py"""
from dlib import *
tags(da_feesten="Ramadan en feesten: wensen", da_bruiloft="De bruiloft", da_geboorte_rouw="Geboorte en rouw", da_hammam="De hammam en verkleinwoorden")
V, D, LE, VE, VR, KA, BI, VO, NO, BK, GB, AL, TO, VTT = "da-woorden", "da-gesprek", "da-lezen", "da-vertellen", "da-vroeger", "da-kaal", "da-bijzin", "da-volgorde", "da-nog", "da-bezoek", "da-gebiedend", "da-als", "da-toelaten", "da-verteltijden"
FE, BR, GR, HM = "da-feesten", "da-bruiloft", "da-geboorte-rouw", "da-hammam"

# ───────────────────────────── L73 ─────────────────────────────
wd = woorden(2, 7, "L73", """
رمضان | rəmḍān | ramadan | zelfstandig naamwoord
كانصوم | kanṣūm | ik vast | werkwoord
صايم | ṣāyəm | aan het vasten | bijvoeglijk naamwoord
السحور | s-sḥūr | de maaltijd voor zonsopgang | zelfstandig naamwoord
وقت المغرب | wəqt l-məġrib | zonsondergang, de tijd van het avondgebed | zelfstandig naamwoord
الفجر | l-fjər | de dageraad, het ochtendgebed | zelfstandig naamwoord
التراويح | t-trāwīḥ | de avondgebeden in ramadan | zelfstandig naamwoord
كانصلي | kanṣəlli | ik bid | werkwoord
الصلاة | ṣ-ṣla | het gebed | zelfstandig naamwoord
صدقة | ṣadaqa | liefdadigheid, aalmoes | zelfstandig naamwoord
العيد الصغير | l-ʿīd ṣ-ṣġīr | het suikerfeest | uitdrukking
العيد الكبير | l-ʿīd l-kbīr | het offerfeest | uitdrukking
حولي | ḥəwli | ram, schaap | zelfstandig naamwoord
كاندبح | kandbəḥ | ik slacht | werkwoord
شباكية | šəbbākiyya | honinggebak voor ramadan | zelfstandig naamwoord
سلو | səllu | zoet mengsel van meel en noten | zelfstandig naamwoord | | سفوف
عواشر مبروكة | ʿwāšər məbrūka | gezegende feestdagen | uitdrukking | In de laatste dagen voor een feest.
رمضان مبارك | rəmḍān mubārak | gezegende ramadan | uitdrukking
تقبل الله | tqəbbəl ḷḷāh | moge God het aannemen | uitdrukking | Na het bidden of vasten. | تقبل الله صيامك
الله يدخلو عليك بالصحة | ḷḷāh ydəxxlu ʿlīk b ṣ-ṣəḥḥa | moge het je gezondheid brengen | uitdrukking
عاشوراء | ʿāšūra | Asjoera (feest) | zelfstandig naamwoord | | عاشورا
المولد | l-mūlūd | geboortefeest van de profeet | zelfstandig naamwoord | | عيد المولود
طبال | ṭəbbāl | trommelaar | zelfstandig naamwoord | Hij maakt de buurt wakker voor «السحور». | نفار
العيدية | l-ʿīdiyya | feestgeld voor kinderen | zelfstandig naamwoord | | فلوس العيد
""")
gr = [
    gram("Wensen met God: ḷḷāh y-",
        vb("""الله يدخلو عليك بالصحة والعافية. | ḷḷāh ydəxxlu ʿlīk b ṣ-ṣəḥḥa u l-ʿāfya. | Moge (het feest) je gezondheid en welzijn brengen.
الله يتقبل. | ḷḷāh ytqəbbəl. | Moge God het aannemen.
الله يعاون. | ḷḷāh yʿāwən. | Moge God (je) helpen. Sterkte met je werk."""),
        tekst("Een wens is altijd: **ḷḷāh** + **kale vorm** met *y-*. Het is dezelfde vorm als na «باش»."),
        waarom("Een wens is iets wat nog moet gebeuren, dus een kaal werkwoord. Het Nederlands heeft dit bijna verloren: alleen in *leve de koning* en *God zegene je* hoor je het nog. In het Darija leeft het volop. Je kunt voor elke situatie een nieuwe maken."),
        letop("Op bijna elke «الله…»-wens kun je «آمين» (*āmīn*) antwoorden, of de wens teruggeven: «ولينا وليك» (*u līna u līk*, voor ons en voor jou).")),
    gram("Welke wens hoort bij welk moment?",
        tabel(["Moment", "Wens", "Antwoord"], [
            ["begin ramadan", "رمضان مبارك|rəmḍān mubārak", "الله يبارك فيك|ḷḷāh ybārək fīk"], ["vlak voor een feest", "عواشر مبروكة|ʿwāšər məbrūka", "علينا وعليك|ʿlīna u ʿlīk"], ["op het feest", "عيد مبارك سعيد|ʿīd mubārak saʿīd", "الله يبارك فيك|ḷḷāh ybārək fīk"], ["na het gebed", "تقبل الله|tqəbbəl ḷḷāh", "منا ومنك|mənna u mənnək"]], [1, 2]),
        waarom("In het Nederlands red je je met *gefeliciteerd* en *fijne dagen*. In het Darija heeft elk moment zijn eigen formule, en de ander wacht erop. Zeg je de goede op het goede moment, dan hoor je erbij, ook als je zelf niet vast of bidt.")),
    gram("Vertellen over een feest: gewoontes van nu",
        vb("""ف رمضان، كانفطرو مع المغرب بالتمر والحريرة. | f rəmḍān, kanfəṭru mʿa l-məġrib b t-tmər u l-ḥrīra. | In ramadan breken we bij zonsondergang het vasten met dadels en soep.
نهار العيد، كلشي كايلبس الجديد. | nhār l-ʿīd, kulši kayləbs j-jdīd. | Op de feestdag draagt iedereen nieuwe kleren."""),
        waarom("«كانفطر» ken je als *ontbijten*. In ramadan is het de **avond**maaltijd. Logisch: *fṭər* betekent *het vasten breken*, en dat doe je op een gewone dag 's ochtends. Het Engelse *breakfast* zit precies zo in elkaar.")),
    gram("Gesprek: de eerste dag van ramadan",
        vb("""رمضان مبارك أ خالتي! | rəmḍān mubārak a xālti! | Gezegende ramadan, tante!
الله يبارك فيك أ ولدي. الله يدخلو عليك بالصحة. | ḷḷāh ybārək fīk a wəldi. ḷḷāh ydəxxlu ʿlīk b ṣ-ṣəḥḥa. | Dank je, jongen. Moge hij je gezondheid brengen.
كي دايرة مع الصيام؟ | ki dāyra mʿa ṣ-ṣyām? | Hoe gaat het met het vasten?
الحمد لله. غير القهوة اللي توحشتها! | l-ḥəmdu li-llāh. ġīr l-qəhwa lli twəḥḥəštha! | Goed. Alleen mijn koffie mis ik!
شنو غادي تفطرو اليوم؟ | šnu ġādi tfəṭru l-yūm? | Wat eten jullie vanavond?
الحريرة، الشباكية والبيض. أجي فطر معانا! | l-ḥrīra, š-šəbbākiyya u l-bīḍ. aji fṭər mʿāna! | Harira, chebakia en eieren. Kom bij ons eten!
الله يخلف. نجيب معايا التمر. | ḷḷāh yxləf. njīb mʿāya t-tmər. | Dank u wel. Ik neem dadels mee."""),
        letop("Niet zeker of iemand vast? Vraag het gewoon: «واش صايم؟». Eten of drinken in het openbaar doe je overdag uit beleefdheid niet.")),
]
oef = [
    ("Woorden herkennen", [
        ko(FE, "رمضان | ramadan\nصايم | aan het vasten\nحولي | ram, schaap\nصدقة | liefdadigheid\nكانصلي | ik bid"),
        ko(FE, "العيد الصغير | het suikerfeest\nالعيد الكبير | het offerfeest\nالسحور | de maaltijd voor zonsopgang\nالفجر | de dageraad\nالعيدية | feestgeld voor kinderen"),
        lu(FE, "عواشر مبروكة", "Wanneer hoor je dit?", ["in de dagen voor een feest", "bij een geboorte", "na het eten"], "*Gezegende feestdagen.*"),
        mk(FE, "Wat eet je vaak bij de harira in ramadan?", ["شباكية", "حولي", "طبال"], "Honinggebak.", x="شباكية"),
    ]),
    ("Wensen", [
        mk(FE, "Iemand komt terug van het gebed. Wat zeg je?", ["تقبل الله", "عواشر مبروكة", "بالصحة"], "*Moge God het aannemen.*", x="تقبل الله"),
        mk(FE, "Welke vorm staat er na «الله» in een wens?", ["de kale vorm met *y-*", "de verleden tijd", "*ka-*"], "*ḷḷāh yʿāwən*."),
        iv(FE, "الله ___ عليك هاد الشهر بالصحة.", "Moge deze maand je gezondheid brengen.", ["يدخل", "دخل", "كايدخل"], "Wens: kale vorm.", x="الله يدخلو عليك بالصحة"),
        iv(FE, "ما نقدرش نشرب، راني ___.", "Ik kan niet drinken, ik ben aan het vasten. (een man)", ["صايم", "صايمة", "كانصوم"], "Toestand: deelwoord.", x="صايم"),
        mk(FE, "Wat betekent «غادي نفطرو مع المغرب»?", ["We breken het vasten bij zonsondergang.", "We ontbijten in Marokko.", "We ontbijten vroeg in de ochtend."], "In ramadan is «الفطور» 's avonds.", x="وقت المغرب"),
        lu(FE, "الدراري فرحو بالعيدية", "Waarmee waren de kinderen blij?", ["het feestgeld", "de nieuwe kleren", "het gebak"], "*l-ʿīdiyya*."),
    ]),
    ("Zinnen bouwen", [
        od(FE, "Op de feestdag bezoeken we eerst de grootouders.", "نهار العيد كانزورو جدي وجداتي اللولين.", "«اللولين»: als eersten."),
        od(FE, "Ze slachtten het schaap na het gebed.", "دبحو الحولي من بعد الصلاة.", "«من بعد» + naamwoord.", ["من بعد الصلاة دبحو الحولي."]),
        lu(FE, "الطبال كايدوز مع التلاتة د الليل", "Wanneer komt de trommelaar langs?", ["om drie uur 's nachts", "om drie uur 's middags", "bij zonsondergang"], "*mʿa t-tlāta d l-līl*."),
    ]),
    ("Vertalen", [
        an(FE, "ولدي صام نهار كامل أول مرة.", "wəldi ṣām nhār kāməl ʾuwwəl mərra.", ["mijn zoon {vastte voor het eerst een hele dag/heeft voor het eerst een hele dag gevast/vastte voor de eerste keer een hele dag/heeft voor de eerste keer een hele dag gevast}"], "«صام»: hij vastte.", x="كانصوم"),
        an(FE, "كانعطيو الصدقة للناس الفقراء قبل العيد.", "kanʿṭīw ṣ-ṣadaqa l-n-nās l-fuqara qbəl l-ʿīd.", ["{we/wij} geven {voor het feest /}{aalmoezen/geld/liefdadigheid/een aalmoes} aan {arme mensen/de arme mensen/de armen/armen}{/ voor het feest}"], "«الفقراء»: meervoud van «فقير».", x="صدقة"),
        na(FE, "Gezegende ramadan!", "رمضان {مبارك/كريم/مبارك سعيد}", "*rəmḍān mubārak*.", x="رمضان مبارك"),
        na(FE, "Ben je aan het vasten? (tegen een man)", "{واش /}{نتا /}{صايم/كاتصوم}", "*wāš ṣāyəm?*", x="صايم"),
        na(FE, "Wij bidden samen.", "{/حنا }كانصليو {مجموعين/مع بعضياتنا}", "*kanṣəlliw məjmūʿīn*.", x="كانصلي"),
    ]),
    ("Zelf spreken", [spreek(FE, "Vertel hardop hoe een feest bij jou thuis verloopt, van de voorbereiding tot de avond: ramadan, het suikerfeest, het offerfeest of een feest uit je eigen familie. Voeg vier passende wensen toe.",
        """قبل العيد بسيمانة، كانقيو الدار ونطيبو الحلوة. | qbəl l-ʿīd b-sīmāna, kannəqqīw d-dār u nṭəyybu l-ḥəlwa. | Een week voor het feest maken we het huis schoon en bakken we koekjes.
الصباح كانلبسو الجديد وكانقولو: عيد مبارك سعيد! | ṣ-ṣbāḥ kanləbsu j-jdīd u kanqūlu: ʿīd mubārak saʿīd! | 's Ochtends trekken we nieuwe kleren aan en zeggen we: gezegend feest!""",
        ["Ik vertelde in volgorde.", "Ik gebruikte het heden voor gewoontes.", "Ik gebruikte vier wensen op het goede moment.", "Ik noemde typisch eten en kleding."],
        "Stuur bij het volgende feest een ingesproken wens naar een Marokkaanse vriend. Je maakt iemands dag goed.")]),
]
toets = [
    ko(FE, "التراويح | de avondgebeden in ramadan\nالصلاة | het gebed\nعاشوراء | Asjoera (feest)\nكاندبح | ik slacht\nالمولد | geboortefeest van de profeet"),
    mk(FE, "Wat antwoord je op «رمضان مبارك»?", ["الله يبارك فيك", "بصحتك", "ماشي مشكل"], "Dezelfde als bij *mabrūk*.", x="رمضان مبارك"),
    mk(FE, "Bij welk feest hoort een «حولي»?", ["العيد الكبير", "العيد الصغير", "عاشوراء"], "Het offerfeest.", x="العيد الكبير"),
    mk(FE, "Je ziet iemand hard werken. Wat zeg je?", ["الله يعاون", "الله يتقبل", "عواشر مبروكة"], "*Moge God helpen.*"),
    mk(FE, "Wat is «السحور»?", ["de maaltijd voor zonsopgang", "de maaltijd na zonsondergang", "het avondgebed"], "Vlak voor de «الفجر».", x="السحور"),
    lu(FE, "غدا العيد إن شاء الله، القمرة بانت", "Wat hoor je?", ["Morgen is het feest, de maan is gezien.", "Het feest is overmorgen.", "Het feest was gisteren."], "*l-gəmra bānət*: de maan is verschenen."),
    lu(FE, "عمرني ما صمت، ولكن كانفطر معاهم", "Wat doet deze persoon?", ["niet vasten, wel samen eten", "elke dag vasten", "vasten maar alleen eten"], "*ʿəmmərni ma ṣəmt*."),
    iv(FE, "المسلمين كايصومو من ___ حتى للمغرب.", "Moslims vasten van de dageraad tot zonsondergang.", ["الفجر", "العيد", "السحور"], "De dageraad.", x="الفجر"),
    iv(FE, "الله ___ صيامك.", "Moge God je vasten aannemen.", ["يتقبل", "تقبلات", "كايتقبل"], "Wens: *y-*.", x="تقبل الله"),
    od(FE, "In ramadan slapen de mensen laat.", "ف رمضان الناس كاينعسو معطلين.", "«معطلين»: laat.", ["الناس ف رمضان كاينعسو معطلين.", "الناس كاينعسو معطلين ف رمضان."]),
    an(FE, "جداتي كاتوجد السلو قبل رمضان.", "jəddāti katwəjjəd s-səllu qbəl rəmḍān.", ["mijn {oma/grootmoeder} {maakt/bereidt} {voor ramadan /}{sellou/sellu/de sellou}{/ voor}{/ ramadan}", "mijn {oma/grootmoeder} maakt sellou klaar voor de ramadan", "mijn {oma/grootmoeder} maakt voor de ramadan sellou"], "«سلو»: meel, noten en honing.", x="سلو"),
    na(FE, "Ik bid elke dag.", "{/أنا }كانصلي كل نهار", "*kanṣəlli kul nhār*.", x="كانصلي"),
    na(FE, "Kom bij ons eten! (het vasten breken, tegen een man)", "{أجي/اجي} {فطر/تفطر} {معانا/عندنا}", "*aji fṭər mʿāna!*", x="كانفطر"),
]
les(2, 7, "L73", "Ramadan en feesten", "Wensen en gewoontes rond de feestdagen", ["op elk feest de goede wens gebruiken.", "zelf wensen maken met *ḷḷāh y-*.", "vertellen hoe een feest verloopt."], wd, gr, oef, toets)

# ───────────────────────────── L74 ─────────────────────────────
wd = woorden(2, 7, "L74", """
عريس | ʿrīs | bruidegom | zelfstandig naamwoord | | العريس
خطوبة | xuṭūba | verloving | zelfstandig naamwoord | | خطبة
صداق | ṣdāq | bruidsschat | zelfstandig naamwoord
كتب الكتاب | ktəb l-ktāb | hij sloot het huwelijk (officieel) | uitdrukking
العدول | l-ʿdūl | de notarissen voor het huwelijk | zelfstandig naamwoord (meervoud)
الحنة | l-ḥənna | de henna | zelfstandig naamwoord
نقاشة | nəqqāša | vrouw die henna aanbrengt | zelfstandig naamwoord
ليلة الحنة | līlət l-ḥənna | de henna-avond | uitdrukking
نگافة | nəggāfa | kleedster van de bruid | zelfstandig naamwoord | | نكافة
عمارية | ʿəmmāriyya | draagstoel voor de bruid | zelfstandig naamwoord
تكشيطة | təkšīṭa | feestjurk van twee lagen | zelfstandig naamwoord
مجوهرات | mujawharāt | sieraden | zelfstandig naamwoord (meervoud)
دهب | dhəb | goud | zelfstandig naamwoord | | ذهب
كانزغرت | kanzġrət | ik maak trilgeluiden van vreugde | werkwoord | Dat hoge *youyou* van de vrouwen. | كانزغرد
زغاريت | zġārīt | vreugdekreten | zelfstandig naamwoord (meervoud)
أوركيسطر | urkisṭər | bruiloftsorkest | zelfstandig naamwoord
كانشطح | kanšṭəḥ | ik dans | werkwoord
معروض | məʿrūḍ | uitgenodigd, gast | bijvoeglijk naamwoord
لقاعة | l-qāʿa | de feestzaal | zelfstandig naamwoord | | القاعة
تصدق | tṣəddəq | het pakte uit, het bleek | werkwoord
شهود | šhūd | getuigen | zelfstandig naamwoord (meervoud)
شهر العسل | šhər l-ʿsəl | huwelijksreis, wittebroodsweken | uitdrukking
بالرفاه والبنين | b r-rafāh u l-banīn | veel geluk en kinderen | uitdrukking | Wens voor een bruidspaar.
الله يكمل بالخير | ḷḷāh ykəmməl b l-xīr | moge God het goed laten aflopen | uitdrukking | Bij een verloving.
""")
gr = [
    gram("Lange zinnen met lli",
        vb("""الصبية اللي لابسة التكشيطة الخضرا هي خت العروسة. | ṣ-ṣbiyya lli lābsa t-təkšīṭa l-xəḍra hiya xt l-ʿrūsa. | Het meisje dat de groene takchita draagt, is de zus van de bruid.
القاعة اللي كنا فيها العام اللي فات كانت كبر. | l-qāʿa lli kunna fīha l-ʿām lli fāt kānət kbər. | De zaal waar we vorig jaar waren, was groter."""),
        tekst("Bij een lange beschrijving raakt de luisteraar het begin kwijt. Zet daarom na de bijzin een klein **hij/zij** neer: *huwa, hiya, huma*. Dat is een bordje: *hier gaat de hoofdzin verder*."),
        waarom("Je bouwt een zin in drie stukken: **wie** (*ṣ-ṣbiyya*), **welke** (*lli lābsa…*), **wat is ermee** (*hiya xt l-ʿrūsa*). In het Nederlands doet de komma dat werk, in het Darija doet «هي» het.")),
    gram("Iets zonder lidwoord: geen lli",
        tabel(["Bekend: met lli", "Onbekend: zonder lli"], [
            ["المرا اللي كاتزغرت|l-mra lli katzġrət", "واحد المرا كاتزغرت|wāḥəd l-mra katzġrət"], ["الأغنية اللي كانعرفها|l-uġniya lli kanʿrəfha", "شي أغنية كانعرفها|ši uġniya kanʿrəfha"], ["العرس اللي حضرت ليه|l-ʿərs lli ḥḍərt lih", "شي عرس ما كملش|ši ʿərs ma kməlš"]], [0, 1]),
        waarom("«اللي» wijst iets aan wat we al kennen. Iets onbekends kun je niet aanwijzen, dus daar valt «اللي» weg. Het Nederlands zegt in beide gevallen *die*, maar het Darija luistert naar het lidwoord.")),
    gram("Wat zeg je op een bruiloft?",
        tabel(["Tegen wie?", "Darija", "Nederlands"], [
            ["bruidspaar", "مبروك عليكم|məbrūk ʿlīkum", "gefeliciteerd"], ["bij de verloving", "الله يكمل بالخير|ḷḷāh ykəmməl b l-xīr", "moge het goed aflopen"], ["de ouders", "الله يجعلها دار د الخير|ḷḷāh yjʿəlha dār d l-xīr", "moge het een gezegend huis worden"], ["een ongetrouwde", "عقبى ليك|ʿuqba līk", "nu jij nog!"]], [1]),
        waarom("«عقبى ليك» hoor je als vrijgezel op elke bruiloft, van elke tante. Het is hartelijk bedoeld. Antwoord lachend: «إن شاء الله».")),
    gram("Een verslag: de bruiloft van Salma",
        vb("""البارح حضرنا لعرس سلمى، اللي كانت كاتقرا معايا. | l-bārəḥ ḥḍərna l-ʿərs Səlma, lli kānət katqra mʿāya. | Gisteren waren we op de bruiloft van Salma, die bij mij in de klas zat.
العروسة بدلات سبعة د اللبسات! | l-ʿrūsa bəddlat səbʿa d l-ləbsāt! | De bruid wisselde zeven keer van kleding!
ملي دخلات فوق العمارية، بداو العيالات يزغرتو. | məlli dəxlat fūq l-ʿəmmāriyya, bdāw l-ʿyālāt yzəġrtu. | Toen ze op de draagstoel binnenkwam, begonnen de vrouwen te joelen.
العشا ما جا حتى للجوج د الليل! | l-ʿša ma ja ḥtta l-j-jūj d l-līl! | Het eten kwam pas om twee uur 's nachts!
شطحنا حتى الصباح مع الأوركيسطر. | šṭəḥna ḥtta ṣ-ṣbāḥ mʿa l-urkisṭər. | We dansten tot de ochtend met het orkest.
وعمتي قالت ليا، كيفما العادة: عقبى ليك! | u ʿəmmti qālət liya, kīfma l-ʿāda: ʿuqba līk! | En mijn tante zei zoals altijd tegen me: nu jij nog!"""),
        letop("«ما جا حتى…» is *kwam pas om…*: *het kwam niet tot…* Handig bij alles wat laat is, en dat is op een bruiloft nogal wat.")),
]
oef = [
    ("Woorden herkennen", [
        ko(BR, "عريس | bruidegom\nخطوبة | verloving\nصداق | bruidsschat\nالحنة | de henna\nدهب | goud"),
        ko(BR, "تكشيطة | feestjurk van twee lagen\nعمارية | draagstoel voor de bruid\nنگافة | kleedster van de bruid\nزغاريت | vreugdekreten\nمعروض | uitgenodigd"),
        lu(BR, "عقبى ليك!", "Tegen wie zeg je dit?", ["tegen een ongetrouwde", "tegen de bruid", "tegen de kok"], "*Nu jij nog!*"),
        mk(BR, "Waarmee wordt de bruid de zaal in gedragen?", ["العمارية", "التكشيطة", "الحنة"], "Een draagstoel.", x="عمارية"),
    ]),
    ("Met of zonder lli", [
        iv(BI, "الراجل اللي كايشطح مع مي ___ عمي.", "De man die met mijn moeder danst, is mijn oom.", ["هو", "هي", "اللي"], "Het bordje: man.", x="كانشطح"),
        iv(BI, "البنات اللي لابسين القفطان ___ خوات العريس.", "De meisjes die een kaftan dragen, zijn de zussen van de bruidegom.", ["هوما", "هي", "هو"], "Groep: *huma*.", x="قفطان"),
        mk(BI, "Welke zin is goed?", ["سمعت واحد المرا كاتزغرت", "سمعت واحد المرا اللي زغرت هي", "سمعت مرا اللي كاتزغرت هي"], "Onbekend: zonder «اللي».", x="كانزغرت"),
        mk(BI, "Wat betekent «القاعة اللي درنا فيها العرس»?", ["de zaal waar we de bruiloft hielden", "de zaal die de bruiloft hield", "we hielden een bruiloft in een zaal"], "«فيها» wijst terug.", x="لقاعة"),
        od(BI, "De vrouw die de henna deed, is mijn buurvrouw.", "المرا اللي دارت الحنة هي جارتي.", "Wie – welke – wat."),
        lu(BR, "العروسة ما خرجات حتى للحداش", "Wanneer kwam de bruid tevoorschijn?", ["pas om elf uur", "voor elf uur", "om één uur"], "«ما … حتى»: pas."),
    ]),
    ("Over de bruiloft", [
        od(BR, "Ze trouwden zonder feest te geven.", "تزوجو بلا ما يديرو الحفلة.", "«بلا ما» + kaal."),
        iv(BR, "العريس عطاها الدهب ف ___.", "De bruidegom gaf haar het goud bij de verloving.", ["الخطوبة", "العدول", "الشهود"], "De verloving.", x="خطوبة"),
        lu(BR, "كانو معروضين ميتين د الناس", "Hoeveel gasten waren er?", ["200", "100", "2000"], "*mītayn*."),
    ]),
    ("Vertalen", [
        an(BR, "الناس اللي جاو من هولندا نعسو عندنا.", "n-nās lli jāw mən hulanda nəʿsu ʿəndna.", ["de mensen die uit Nederland {kwamen/zijn gekomen/waren gekomen}{,/} {sliepen/hebben geslapen/logeerden} bij ons{/ geslapen}"], "Bijzin met «اللي».", x="الناس"),
        an(BR, "ما شبعناش من الشطيح!", "ma šbəʿnāš mən š-šṭīḥ!", ["{we/wij} {konden niet genoeg krijgen van/kregen niet genoeg van/kregen geen genoeg van/hadden nog niet genoeg van} het dansen"], "«الشطيح»: het dansen, van «شطح».", x="كانشطح"),
        na(BR, "Gefeliciteerd! (tegen het bruidspaar)", "{مبروك/مبروك عليكم/ألف مبروك}", "*məbrūk ʿlīkum*.", x="مبروك"),
        na(BR, "Wij dansten tot de ochtend.", "{/حنا }شطحنا حتى {ل/}{الصباح/لصباح}", "*šṭəḥna ḥtta ṣ-ṣbāḥ*.", x="كانشطح"),
        na(BI, "Waar is de jurk die ik wil dragen?", "فين {/هي }{الكسوة/التكشيطة/اللبسة} اللي بغيت نلبس{ها/}", "*fīn l-kəswa lli bġīt nləbsha?*", x="كسوة"),
    ]),
    ("Zelf spreken", [spreek(BR, "Vertel hardop over een bruiloft waar je was: wie er trouwden, de kleding, het eten, de muziek, iets grappigs en wat je tante zei. Gebruik minstens zes bijzinnen met *lli*.",
        """العرس اللي حضرت ليه كان ف مراكش. كانو فيه تلاتمية د الناس! | l-ʿərs lli ḥḍərt lih kān f Mərrākəš. kānu fīh tlātmyyat d n-nās! | De bruiloft waar ik was, was in Marrakech. Er waren driehonderd mensen!
الحوت اللي جابو كان كبير بزاف، والراجل اللي هازو طاح! | l-ḥūt lli jābu kān kbīr bəzzāf, u r-rājəl lli hāzzu ṭāḥ! | De vis die ze brachten was enorm, en de man die hem droeg viel!""",
        ["Ik gebruikte minstens zes keer *lli*.", "Na een lange bijzin zette ik *huwa, hiya* of *huma*.", "Ik beschreef kleding, eten en muziek.", "Ik gebruikte een wens."],
        "Kijk bruiloftsbeelden terug zonder geluid en geef zelf commentaar in het Darija.")]),
]
toets = [
    ko(BR, "شهود | getuigen\nأوركيسطر | bruiloftsorkest\nمجوهرات | sieraden\nنقاشة | vrouw die henna aanbrengt\nشهر العسل | huwelijksreis"),
    mk(BI, "Waarom zet je «هي» na een lange bijzin?", ["om te laten horen waar de hoofdzin verdergaat", "omdat het een vraag is", "omdat het verleden tijd is"], "Een bordje."),
    mk(BI, "Wanneer laat je «اللي» weg?", ["als het woord onbekend is", "als het een vrouw is", "in de verleden tijd"], "«واحد المرا كاتزغرت».", x="اللي"),
    mk(BR, "Wat zeg je bij een verloving?", ["الله يكمل بالخير", "تقبل الله", "الله يعاون"], "*Moge het goed aflopen.*", x="الله يكمل بالخير"),
    mk(BR, "Wat doen vrouwen op een bruiloft als de bruid binnenkomt?", ["كايزغرتو", "كايبكيو", "كايصليو"], "Joelen.", x="كانزغرت"),
    lu(BR, "ليلة الحنة غادي تكون نهار الخميس", "Wat is er donderdag?", ["de henna-avond", "de bruiloft", "de verloving"], "*līlət l-ḥənna*."),
    lu(BI, "الراجل اللي واقف حدا الباب هو با د العروسة", "Wie staat er bij de deur?", ["de vader van de bruid", "de vader van de bruidegom", "de bruidegom"], "*bba d l-ʿrūsa*."),
    iv(BR, "الأوركيسطر ما بدا ___ للعشرة.", "Het orkest begon pas om tien uur.", ["حتى", "غير", "بلا"], "«ما … حتى»: pas.", x="أوركيسطر"),
    iv(BI, "شفت شي مجوهرات ___ بزاف.", "Ik zag sieraden die me erg bevielen.", ["عجبوني", "اللي عجبوني", "هوما عجبني"], "Onbekend: zonder «اللي».", x="مجوهرات"),
    od(BR, "De zaal waar ze de bruiloft hielden, was erg duur.", "القاعة اللي دارو فيها العرس كانت غالية بزاف.", "«اللي … فيها»."),
    an(BR, "العريس نسا الخاتم ف الدار!", "l-ʿrīs nsa l-xātəm f d-dār!", ["de bruidegom {is/heeft/was} de ring thuis vergeten", "de bruidegom {vergat de ring thuis/liet de ring thuis liggen}"], "«عريس»: bruidegom.", x="عريس"),
    na(BR, "Ik ben uitgenodigd voor een bruiloft. (een man)", "{/أنا }معروض {ل/ل /ف }{عرس/واحد العرس/شي عرس}", "*āna məʿrūḍ l-ʿərs*.", x="معروض"),
    na(BI, "de man die naast de bruid zit", "الراجل اللي گالس حدا العروسة", "*r-rājəl lli gāləs ḥda l-ʿrūsa*.", x="گالس"),
]
les(2, 7, "L74", "De bruiloft", "Een groot feest beschrijven", ["een bruiloft beschrijven van begin tot eind.", "lange zinnen bouwen met *lli*.", "de goede wensen zeggen bij verloving en huwelijk."], wd, gr, oef, toets)

# ───────────────────────────── L75 ─────────────────────────────
wd = woorden(2, 7, "L75", """
حاملة | ḥāmla | zwanger | bijvoeglijk naamwoord | | بالكرش
ولدات | wəldat | ze is bevallen | werkwoord | | ولدت
تزاد عندهم | tzād ʿəndhum | er is bij hen geboren | uitdrukking
بيبي | bibi | baby | zelfstandig naamwoord | | تربية
السبوع | s-sbūʿ | het geboortefeest op de zevende dag | zelfstandig naamwoord
سماو | səmmāw | ze noemden | werkwoord
توام | twām | tweeling | zelfstandig naamwoord | | توأم
مبروك ما زاد عندكم | məbrūk ma zād ʿəndkum | gefeliciteerd met de geboorte | uitdrukking
الله يصلحو | ḷḷāh yṣəlḥu | moge hij goed opgroeien | uitdrukking | Voor een meisje: «الله يصلحها».
مات | māt | hij stierf | werkwoord
توفى | twəffa | hij is overleden | werkwoord | Netter dan «مات».
الموت | l-mūt | de dood | zelfstandig naamwoord
جنازة | gnāza | begrafenis | zelfstandig naamwoord | | گنازة
قبر | qbər | graf | zelfstandig naamwoord
مقبرة | məqbara | begraafplaats | zelfstandig naamwoord | | روضة
العزا | l-ʿza | het condoleancebezoek | zelfstandig naamwoord
البركة ف راسك | l-baraka f rāsək | gecondoleerd | uitdrukking
الله يرحمو | ḷḷāh yrəḥmu | moge God hem genadig zijn | uitdrukking | Over een vrouw: «الله يرحمها».
مرحوم | mərḥūm | wijlen, overleden | bijvoeglijk naamwoord
صبر | ṣbər | geduld, kracht | zelfstandig naamwoord
""")
gr = [
    gram("Een kind is geboren",
        vb("""ختي ولدات بنت البارح. | xti wəldat bənt l-bārəḥ. | Mijn zus is gisteren bevallen van een meisje.
تزاد عندهم ولد وسماوه آدم. | tzād ʿəndhum wəld u səmmāwəh ʾĀdam. | Ze hebben een zoon gekregen en noemden hem Adam.
مبروك ما زاد عندكم! الله يصلحو. | məbrūk ma zād ʿəndkum! ḷḷāh yṣəlḥu. | Gefeliciteerd met de geboorte! Moge hij goed opgroeien."""),
        tekst("Op de **zevende dag** is «السبوع»: het kind krijgt officieel zijn naam, er wordt geslacht en de familie komt eten."),
        waarom("«ما زاد عندكم» is *wat er bij jullie bij is gekomen*. Bijna elke formule noemt het kind indirect. Men kijkt uit met te veel bewondering in één keer; zeg daarom bij een baby altijd «تبارك الله» erbij, dan is je compliment veilig.")),
    gram("Iemand is overleden",
        vb("""با ديالو توفى، الله يرحمو. | bba dyālu twəffa, ḷḷāh yrəḥmu. | Zijn vader is overleden, moge God hem genadig zijn.
البركة ف راسك. — ما مشا معاك باس. | l-baraka f rāsək. — ma mša mʿāk bās. | Gecondoleerd. — Moge jou geen kwaad treffen."""),
        tabel(["Situatie", "Darija", "Nederlands"], [
            ["condoleren", "البركة ف راسك|l-baraka f rāsək", "gecondoleerd"], ["antwoord", "ما مشا معاك باس|ma mša mʿāk bās", "dank je"], ["over een dode", "الله يرحمو، يرحمها|ḷḷāh yrəḥmu, yrəḥmha", "hij/zij ruste in vrede"], ["troosten", "الله يصبركم|ḷḷāh yṣəbbərkum", "moge God jullie kracht geven"]], [1]),
        waarom("In verdriet zijn eigen woorden moeilijk, voor jou en voor de ander. Een vaste formule is dan geen koude gewoonte maar een **leuning**: je hoeft niets te bedenken en de ander weet precies wat je bedoelt."),
        letop("Noem je iemand die overleden is, zeg dan **elke keer** «الله يرحمو» of «الله يرحمها» erachteraan. Vergeet je het, dan valt dat op.")),
    gram("Formules begrijpen: hem, haar of hen",
        tabel(["Over wie?", "Moge God … genadig zijn", "Moge God … genezen"], [
            ["hem", "الله يرحمو|ḷḷāh yrəḥmu", "الله يشافيه|ḷḷāh yšāfīh"], ["haar", "الله يرحمها|ḷḷāh yrəḥmha", "الله يشافيها|ḷḷāh yšāfīha"], ["hen", "الله يرحمهم|ḷḷāh yrəḥmhum", "الله يشافيهم|ḷḷāh yšāfīhum"]], [1, 2]),
        waarom("Het zijn vaste formules, maar geen versteende: de uitgang past zich aan, precies zoals bij «شفتو, شفتها, شفتهم». Zo kun je met drie formules negen dingen zeggen.")),
    gram("Gesprek: twee berichten op één dag",
        vb("""سمعتي؟ فاطمة ولدات توام! | sməʿti? Faṭima wəldat twām! | Heb je het gehoord? Fatima heeft een tweeling gekregen!
تبارك الله! وكي دايرة هي؟ | tbārk ḷḷāh! u ki dāyra hiya? | Wat mooi! En hoe is het met haar?
بخير الحمد لله. السبوع نهار الجمعة، وراك معروضة. | b-xīr l-ḥəmdu li-llāh. s-sbūʿ nhār j-jəmʿa, u rāk məʿrūḍa. | Goed, gelukkig. Het geboortefeest is vrijdag en je bent uitgenodigd.
إن شاء الله. ولكن عندي حتى خبار خايب. عمي حمد توفى. | in šāʾ ḷḷāh. walākin ʿəndi ḥtta xbār xāyb. ʿəmmi Ḥməd twəffa. | Graag. Maar ik heb ook slecht nieuws. Oom Ahmed is overleden.
لا حول ولا قوة إلا بالله! البركة ف راسك. الله يرحمو. | la ḥawla wa la quwwata illa bi-llāh! l-baraka f rāsək. ḷḷāh yrəḥmu. | Ach, wat erg! Gecondoleerd. Moge God hem genadig zijn.
آمين. ما مشا معاك باس. هاكدا هي الدنيا. | āmīn. ma mša mʿāk bās. hākda hiya d-dənya. | Amen. Dank je. Zo is het leven."""),
        letop("«لا حول ولا قوة إلا بالله» (*er is geen macht dan bij God*) is de uitroep bij slecht nieuws. Je hoeft hem alleen te herkennen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(GR, "حاملة | zwanger\nبيبي | baby\nتوام | tweeling\nالسبوع | het geboortefeest op de zevende dag\nولدات | ze is bevallen"),
        ko(GR, "توفى | hij is overleden\nجنازة | begrafenis\nقبر | graf\nالعزا | het condoleancebezoek\nصبر | geduld, kracht"),
        lu(GR, "البركة ف راسك", "Bij welke gelegenheid hoor je dit?", ["bij een sterfgeval", "bij een geboorte", "bij een bruiloft"], "*Gecondoleerd.*"),
        mk(GR, "Een vriend kreeg een dochter. Wat zeg je?", ["مبروك ما زاد عندكم", "البركة ف راسك", "الله يرحمها"], "Gefeliciteerd met de geboorte.", x="مبروك ما زاد عندكم"),
    ]),
    ("De goede formule", [
        iv(GR, "جداتي، الله ___، كانت كاتطيب مزيان.", "Mijn oma, moge God haar genadig zijn, kookte goed.", ["يرحمها", "يرحمو", "يرحمهم"], "Haar: *-ha*.", x="الله يرحمو"),
        iv(GR, "بنتك زوينة، تبارك الله! الله ___.", "Je dochter is prachtig! Moge ze goed opgroeien.", ["يصلحها", "يصلحو", "يرحمها"], "Een meisje: *-ha*.", x="الله يصلحو"),
        mk(GR, "Wat antwoord je op «البركة ف راسك»?", ["ما مشا معاك باس", "الله يبارك فيك", "بصحتك"], "*Moge jou geen kwaad treffen.*", x="البركة ف راسك"),
        mk(GR, "Waarom zeg je «تبارك الله» bij een baby?", ["zodat je compliment veilig is", "omdat het kind ziek is", "omdat het feest voorbij is"], "Bewondering zonder het boze oog.", x="تبارك الله"),
        mk(GR, "Welk woord is netter dan «مات»?", ["توفى", "ولدات", "مرحوم"], "*Hij is overleden.*", x="توفى"),
        lu(GR, "سماوها إيمان على جداتها", "Naar wie is het meisje genoemd?", ["naar haar oma", "naar haar tante", "naar haar moeder"], "*ʿla jəddātha*."),
    ]),
    ("Zinnen bouwen", [
        od(GR, "Ze is zeven maanden zwanger.", "هي حاملة ف الشهر السابع.", "*In de zevende maand.*", ["هي ف الشهر السابع حاملة."]),
        od(GR, "Na de begrafenis gingen we naar hun huis.", "من بعد الجنازة مشينا لدارهم.", "Condoleren doe je thuis.", ["مشينا لدارهم من بعد الجنازة."]),
        lu(GR, "ما قدرتش نمشي للجنازة حيت كنت ف هولندا", "Waarom was deze persoon niet op de begrafenis?", ["Hij was in Nederland.", "Hij was ziek.", "Hij wist het niet."], "*ḥīt kunt f hulanda*."),
    ]),
    ("Vertalen", [
        an(GR, "الله يصبركم، المرحوم كان راجل مزيان.", "ḷḷāh yṣəbbərkum, l-mərḥūm kān rājəl məzyān.", ["{moge God jullie kracht geven/God geve jullie kracht/sterkte}{,/} {de overledene/hij} was een {goede/goed} {man/mens}", "{moge God jullie kracht geven/God geve jullie kracht/veel sterkte}{,/} {de overledene/hij} was een {goede/goed} {man/mens}"], "«المرحوم»: de overledene.", x="مرحوم"),
        an(GR, "تزادت ف الليل اللي تزوجات فيه خالتها.", "tzādət f l-līl lli tzəwwjat fīh xālətha.", ["{ze/zij} {is geboren/werd geboren} {in/op} de nacht {dat/waarin/waarop} haar tante trouwde", "{ze/zij} {is geboren/werd geboren} {in/op} de avond {dat/waarin/waarop} haar tante trouwde"], "Bijzin met «فيه».", x="تزاد عندهم"),
        na(GR, "Mijn zus is bevallen.", "ختي {ولدات/ولدت}", "*xti wəldat*.", x="ولدات"),
        na(GR, "Gecondoleerd. (tegen een man)", "البركة ف راسك", "*l-baraka f rāsək*.", x="البركة ف راسك"),
        na(GR, "Zijn opa is overleden.", "{جدو/جداه/باه الكبير} {توفى/مات}", "*jəddu twəffa*.", x="توفى"),
    ]),
    ("Zelf spreken", [spreek(GR, "Speel hardop twee telefoongesprekken: in het eerste feliciteer je iemand met een baby en stel je vier vragen, in het tweede condoleer je iemand en vertel je iets moois over de overledene.",
        """مبروك ما زاد عندكم! شنو سميتوه؟ وكي دايرة مو؟ | məbrūk ma zād ʿəndkum! šnu səmmītūh? u ki dāyra mmu? | Gefeliciteerd met de geboorte! Hoe hebben jullie hem genoemd? En hoe is het met zijn moeder?
البركة ف راسك. الله يرحمها، كانت حنينة معانا ملي كنا صغار. | l-baraka f rāsək. ḷḷāh yrəḥmha, kānət ḥnīna mʿāna məlli kunna ṣġār. | Gecondoleerd. Moge God haar genadig zijn, ze was lief voor ons toen we klein waren.""",
        ["Ik gebruikte *məbrūk ma zād ʿəndkum* en *ḷḷāh yṣəlḥu / yṣəlḥha*.", "Ik zei *tbārk ḷḷāh*.", "Ik condoleerde met de goede formule.", "Ik zei steeds *ḷḷāh yrəḥmu / yrəḥmha* na de naam."],
        "Bij rouw hoef je niet veel te zeggen. De formule, je naam en er zijn: dat is genoeg.")]),
]
toets = [
    ko(GR, "سماو | ze noemden\nمقبرة | begraafplaats\nمرحوم | wijlen\nالموت | de dood\nمات | hij stierf"),
    mk(GR, "Wat is «السبوع»?", ["het geboortefeest op de zevende dag", "een week vakantie", "de zevende maand"], "Van «سبعة».", x="السبوع"),
    mk(GR, "Je vertelt over je overleden opa. Wat voeg je toe?", ["الله يرحمو", "الله يصلحو", "الله يشافيه"], "*Moge God hem genadig zijn.*", x="الله يرحمو"),
    mk(GR, "Voor wie is «الله يشافيها»?", ["voor een zieke vrouw", "voor een overleden vrouw", "voor een pasgeboren meisje"], "*Moge God haar genezen.*", x="الله يشافيك"),
    mk(GR, "Wat betekent «تزاد عندهم ولد»?", ["Ze hebben een zoon gekregen.", "Hun zoon is groot geworden.", "Ze hebben één zoon."], "«تزاد»: geboren worden.", x="تزاد عندهم"),
    lu(GR, "ولدات ف السبيطار ورجعات للدار اليوم", "Waar is de moeder nu?", ["thuis", "in het ziekenhuis", "bij haar moeder"], "*rəjʿat l-d-dār*."),
    lu(GR, "العزا ف دار خوها من بعد المغرب", "Waar en wanneer kun je condoleren?", ["bij haar broer, na zonsondergang", "bij haar zus, na zonsondergang", "bij haar broer, 's middags"], "*f dār xūha*."),
    iv(GR, "مبروك عليكم البنت، الله ___!", "Gefeliciteerd met jullie dochter, moge ze goed opgroeien!", ["يصلحها", "يصلحهم", "يصلحو"], "*-ha*.", x="الله يصلحو"),
    iv(GR, "كانت ___ ملي سافرنا، ودابا عندها ولد.", "Ze was zwanger toen we op reis gingen, en nu heeft ze een zoon.", ["حاملة", "ولدات", "مرحومة"], "Zwanger.", x="حاملة"),
    od(GR, "Ze noemden hem naar zijn opa, die vorig jaar overleed.", "سماوه على جدو اللي توفى العام اللي فات.", "Bijzin met «اللي»."),
    an(GR, "الموت حق، ولكن الفراق صعيب.", "l-mūt ḥəqq, walākin l-firāq ṣʿīb.", ["de dood {is zeker/is een zekerheid/hoort erbij/is onvermijdelijk/is waar/is een waarheid}{,/} maar {het afscheid/afscheid/het gemis/afscheid nemen/uit elkaar gaan/de scheiding} is {moeilijk/zwaar}"], "«الفراق»: het gescheiden zijn, van «تفارقنا».", x="الموت"),
    na(GR, "Hoe hebben jullie haar genoemd?", "{شنو/كيفاش/آش} سميتوها", "*šnu səmmītūha?*", x="سماو"),
    na(GR, "Moge God haar genadig zijn.", "الله يرحمها", "*ḷḷāh yrəḥmha*.", x="الله يرحمو"),
]
les(2, 7, "L75", "Geboorte en rouw", "De goede woorden op grote momenten", ["feliciteren met een geboorte.", "condoleren en troosten.", "formules aanpassen aan *hem, haar* en *hen*."], wd, gr, oef, toets)

# ───────────────────────────── L76 ─────────────────────────────
wd = woorden(2, 7, "L76", """
الحمام البلدي | l-ḥəmmām l-bəldi | de traditionele hammam | uitdrukking
كسالة | kəssāla | vrouw die je scrubt | zelfstandig naamwoord | Man: «كسال» (*kəssāl*).
كيس | kīs | scrubhandschoen | zelfstandig naamwoord | | الكيس
الصابون البلدي | ṣ-ṣābūn l-bəldi | zwarte zeep | uitdrukking
الغاسول | l-ġāsūl | kleimasker voor haar en huid | zelfstandig naamwoord
سطل | sṭəl | emmer | zelfstandig naamwoord
فوطة | fuṭa | handdoek | zelfstandig naamwoord
مشطة | məšṭa | kam | zelfstandig naamwoord
شامبوان | šampwān | shampoo | zelfstandig naamwoord
حوايج نقيين | ḥwāyəj nqiyyīn | schone kleren | uitdrukking
بيت السخون | bīt s-sxūn | de hete ruimte | uitdrukking
كانحك | kanḥəkk | ik scrub, ik wrijf | werkwoord
بنيتة | bnīta | klein meisje | zelfstandig naamwoord | Verkleinwoord van «بنت».
وليد | wlīd | klein jongetje | zelfstandig naamwoord | Verkleinwoord van «ولد».
دويرة | dwīra | klein huisje | zelfstandig naamwoord | Verkleinwoord van «دار».
كويس | kwīyyəs | klein glaasje | zelfstandig naamwoord | Verkleinwoord van «كاس».
طريف | ṭrīyyəf | klein stukje | zelfstandig naamwoord | Verkleinwoord van «طرف».
طرف | ṭərf | stuk | zelfstandig naamwoord
صغيور | ṣġīwər | heel klein | bijvoeglijk naamwoord | Verkleinwoord van «صغير». | صغيور بزاف
حميمر | ḥmīmər | een beetje rood | bijvoeglijk naamwoord | Verkleinwoord van «حمر».
راحة | rāḥa | rust, ontspanning | zelfstandig naamwoord
بصحة الحمام | b-ṣəḥḥət l-ḥəmmām | geniet van je bad (na de hammam) | uitdrukking
""")
gr = [
    gram("Klein en lief: verkleinwoorden",
        vb("""شفت واحد البنيتة ف الحمام. | šəft wāḥəd l-bnīta f l-ḥəmmām. | Ik zag een klein meisje in de hammam.
عطيني غير طريف د الحلوة. | ʿṭīni ġīr ṭrīyyəf d l-ḥəlwa. | Geef me maar een klein stukje koek."""),
        tekst("Het Nederlands plakt *-je* achteraan. Het Darija schuift een **-ī-** (of *-iyyə-*) **in** het woord, na de tweede letter:"),
        tabel(["Gewoon", "Klein", "Nederlands"], [
            ["بنت|bənt", "بنيتة|bnīta", "meisje"], ["ولد|wəld", "وليد|wlīd", "jongetje"], ["كلب|kəlb", "كليب|klīyyəb", "hondje"], ["دار|dār", "دويرة|dwīra", "huisje"], ["كاس|kās", "كويس|kwīyyəs", "glaasje"], ["طرف|ṭərf", "طريف|ṭrīyyəf", "stukje"]], [0, 1]),
        waarom("Je kent het principe al: in het Darija verandert een woord **van binnen** (*kās – kīsān*, *xrəj – xərrəj*). De *-ī-* maakt het woord als het ware hoger en dunner, en dat past bij iets kleins. Een lange *ā* wordt eerst *w*: *dār → dwīra*."),
        letop("Niet van elk woord bestaat een verkleinwoord. Hoor je er geen, zeg dan gewoon «صغير» erachter.")),
    gram("Verkleinen is meer dan klein",
        tabel(["Woord", "Vorm", "Wat hoor je?"], [
            ["klein", "كليب|klīyyəb", "een klein hondje"], ["lief", "وليدي|wlīdi", "mijn lieve jongen"], ["bescheiden", "دويرة|dwīra", "een eenvoudig huisje"], ["een beetje", "حميمر|ḥmīmər", "roodachtig"]], [1]),
        waarom("Een moeder zegt «وليدي» tegen haar zoon van veertig. Klein maken is dichtbij halen. Het Nederlands kent dat ook: *een wijntje, een vriendinnetje*. Let op het verschil in toon: over andermans huis zeg je liever niet «دويرة».")),
    gram("In de hammam: wat doe je en wat neem je mee?",
        vb("""أول حاجة، حيدي حوايجك ودخلي لبيت السخون. | ʾuwwəl ḥāja, ḥəyydi ḥwāyjək u dəxli l-bīt s-sxūn. | Doe eerst je kleren uit en ga de hete ruimte in. (tegen een vrouw)
ديري الصابون البلدي وتسناي عشرة د الدقايق. | dīri ṣ-ṣābūn l-bəldi u tsənnāy ʿəšra d d-dqāyəq. | Breng zwarte zeep aan en wacht tien minuten.
من بعد حكي بالكيس. | mən bəʿd ḥəkki b l-kīs. | Scrub daarna met de handschoen."""),
        waarom("Bijna elke wijk heeft een hammam, vaak naast de bakker: het vuur van de een verwarmt de ander. Het is geen luxe, maar een wekelijks ritme en een plek om bij te praten. Je houdt een onderbroekje aan, en mannen en vrouwen gaan apart of op andere uren.")),
    gram("Gesprek: voor het eerst naar de hammam",
        vb("""عمرني ما مشيت للحمام البلدي. شنو خاصني ندي معايا؟ | ʿəmmərni ma mšīt l-l-ḥəmmām l-bəldi. šnu xəṣṣni nəddi mʿāya? | Ik ben nog nooit in de hammam geweest. Wat moet ik meenemen?
الكيس، الصابون البلدي، فوطة وحوايج نقيين. | l-kīs, ṣ-ṣābūn l-bəldi, fuṭa u ḥwāyəj nqiyyīn. | Een scrubhandschoen, zwarte zeep, een handdoek en schone kleren.
واش الما سخون بزاف؟ | wāš l-ma sxūn bəzzāf? | Is het water erg heet?
شوية! بداي ف البيت البارد وزيدي شوية بشوية. | šwiyya! bdāy f l-bīt l-bārəd u zīdi šwiyya b-šwiyya. | Best wel! Begin in de koele ruimte en ga stap voor stap verder.
والكسالة، واش كاتضر؟ | u l-kəssāla, wāš katḍərr? | En de scrubster, doet dat pijn?
غادي تولي حميمرة، ولكن من بعد غادي تحسي براسك بحال البنيتة الصغيرة! | ġādi twəlli ḥmīmra, walākin mən bəʿd ġādi tḥəssi b-rāsək bḥāl l-bnīta ṣ-ṣġīra! | Je wordt een beetje rood, maar daarna voel je je als een klein meisje!
بصحة الحمام! — الله يعطيك الصحة. | b-ṣəḥḥət l-ḥəmmām! — ḷḷāh yʿəṭīk ṣ-ṣəḥḥa. | Geniet van je bad! — Dank je wel."""),
        letop("Iemand met nat haar en rode wangen op straat? Die komt uit de hammam. Zeg «بصحة الحمام» of kortweg «بالصحة».")),
]
oef = [
    ("Woorden herkennen", [
        ko(HM, "سطل | emmer\nفوطة | handdoek\nمشطة | kam\nكيس | scrubhandschoen\nراحة | rust"),
        ko(HM, "بنيتة | klein meisje\nوليد | klein jongetje\nدويرة | klein huisje\nكويس | klein glaasje\nطريف | klein stukje"),
        lu(HM, "بصحة الحمام", "Wanneer zeg je dit?", ["als iemand uit de hammam komt", "als iemand niest", "als iemand gaat eten"], "Een wens na het bad."),
        mk(HM, "Wie scrubt je in de hammam (vrouwen)?", ["الكسالة", "النقاشة", "النگافة"], "Zij werkt met «الكيس».", x="كسالة"),
    ]),
    ("Verkleinwoorden", [
        mk(HM, "Hoe maak je van «كلب» een hondje?", ["كليب", "كلبات", "كلاب"], "Een *-ī-* van binnen: *klīyyəb*.", x="كلب"),
        mk(HM, "Wat bedoelt een moeder met «وليدي» tegen haar volwassen zoon?", ["mijn lieve jongen", "hij is te klein", "hij is ondeugend"], "Klein maken is dichtbij halen.", x="وليد"),
        vv(HM, "Maak het verkleinwoord:", [("بنت", "بنيتة", "bnīta"), ("ولد", "وليد", "wlīd"), ("دار", "دويرة", "dwīra")], "*-ī-* na de tweede letter."),
        iv(HM, "صب ليا غير ___ د أتاي.", "Schenk me maar een glaasje thee in.", ["كويس", "كيسان", "كيس"], "Van «كاس».", x="كويس"),
        iv(HM, "وجهك ___ من الشمس.", "Je gezicht is een beetje rood van de zon.", ["حميمر", "حمرين", "حمار"], "*Roodachtig*.", x="حميمر"),
        lu(HM, "ساكنين ف واحد الدويرة حدا البحر", "Waar wonen ze?", ["in een huisje bij de zee", "in een groot huis bij de zee", "in een flat bij de zee"], "*dwīra*: huisje."),
    ]),
    ("Naar de hammam", [
        od(HM, "Neem een handdoek en schone kleren mee.", "دي معاك فوطة وحوايج نقيين.", "«دي»: neem mee."),
        od(HM, "Mijn oma ging elke vrijdag naar de hammam.", "جداتي كانت كاتمشي للحمام كل جمعة.", "Gewoonte van vroeger.", ["كل جمعة جداتي كانت كاتمشي للحمام.", "جداتي كانت كل جمعة كاتمشي للحمام."]),
        lu(HM, "الما سخون بزاف، زيد شوية د البارد", "Wat moet je doen?", ["koud water toevoegen", "heet water toevoegen", "het water weggooien"], "*zīd šwiyya d l-bārəd*."),
    ]),
    ("Vertalen", [
        an(HM, "عطيني غير طريف صغيور، راني شبعت.", "ʿṭīni ġīr ṭrīyyəf ṣġīwər, rāni šbəʿt.", ["geef me {maar /alleen maar /alleen /slechts }een {heel klein stukje/klein stukje}{,/} ik {zit vol/heb genoeg gehad/zit echt vol/heb genoeg gegeten}"], "Twee verkleinwoorden achter elkaar.", x="طريف"),
        an(HM, "الحمام راحة للراس وللبدن.", "l-ḥəmmām rāḥa l-r-rās u l-l-bdən.", ["de hammam is {rust/ontspanning} voor {het hoofd/hoofd} en {het lichaam/lichaam}"], "«البدن»: het lichaam.", x="راحة"),
        na(HM, "een klein meisje", "{بنيتة/واحد البنيتة/بنت صغيرة/بنيتة صغيرة}", "*bnīta*.", x="بنيتة"),
        na(HM, "Waar is mijn handdoek?", "فين {/هي }{الفوطة ديالي/فوطتي}", "*fīn l-fuṭa dyāli?*", x="فوطة"),
        na(HM, "Het water is te heet.", "الما سخون {بزاف/كتر من القياس}", "*l-ma sxūn bəzzāf*.", x="سخون"),
    ]),
    ("Zelf spreken", [spreek(HM, "Leg hardop aan een Nederlandse vriend(in) uit hoe een hammam werkt: wat neem je mee, wat doe je eerst, wat doet de scrubber, en waarom gaan mensen er graag heen. Gebruik zes verkleinwoorden.",
        """جيب معاك سطيل صغير وفوطة. دخل بشوية، راه الما سخون! | jīb mʿāk sṭīyyəl ṣġīr u fuṭa. dxəl b-šwiyya, rāh l-ma sxūn! | Neem een emmertje en een handdoek mee. Ga rustig naar binnen, het water is heet hoor!
من بعد الحمام، شرب شي كويس د أتاي ونعس شي نعيسة. | mən bəʿd l-ḥəmmām, šrəb ši kwīyyəs d ʾatāy u nʿəs ši nʿīsa. | Drink na de hammam een glaasje thee en doe een dutje.""",
        ["Ik gaf een uitleg in volgorde.", "Ik gebruikte minstens zes verkleinwoorden.", "Ik gebruikte de gebiedende wijs.", "Ik vertelde waarom mensen gaan."],
        "Luister eens naar een Marokkaanse oma met kleinkinderen. Bijna alles krijgt een *-ī-*.")]),
]
toets = [
    ko(HM, "الحمام البلدي | de traditionele hammam\nالغاسول | kleimasker voor haar en huid\nشامبوان | shampoo\nكانحك | ik scrub\nصغيور | heel klein"),
    mk(HM, "Waar zit het verkleinen in een Darija-woord?", ["binnen in het woord", "aan het eind", "aan het begin"], "Een *-ī-* na de tweede letter."),
    mk(HM, "Wat betekent «كويس»?", ["glaasje", "handschoen", "glazen"], "Van «كاس».", x="كويس"),
    mk(HM, "Waarom zeg je liever niet «دويرتك» tegen iemand?", ["het klinkt alsof zijn huis maar klein is", "het betekent iets anders", "het is Frans"], "*Jouw huisje.*", x="دويرة"),
    mk(HM, "Welk product is «الصابون البلدي»?", ["zwarte zeep", "shampoo", "een kam"], "*Bəldi*: traditioneel, van het land.", x="الصابون البلدي"),
    lu(HM, "نسيت المشطة والشامبوان ف الدار", "Wat is deze persoon vergeten?", ["kam en shampoo", "handdoek en zeep", "kam en handdoek"], "*l-məšṭa u š-šampwān*."),
    lu(HM, "العيالات كايدخلو الصباح، والرجال العشية", "Wanneer mogen mannen naar binnen?", ["'s avonds", "'s ochtends", "de hele dag"], "*r-rjāl l-ʿšiyya*."),
    iv(HM, "عمّر ___ بالما السخون.", "Vul de emmer met heet water.", ["السطل", "الكيس", "الفوطة"], "De emmer.", x="سطل"),
    iv(HM, "عندهم واحد ___ عندو عامين.", "Ze hebben een jongetje van twee.", ["الوليد", "البنيتة", "الدويرة"], "Jongetje.", x="وليد"),
    od(HM, "Na de hammam voel ik me als nieuw.", "من بعد الحمام كانحس براسي جديد.", "«كانحس براسي»: ik voel me.", ["كانحس براسي جديد من بعد الحمام."]),
    an(HM, "الكسالة حكات ليا ضهري حتى ولى حمر.", "l-kəssāla ḥəkkat liya ḍəhri ḥtta wəlla ḥmər.", ["de {scrubster/scrubvrouw/vrouw} {scrubde/wreef} mijn rug tot {hij/die} rood {werd/was}", "de {scrubster/scrubvrouw} heeft mijn rug gescrubd tot {hij/die} rood {werd/was}"], "«حتى» + verleden.", x="كسالة"),
    na(HM, "een klein stukje brood", "{طريف د/طريف ديال/طرف صغير د/طرف صغير ديال} الخبز", "*ṭrīyyəf d l-xubz*.", x="طريف"),
    na(HM, "Ik ga elke week naar de hammam.", "{/أنا }كانمشي للحمام كل {سيمانة/أسبوع}", "*kanmši l-l-ḥəmmām kul sīmāna*.", x="الحمام البلدي"),
]
les(2, 7, "L76", "De hammam", "Een dagje hammam en verkleinwoorden", ["uitleggen hoe een hammam werkt.", "verkleinwoorden herkennen en maken.", "horen of een verkleinwoord *klein*, *lief* of *een beetje* betekent."], wd, gr, oef, toets)

# ───────────────────────────── H19 ─────────────────────────────
gr = [
    gram("Overzicht: de goede formule op het goede moment",
        tabel(["Moment", "Jij zegt", "Antwoord"], [
            ["feest", "عيد مبارك سعيد|ʿīd mubārak saʿīd", "الله يبارك فيك|ḷḷāh ybārək fīk"], ["bruiloft", "مبروك عليكم|məbrūk ʿlīkum", "العقبى ليك|l-ʿuqba līk"], ["geboorte", "مبروك ما زاد عندكم|məbrūk ma zād ʿəndkum", "الله يبارك فيك|ḷḷāh ybārək fīk"], ["overlijden", "البركة ف راسك|l-baraka f rāsək", "ما مشا معاك باس|ma mša mʿāk bās"], ["hammam", "بالصحة|b ṣ-ṣəḥḥa", "الله يعطيك الصحة|ḷḷāh yʿəṭīk ṣ-ṣəḥḥa"]], [1, 2]),
        waarom("Elke formule komt als **paar**: een worp en een vangst. Leer ze daarom altijd samen. Wie alleen het eerste deel kent, staat met zijn mond vol tanden als de ander begint.")),
    gram("Overzicht: vier manieren om een woord van binnen te veranderen",
        tabel(["Wat?", "Van", "Naar"], [
            ["meervoud", "كاس|kās", "كيسان|kīsān"], ["verkleinen", "كاس|kās", "كويس|kwīyyəs"], ["laten doen", "دخل|dxəl", "دخّل|dəxxəl"], ["beroep", "خبز|xubz", "خباز|xəbbāz"], ["naamwoord", "دخل|dxəl", "دخول|dxūl"]], [1, 2]),
        waarom("Een stam van drie letters is een kapstok. Met klinkers en verdubbelingen hang je er steeds een andere jas aan. Je hoeft geen vijf woorden te leren, maar één stam en vijf jassen.")),
    gram("Een volledig gesprek",
        vb("""عيد مبارك سعيد أ جداتي! كي بقيتي؟ | ʿīd mubārak saʿīd a jəddāti! ki bqīti? | Gezegend feest, oma! Hoe gaat het nu met je?
الحمد لله أ وليدي. جدك، الله يرحمو، كان كايبغي هاد النهار. | l-ḥəmdu li-llāh a wlīdi. jəddək, ḷḷāh yrəḥmu, kān kaybġi had n-nhār. | Goed, lieve jongen. Je opa, moge God hem genadig zijn, hield van deze dag.
عقلت عليه ملي كان كايعطينا العيدية. | ʿqəlt ʿlīh məlli kān kayʿṭīna l-ʿīdiyya. | Ik herinner me hoe hij ons feestgeld gaf.
وختك؟ مازال ما ولدات؟ | u xtək? māzāl ma wəldat? | En je zus? Is ze nog niet bevallen?
يالاه ولدات البارح! بنيتة صغيورة، تبارك الله. | yaḷḷāh wəldat l-bārəḥ! bnīta ṣġīwra, tbārk ḷḷāh. | Ze is gisteren net bevallen! Een piepklein meisje.
الله يصلحها! السبوع عندي ف الدار، وما كاين نقاش! | ḷḷāh yṣəlḥha! s-sbūʿ ʿəndi f d-dār, u ma kāyn niqāš! | Moge ze goed opgroeien! Het geboortefeest is bij mij thuis, en daarmee uit!"""),
        letop("Vier formules, twee verkleinwoorden en drie verteltijden in zes zinnen. Zo praat een familie.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "صدقة | liefdadigheid\nعريس | bruidegom\nجنازة | begrafenis\nسطل | emmer\nحولي | ram, schaap"),
        ko(V, "كانصوم | ik vast\nكانشطح | ik dans\nكانحك | ik scrub\nسماو | ze noemden\nكانصلي | ik bid"),
        lu(FE, "تقبل الله صيامك", "Wanneer zeg je dit?", ["na een dag vasten", "op een bruiloft", "na de hammam"], "*Moge God je vasten aannemen.*"),
        mk(V, "Welk woord hoort bij een bruiloft?", ["العمارية", "السحور", "الكيس"], "De draagstoel.", x="عمارية"),
    ]),
    ("Formule of vorm", [
        mk(GR, "Je hoort dat iemands moeder is overleden. Wat zeg je?", ["البركة ف راسك، الله يرحمها", "مبروك، الله يصلحها", "بالصحة، الله يشافيها"], "Condoleren + *haar*.", x="البركة ف راسك"),
        iv(FE, "الله ___ لينا رمضان بالصحة.", "Moge God ons ramadan in gezondheid laten voltooien.", ["يكمل", "كمل", "كايكمل"], "Wens: kale vorm.", x="الله يكمل بالخير"),
        iv(BI, "الولد اللي كايبكي ___ خو العروسة.", "De jongen die huilt, is het broertje van de bruid.", ["هو", "هي", "هوما"], "Het bordje na de bijzin.", x="عروسة"),
        iv(HM, "شرينا واحد ___ صغيرة ف البادية.", "We kochten een klein huisje op het platteland.", ["الدويرة", "البنيتة", "الطريف"], "Huisje.", x="دويرة"),
        vv(HM, "Maak het verkleinwoord:", [("كاس", "كويس", "kwīyyəs"), ("طرف", "طريف", "ṭrīyyəf"), ("بنت", "بنيتة", "bnīta")], "*-ī-* of *-iyyə-* van binnen."),
    ]),
    ("Zinnen bouwen", [
        od(BR, "Het eten kwam pas na middernacht.", "العشا ما جا حتى من بعد نص الليل.", "«ما … حتى»: pas."),
        od(GR, "Mijn opa, moge God hem genadig zijn, was bakker.", "جدي، الله يرحمو، كان خباز.", "De formule meteen na de naam."),
        lu(BR, "المعروضين اللي جاو من بعيد كلاو اللولين", "Wie aten er als eersten?", ["de gasten van ver", "de familie", "de kinderen"], "*lli jāw mən bʿīd*."),
    ]),
    ("Vertalen", [
        an(FE, "ف العيد كانزورو حتى الناس اللي تخاصمنا معاهم.", "f l-ʿīd kanzūru ḥtta n-nās lli txāṣəmna mʿāhum.", ["{op/tijdens} het feest {bezoeken/gaan} {we/wij} {zelfs/ook} {/langs bij }{de /}mensen met wie {we/wij} ruzie {hebben/hadden/hebben gehad}"], "«حتى»: zelfs.", x="حتى"),
        an(HM, "ولدي ولى راجل، ولكن مازال كانقول ليه وليدي.", "wəldi wəlla rājəl, walākin māzāl kanqūl lih wlīdi.", ["mijn zoon is een man geworden{,/} maar ik noem hem nog steeds {mijn jongetje/mijn jongen/mijn kleine jongen/mijn lieve jongen}", "mijn zoon is een man geworden{,/} maar ik zeg nog steeds {mijn jongetje/mijn jongen/mijn kleine jongen/mijn lieve jongen} tegen hem"], "Verkleinen is liefde.", x="وليد"),
        na(GR, "Gefeliciteerd met de geboorte!", "مبروك {ما زاد عندكم/عليكم/ما زاد عندك}", "*məbrūk ma zād ʿəndkum*.", x="مبروك ما زاد عندكم"),
        na(FE, "Ik vast niet. (nu, een man)", "{/أنا }{ماشي صايم/ما صايمش/ما كانصومش}", "*māši ṣāyəm*.", x="صايم"),
        na(BR, "de vrouw die danst", "المرا اللي كاتشطح", "*l-mra lli katšṭəḥ*.", x="كانشطح"),
    ]),
    ("Zelf spreken", [spreek(VE, "Vertel hardop over een familiedag vol nieuws: een feest, een geboorte, een verloving en een herinnering aan iemand die er niet meer is. Reageer steeds met de goede formule.",
        """نهار العيد تجمعنا كاملين. ختي قالت لينا بلي حاملة. تبارك الله! | nhār l-ʿīd tjəməʿna kāmlīn. xti qālət līna bəlli ḥāmla. tbārk ḷḷāh! | Op de feestdag kwamen we allemaal bij elkaar. Mijn zus vertelde dat ze zwanger is. Wat mooi!
من بعد هضرنا على جدي، الله يرحمو، اللي كان ديما كايضحكنا. | mən bəʿd hḍərna ʿla jəddi, ḷḷāh yrəḥmu, lli kān dīma kayḍəḥḥəkna. | Daarna praatten we over mijn opa, moge God hem genadig zijn, die ons altijd aan het lachen maakte.""",
        ["Ik gebruikte vijf formules op de goede plek.", "Ik gebruikte minstens vier keer *lli*.", "Ik gebruikte twee verkleinwoorden.", "Ik wisselde nu en vroeger af."],
        "Maak een kaartje met vijf paren: worp en vangst. Oefen ze met iemand als een balspel.")]),
]
toets = [
    ko(V, "العيد الصغير | het suikerfeest\nزغاريت | vreugdekreten\nتوام | tweeling\nفوطة | handdoek\nالفجر | de dageraad"),
    mk(FE, "Wat zeg je in de laatste dagen voor een feest?", ["عواشر مبروكة", "بصحة الحمام", "الله يكمل بالخير"], "Gezegende feestdagen.", x="عواشر مبروكة"),
    mk(GR, "Welke uitgang past bij een overleden **vrouw**: «الله يرحم…»?", ["ها", "و", "هم"], "*-ha*.", x="الله يرحمو"),
    mk(HM, "Wat is het verkleinwoord van «ولد»?", ["وليد", "ولاد", "والد"], "*wlīd*.", x="وليد"),
    mk(BI, "Welke zin is goed?", ["العرس اللي حضرنا ليه كان زوين", "العرس حضرنا ليه كان زوين", "واحد العرس اللي حضرنا كان هو"], "Bekend: met «اللي».", x="اللي"),
    lu(FE, "كانفيقو للسحور قبل الفجر بساعة", "Wanneer staan ze op?", ["een uur voor de dageraad", "een uur na de dageraad", "bij zonsondergang"], "*qbəl l-fjər b-sāʿa*."),
    lu(GR, "سماوه على عمو اللي ساكن ف بلجيكا", "Naar wie is hij genoemd?", ["zijn oom in België", "zijn opa in België", "zijn oom in Nederland"], "*ʿla ʿəmmu*."),
    iv(BR, "ما وصلنا للقاعة ___ من بعد العشرة.", "We kwamen pas na tienen in de zaal aan.", ["حتى", "غير", "بلا"], "«ما … حتى»: pas.", x="لقاعة"),
    iv(FE, "نهار العيد ___ الناس الجديد.", "Op de feestdag dragen de mensen nieuwe kleren.", ["كايلبسو", "لبسو", "يلبسو"], "Gewoonte van nu.", x="كانلبس"),
    vt(GB, "Zet «نقى» (schoonmaken) in de verleden tijd:", "neqqa", "ana hiya huma", "*nəqqīt, nəqqāt, nəqqāw*."),
    vv(GR, "Zeg \"moge God … genezen\":", [("hem", "الله يشافيه", "ḷḷāh yšāfīh"), ("haar", "الله يشافيها", "ḷḷāh yšāfīha"), ("hen", "الله يشافيهم", "ḷḷāh yšāfīhum")], "Alleen de uitgang verandert."),
    od(HM, "Mijn moeder nam ons mee naar de hammam toen we klein waren.", "مي كانت كاتدينا للحمام ملي كنا صغار.", "Gewoonte.", ["ملي كنا صغار مي كانت كاتدينا للحمام."]),
    an(BR, "كل واحد كايقول ليا عقبى ليك!", "kul wāḥəd kayqūl liya ʿuqba līk!", ["{iedereen/ieder} zegt tegen {me/mij}{:/,/} {nu jij nog/jij bent de volgende/jij bent aan de beurt/hopelijk ben jij de volgende}"], "Het lot van de vrijgezel.", x="معروض"),
    na(GR, "Mijn oma, moge God haar genadig zijn, was lief.", "{جداتي/جدتي/مي الكبيرة}{،/} الله يرحمها{،/} كانت {حنينة/ظريفة}", "*jəddāti, ḷḷāh yrəḥmha, kānət ḥnīna*.", x="الله يرحمو"),
]
les(2, 7, "H19", "Herhaling blok 19", "Feesten, grote momenten en de hammam", ["bij elk moment de goede formule en het goede antwoord geven.", "lange zinnen bouwen met *lli*.", "verkleinwoorden gebruiken."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 73 tot en met 76 in je flashcards.")
