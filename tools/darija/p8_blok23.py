"""Darija, jaar 2 periode 8 blok 23: L89 t/m L92 en H23.  Gebruik: py tools/darija/p8_blok23.py (na werkwoorden_p8.py)"""
from dlib import *
tags(da_nieuws="Nieuws en samenleving: formele woorden", da_milieu="Het milieu en de toekomst: voorspellen", da_conflict="Een conflict oplossen: verwijt en spijt", da_volksverhaal="Een volksverhaal vertellen")
V, D, LE, LU, VE, VR, VT, KA, BI, VO, NO, AL, ZO, MI, ME, DV, LY, VTT, TN, SN = "da-woorden", "da-gesprek", "da-lezen", "da-luisteren", "da-vertellen", "da-vroeger", "da-verleden", "da-kaal", "da-bijzin", "da-volgorde", "da-nog", "da-als", "da-zou", "da-misschien", "da-mening", "da-doorvertellen", "da-lijdend", "da-verteltijden", "da-toon", "da-snel"
NI, MC, CO, VV = "da-nieuws", "da-milieu", "da-conflict", "da-volksverhaal"

# ───────────────────────────── L89 ─────────────────────────────
wd = woorden(2, 8, "L89", """
جريدة | jarīda | krant | zelfstandig naamwoord
النشرة | n-nəšra | het journaal | zelfstandig naamwoord | Voluit: «نشرة الأخبار».
راديو | rādyu | radio | zelfstandig naamwoord
صحافي | ṣaḥāfi | journalist | zelfstandig naamwoord
حكومة | ḥukūma | regering | zelfstandig naamwoord
وزير | wazīr | minister | zelfstandig naamwoord
برلمان | barlamān | parlement | zelfstandig naamwoord
انتخابات | intixābāt | verkiezingen | zelfstandig naamwoord (meervoud)
كانصوت | kanṣəwwət | ik stem | werkwoord
قانون | qānūn | wet | zelfstandig naamwoord
مواطن | muwāṭin | burger | zelfstandig naamwoord
مجتمع | mujtamaʿ | samenleving | zelfstandig naamwoord
جمعية | jamʿiyya | vereniging | zelfstandig naamwoord
مظاهرة | muḍāhara | demonstratie | zelfstandig naamwoord
إضراب | ʾiḍrāb | staking | zelfstandig naamwoord
زلزال | zilzāl | aardbeving | zelfstandig naamwoord | | زلزلة
فيضانات | fayaḍānāt | overstromingen | zelfstandig naamwoord (meervoud)
ضحايا | ḍaḥāya | slachtoffers | zelfstandig naamwoord (meervoud)
حسب | ḥasaba | volgens (nieuwstaal) | voorzetsel
علنات | ʿəlnat | (de regering) maakte bekend | werkwoord | Man: «علن» (*ʿlən*).
كايطالبو ب | kayṭālbu b | ze eisen | uitdrukking
حقوق | ḥuqūq | rechten | zelfstandig naamwoord (meervoud)
نسبة | nisba | percentage | zelfstandig naamwoord
ف المية | f l-myya | procent | uitdrukking
""")
gr = [
    gram("Twee lagen: nieuwstaal en huistaal",
        tabel(["Op de radio", "Aan de keukentafel", "Nederlands"], [
            ["علنات الحكومة|ʿəlnat l-ḥukūma", "الحكومة قالت|l-ḥukūma qālət", "de regering zei"], ["حسب المصادر|ḥasaba l-maṣādir", "على حساب ما كايقولو|ʿla ḥsāb ma kayqūlu", "volgens bronnen"], ["ارتفاع الأسعار|irtifāʿ l-ʾasʿār", "كلشي غلا|kulši ġla", "prijsstijging"], ["عدد كبير من المواطنين|ʿadad kbīr mən l-muwāṭinīn", "بزاف د الناس|bəzzāf d n-nās", "veel burgers"]], [0, 1]),
        waarom("Nieuwslezers lenen woorden uit het geschreven Arabisch, omdat die plechtig en precies klinken. De **bouw** blijft vaak gewoon Darija. Jouw taak is vertalen naar beneden: vang het moeilijke woord en zeg wat er aan de keukentafel gezegd zou worden.")),
    gram("Een kop lezen: wie, wat, waar?",
        vb("""زلزال ف الحوز: المتطوعين كايعاونو الضحايا. | zilzāl f l-Ḥuz: l-mutaṭawwiʿīn kayʿāwnu ḍ-ḍaḥāya. | Aardbeving in Al Haouz: vrijwilligers helpen de slachtoffers.
إضراب ف التران نهار التنين. | ʾiḍrāb f t-trān nhār t-tnīn. | Treinstaking op maandag."""),
        tekst("In een kop ontbreekt vaak het werkwoord: het **ding** staat voorop en krijgt geen lidwoord, want het is nieuws. In het bericht zelf is het bekend en komt het lidwoord erbij: «الزلزال وقع بالليل»."),
        waarom("Dat zie je ook in het Nederlands: *Staking op het spoor* en daarna *De staking duurt een dag*. Eerst onbekend, dan bekend. Aan het lidwoord hoor je dus of iets nieuw is voor de luisteraar.")),
    gram("Wat er met iets of iemand gebeurt",
        vb("""تجرحو عشرة د الناس. | tjərḥu ʿəšra d n-nās. | Er raakten tien mensen gewond.
القانون تبدل العام اللي فات. | l-qānūn tbəddəl l-ʿām lli fāt. | De wet is vorig jaar veranderd."""),
        waarom("Bij nieuws is het slachtoffer vaak belangrijker dan de dader, of weet niemand wie het deed. Dan is de *t-*vorm uit les 56 ideaal: *gewond geraakt, veranderd, gesloten*. De dader noem je gewoon niet.")),
    gram("Van nieuws naar gesprek",
        vb("""سمعتي النشرة؟ علنات الحكومة على قانون جديد. | sməʿti n-nəšra? ʿəlnat l-ḥukūma ʿla qānūn jdīd. | Heb je het journaal gehoord? De regering heeft een nieuwe wet aangekondigd.
على شنو؟ هضر معايا بالدارجة د الناس! | ʿla šnu? hḍər mʿāya b d-dārija d n-nās! | Waarover? Praat gewoon Darija met me!
قالك المدرسة غادي تولي فابور للصغار كاملين. | qāllək l-mədrāsa ġādi twəlli fābūr l-ṣ-ṣġār kāmlīn. | Ze zeggen dat school voor alle kleintjes gratis wordt.
مزيان هادشي! وشكون غادي يخلص؟ | məzyān hādši! u škūn ġādi yxəlləṣ? | Mooi! En wie gaat dat betalen?
هادشي نيت اللي سولو عليه الصحافيين. الوزير ما جاوبش. | hādši nīt lli səwwlu ʿlīh ṣ-ṣaḥāfiyyīn. l-wazīr ma jāwəbš. | Dat is precies wat de journalisten vroegen. De minister gaf geen antwoord.
إيوا، نتسناو الانتخابات! | īwa, ntsənnāw l-intixābāt! | Nou, dan wachten we op de verkiezingen!"""),
        letop("Over politiek praten mag, maar over de **koning, het geloof en de Sahara** maak je geen grapjes. Luister eerst hoe anderen erover praten.")),
]
oef = [
    ("Woorden herkennen", [
        ko(NI, "حكومة | regering\nقانون | wet\nانتخابات | verkiezingen\nمواطن | burger\nجريدة | krant"),
        ko(NI, "زلزال | aardbeving\nإضراب | staking\nمظاهرة | demonstratie\nضحايا | slachtoffers\nحقوق | rechten"),
        lu(NI, "العمال دارو الإضراب", "Wat hoor je?", ["De arbeiders staakten.", "De arbeiders demonstreerden.", "De arbeiders werkten door."], "*l-ʾiḍrāb*: de staking."),
        mk(NI, "Wie stelt de minister lastige vragen?", ["الصحافي", "الزلزال", "النشرة"], "De journalist.", x="صحافي"),
    ]),
    ("Van nieuwstaal naar huistaal", [
        mk(NI, "«حسب الجريدة، تسدات الطريق». Zeg het aan de keukentafel:", ["قالك الطريق مسدودة", "الجريدة فوق الطريق", "سد الجريدة"], "«حسب»: volgens.", x="حسب"),
        mk(NI, "«عدد كبير من المواطنين كايطالبو بحقوقهم.» Wat betekent dat?", ["Veel mensen willen hun rechten.", "Weinig mensen kennen hun rechten.", "De regering geeft rechten."], "«كايطالبو ب»: eisen.", x="كايطالبو ب"),
        iv(NI, "ف الفيضانات ___ بزاف د الديور.", "Bij de overstromingen raakten veel huizen beschadigd.", ["تخسرو", "خسرو", "كايخسرو"], "Geen dader: *t-*.", x="فيضانات"),
        iv(NI, "___ الحكومة على مدارس جداد.", "De regering kondigde nieuwe scholen aan.", ["علنات", "صوتات", "تجرحات"], "Bekendmaken.", x="علنات"),
        mk(NI, "Waarom staat er in een kop «زلزال» zonder lidwoord?", ["het is nieuw voor de lezer", "het is meervoud", "het is een naam"], "Onbekend: geen lidwoord.", x="زلزال"),
        lu(NI, "سبعين ف المية من الناس صوتو", "Hoeveel mensen stemden er?", ["70 procent", "17 procent", "7 procent"], "*səbʿīn f l-myya*."),
    ]),
    ("Zinnen bouwen", [
        od(NI, "Volgens de radio gaat het morgen regenen.", "حسب الراديو، غادي تصب الشتا غدا.", "«حسب» + bron.", ["غادي تصب الشتا غدا، حسب الراديو.", "حسب الراديو، غدا غادي تصب الشتا."]),
        od(NI, "De vereniging helpt mensen die geen werk hebben.", "الجمعية كاتعاون الناس اللي ما عندهمش الخدمة.", "Bijzin met «اللي»."),
        lu(NI, "المظاهرة بدات ف الصباح وسالات بلا مشاكل", "Hoe verliep de demonstratie?", ["zonder problemen", "met veel gewonden", "ze ging niet door"], "*bla mašākil*."),
    ]),
    ("Vertalen", [
        an(NI, "جداتي كاتسمع الراديو كتر ما كاتشوف التلفازة.", "jəddāti katsməʿ r-rādyu ktər ma katšūf t-təlfāza.", ["mijn {oma/grootmoeder} luistert {meer/vaker} {radio/naar de radio} dan {/dat ze }{tv kijkt/televisie kijkt/tv}"], "«كتر ما»: meer dan dat.", x="راديو"),
        an(NI, "حتى مواطن ما خاصو يكون فوق القانون.", "ḥtta muwāṭin ma xəṣṣu ykūn fūq l-qānūn.", ["geen {enkele /}burger {mag/hoort/zou} boven de wet {staan/te staan/zijn/mogen staan/moeten staan}"], "«حتى … ما»: geen enkel.", x="قانون"),
        na(NI, "Ik lees de krant.", "{/أنا }كانقرا {الجريدة/الجورنال/جريدة}", "*kanqra j-jarīda*.", x="جريدة"),
        na(NI, "De wet is veranderd.", "القانون تبدل", "*l-qānūn tbəddəl*.", x="قانون"),
        na(NI, "Heb je gestemd? (tegen een man)", "واش صوتي", "*wāš ṣəwwətti?* Twee keer *t* vloeit samen.", x="كانصوت"),
    ]),
    ("Zelf spreken", [spreek(NI, "Zoek een echt nieuwsbericht (Nederlands mag). Vertel het hardop na: eerst in één kop, dan als nieuwslezer in vier zinnen, en dan aan je oma aan de keukentafel. Geef tot slot je mening.",
        """إضراب ف المدارس: المعلمين كايطالبو بالزيادة ف الصالير. | ʾiḍrāb f l-madāris: l-mʿəllmīn kayṭālbu b z-zyāda f ṣ-ṣālīr. | Staking op scholen: leraren eisen meer loon.
قالك المعلمين ما غاديش يخدمو غدا، حيت بغاو الفلوس كتر. ف نظري، عندهم الحق. | qāllək l-mʿəllmīn ma ġādīš yxədmu ġədda, ḥīt bġāw l-flūs ktər. f naḍari, ʿəndhum l-ḥəqq. | Ze zeggen dat de leraren morgen niet werken omdat ze meer geld willen. Volgens mij hebben ze gelijk.""",
        ["Mijn kop had geen lidwoord en geen werkwoord.", "Ik gebruikte minstens vijf nieuwswoorden.", "De keukentafelversie was gewoon Darija.", "Ik gaf mijn mening met een reden."],
        "Luister elke ochtend één minuut naar een Marokkaanse radiozender en schrijf drie woorden op die je verstond.")]),
]
toets = [
    ko(NI, "برلمان | parlement\nمجتمع | samenleving\nجمعية | vereniging\nالنشرة | het journaal\nنسبة | percentage"),
    mk(NI, "Hoe herken je nieuwstaal?", ["aan plechtige woorden uit het geschreven Arabisch", "aan veel Franse woorden", "aan de snelheid"], "De bouw blijft vaak Darija."),
    mk(NI, "Welke zin noemt geen dader?", ["تجرحو جوج د الناس", "جرح جوج د الناس", "الكلب جرح جوج د الناس"], "De *t-*vorm.", x="تهرس"),
    mk(NI, "Wat doe je op de dag van de verkiezingen?", ["كانصوت", "كانضرب", "كاننقص"], "Stemmen.", x="كانصوت"),
    mk(NI, "Wat betekent «حسب الوزير، ما كاين مشكل»?", ["Volgens de minister is er geen probleem.", "De minister is het probleem.", "De minister rekende verkeerd."], "«حسب»: volgens.", x="وزير"),
    lu(NI, "الزلزال وقع بالليل والناس ناعسين", "Wanneer gebeurde het?", ["'s nachts, toen iedereen sliep", "'s ochtends vroeg", "overdag op het werk"], "*b l-līl u n-nās nāʿsīn*."),
    lu(NI, "البرلمان وافق على القانون الجديد", "Wat deed het parlement?", ["instemmen met de wet", "de wet afwijzen", "de wet uitstellen"], "*wāfəq ʿla*."),
    iv(NI, "كايطالبو ___ الخدمة والسكنى.", "Ze eisen werk en woonruimte.", ["ب", "ف", "من"], "«كايطالبو ب».", x="كايطالبو ب"),
    iv(NI, "عشرين ___ من الشباب ما عندهمش الخدمة.", "Twintig procent van de jongeren heeft geen werk.", ["ف المية", "النسبة", "القانون"], "Procent.", x="ف المية"),
    od(NI, "De journalist vroeg de minister waarom hij niets deed.", "الصحافي سول الوزير علاش ما دار والو.", "Vraagwoord blijft."),
    an(NI, "تسدات الطريق على ود الفيضانات.", "tsəddat ṭ-ṭrīq ʿla wədd l-fayaḍānāt.", ["de weg {is/werd} {afgesloten/gesloten} {vanwege/door/wegens} de {overstromingen/overstroming}", "de weg {is/werd} {vanwege/door/wegens} de {overstromingen/overstroming} {afgesloten/gesloten}"], "*T-*vorm + «على ود».", x="فيضانات"),
    na(NI, "Volgens de krant is het waar.", "{حسب/على حساب} {الجريدة/الجورنال}{،/} {هادشي /}{صحيح/بصح}", "*ḥasaba j-jarīda, hādši ṣḥīḥ*.", x="حسب"),
    na(NI, "Er is morgen een staking.", "{كاين /}{غدا /}{الإضراب/إضراب/واحد الإضراب}{ غدا/}", "*kāyn ʾiḍrāb ġədda*.", x="إضراب"),
]
les(2, 8, "L89", "Nieuws en samenleving", "Radio en krant in je eigen woorden", ["een nieuwsbericht op hoofdlijnen volgen.", "nieuwstaal omzetten in gewoon Darija.", "je mening over het nieuws geven."], wd, gr, oef, toets)

# ───────────────────────────── L90 ─────────────────────────────
wd = woorden(2, 8, "L90", """
بيئة | bīʾa | milieu | zelfstandig naamwoord
تلوث | talawwut | vervuiling | zelfstandig naamwoord
مناخ | munāx | klimaat | zelfstandig naamwoord
حرارة | ḥarāra | temperatuur, hitte | zelfstandig naamwoord
پلاستيك | plastik | plastic | zelfstandig naamwoord | | بلاستيك
نفايات | nufāyāt | afval | zelfstandig naamwoord (meervoud)
طاقة | ṭāqa | energie | zelfstandig naamwoord
الطاقة الشمسية | ṭ-ṭāqa š-šəmsiyya | zonne-energie | uitdrukking
كانضيع | kanḍəyyəʿ | ik verspil | werkwoord
كانقتاصد ف | kanqtāṣəd f | ik ben zuinig met | uitdrukking
كانغرس | kanġrəs | ik plant (een boom) | werkwoord
كانحافظ على | kanḥāfəḍ ʿla | ik bescherm, ik ben zuinig op | uitdrukking
متطوع | mutaṭawwiʿ | vrijwilliger | zelfstandig naamwoord
حملة | ḥəmla | campagne, actie | zelfstandig naamwoord
الأرض | l-ʾərḍ | de aarde, de grond | zelfstandig naamwoord
الجيل الجاي | l-jīl j-jāy | de volgende generatie | uitdrukking
قبل ما يفوت الفوت | qbəl ma yfūt l-fūt | voordat het te laat is | uitdrukking
إلا بقينا هاكا | īla bqīna hāka | als we zo doorgaan | uitdrukking
من هنا لعشر سنين | mən hna l-ʿəšr snīn | over tien jaar | uitdrukking
كايتوقعو | kaytwəqqʿu | ze verwachten | werkwoord
بالاك يوقع | bālāk ywqəʿ | misschien gebeurt het | uitdrukking
ساشي | sāši | plastic zak | zelfstandig naamwoord | Uit het Frans (*sachet*). | ميكة
""")
gr = [
    gram("Voorspellen: als we zo doorgaan…",
        vb("""إلا بقينا هاكا، الما غادي يسالي. | īla bqīna hāka, l-ma ġādi ysāli. | Als we zo doorgaan, raakt het water op.
من هنا لعشرين عام، كلشي غادي يتبدل. | mən hna l-ʿəšrīn ʿām, kulši ġādi ytbəddəl. | Over twintig jaar is alles anders."""),
        tabel(["Stap", "Darija", "Nederlands"], [
            ["nu", "دابا كانضيعو الما|dāba kanḍəyyʿu l-ma", "nu verspillen we water"], ["voorwaarde", "إلا بقينا هاكا|īla bqīna hāka", "als we zo doorgaan"], ["gevolg", "غادي يسالي|ġādi ysāli", "dan raakt het op"], ["oplossing", "خاصنا نقتاصدو|xəṣṣna nqtāṣdu", "we moeten zuinig zijn"]], [1]),
        waarom("Met deze vier stappen heb je een compleet betoog. «إلا بقينا هاكا» is de scharnier: je luisteraar ziet dat er nog een keuze is. Zonder die stap klinkt een voorspelling als een vonnis.")),
    gram("Zeker, waarschijnlijk, misschien",
        tabel(["Zekerheid", "Darija", "Nederlands"], [
            ["100%", "أكيد غادي توقع|ʾakīd ġādi twqəʿ", "het gebeurt zeker"], ["80%", "غالبا غادي توقع|ġāliban ġādi twqəʿ", "het gebeurt waarschijnlijk"], ["50%", "يمكن توقع|yəmkən twqəʿ", "het kan gebeuren"], ["20%", "ما كانضنش توقع|ma kanḍənnš twqəʿ", "ik denk niet dat het gebeurt"]], [1]),
        waarom("Bij hoge zekerheid gebruik je «غادي», bij twijfel de kale vorm. Dat past bij wat je al wist: kaal is het vakje voor alles wat **nog niet vaststaat**. De toekomst is dus geen tijd, maar een mate van zekerheid.")),
    gram("Aansporen: laten we",
        vb("""يالاه نغرسو شي شجرة! | yaḷḷāh nġərsu ši šəjra! | Kom, laten we een boom planten!
خاصنا نتحركو قبل ما يفوت الفوت. | xəṣṣna ntḥərrku qbəl ma yfūt l-fūt. | We moeten in actie komen voordat het te laat is."""),
        waarom("«خاصكم» wijst met de vinger, «خاصنا» en «يالاه ن…» steken de hand uit. Wie mensen wil meekrijgen, zegt *wij*. Dat geldt in elke taal, en in een land waar je samen eet uit één schaal nog meer.")),
    gram("Gesprek: de strandactie",
        vb("""غدا كاينة حملة باش ننقيو الشاطئ. واش جاي؟ | ġədda kāyna ḥəmla bāš nnəqqīw š-šāṭiʾ. wāš jāy? | Morgen is er een actie om het strand schoon te maken. Kom je?
وعلاش أنا؟ أنا ما كانلوحش الزبل ف البحر. | u ʿlāš āna? āna ma kanlūḥš z-zbəl f l-bḥər. | Waarom ik? Ik gooi geen afval in zee.
عارف. ولكن إلا كل واحد قال هاكا، شكون غادي ينقيه؟ | ʿārəf. walākin īla kul wāḥəd qāl hāka, škūn ġādi ynəqqīh? | Weet ik. Maar als iedereen dat zegt, wie maakt het dan schoon?
زعما غادي تبدل شي حاجة؟ | zəʿma ġādi tbəddəl ši ḥāja? | Denk je dat het iets uitmaakt?
نقطة بنقطة كايحمل الواد. ومن بعد كاين أتاي والمسمن! | nuqṭa b-nuqṭa kayḥməl l-wād. u mən bəʿd kāyn ʾatāy u l-msəmmən! | Vele kleintjes maken een grote. En na afloop is er thee met msemen!
آه، علاش ما قلتيهاش من الأول؟ أنا جاي! | āh, ʿlāš ma qəltīhāš mən l-ʾuwwəl? āna jāy! | Ah, waarom zei je dat niet meteen? Ik kom!"""),
        letop("Dunne plastic zakjes zijn in Marokko sinds 2016 verboden. Op de souk krijg je een stoffen tasje. Het oude woord «ميكة» leeft nog wel.")),
]
oef = [
    ("Woorden herkennen", [
        ko(MC, "بيئة | milieu\nتلوث | vervuiling\nمناخ | klimaat\nنفايات | afval\nطاقة | energie"),
        ko(MC, "كانضيع | ik verspil\nكانغرس | ik plant\nمتطوع | vrijwilliger\nحملة | campagne, actie\nالأرض | de aarde"),
        lu(MC, "قبل ما يفوت الفوت", "Wat hoor je?", ["voordat het te laat is", "nadat het gebeurd is", "over tien jaar"], "*Voordat het voorbijgaat voorbijgaat.*"),
        mk(MC, "Marokko heeft veel zon. Welke energie past daarbij?", ["الطاقة الشمسية", "المازوط", "النفايات"], "Zonne-energie.", x="الطاقة الشمسية"),
    ]),
    ("Voorspellen", [
        iv(MC, "إلا ___ هاكا، غادي نندمو.", "Als we zo doorgaan, krijgen we spijt.", ["بقينا", "نبقاو", "كانبقاو"], "«إلا» + verleden.", x="إلا بقينا هاكا"),
        iv(MC, "يمكن الحرارة ___ كتر.", "Misschien stijgt de temperatuur meer.", ["تطلع", "طلعات", "كاتطلع"], "Twijfel: kaal.", x="حرارة"),
        iv(MC, "من هنا ___ خمس سنين، غادي نكونو كلنا بالبيسكليت.", "Over vijf jaar zitten we allemaal op de fiets.", ["ل", "ف", "على"], "*Van hier tot*.", x="من هنا لعشر سنين"),
        mk(MC, "Welke zin klinkt het zekerst?", ["أكيد غادي توقع", "يمكن توقع", "ما كانضنش توقع"], "100%.", x="أكيد"),
        mk(MC, "Hoe krijg je mensen het best mee?", ["يالاه نبداو", "خاصكم تبداو", "علاش ما بديتوش؟"], "*Wij*: de uitgestoken hand."),
        vh(MC, "Zet «حافظ» (beschermen) in de toekomst:", "hafed", "ana nti hna", "*ġādi nḥāfəḍ, tḥāfḍi, nḥāfḍu*.", tijd="toekomst"),
    ]),
    ("Zinnen bouwen", [
        od(MC, "We moeten de aarde beschermen voor de volgende generatie.", "خاصنا نحافظو على الأرض على ود الجيل الجاي.", "«نحافظو على» + «على ود»."),
        od(MC, "Draai de kraan dicht, je verspilt water!", "سد الروبيني، راك كاتضيع الما!", "«راك»: nadruk."),
        lu(MC, "كايتوقعو جفاف كبير هاد العام", "Wat verwachten ze?", ["grote droogte", "veel regen", "een goede oogst"], "*jafāf*: droogte."),
    ]),
    ("Vertalen", [
        an(MC, "إلا كل واحد غرس شجرة، المدينة غادي تولي خضرا.", "īla kul wāḥəd ġrəs šəjra, l-mdīna ġādi twəlli xəḍra.", ["als {iedereen/ieder} een boom {plant/zou planten}{,/} {wordt de stad/zal de stad} groen{/ worden}", "als {iedereen/ieder} een boom plant{,/} gaat de stad groen worden"], "Voorwaarde + gevolg.", x="كانغرس"),
        an(MC, "ما تعطينيش الساشي، عندي القفة ديالي.", "ma təʿṭīnīš s-sāši, ʿəndi l-quffa dyāli.", ["{geef me geen/ik hoef geen/doe maar geen} {plastic zak/plastic zakje/zak/zakje/plastic tasje/tasje}{,/} ik heb mijn eigen {mand/tas/boodschappenmand/boodschappentas}", "geef me geen {plastic zak/zakje/tasje}{,/} ik heb mijn {mand/tas} {bij me/zelf}"], "Handig op de souk.", x="ساشي"),
        na(MC, "Als we zo doorgaan, raakt het water op.", "إلا بقينا هاكا{،/} الما غادي {يسالي/يتقادا/يكمل}", "*īla bqīna hāka, l-ma ġādi ysāli*.", x="إلا بقينا هاكا"),
        na(MC, "Wij moeten het milieu beschermen.", "خاصنا نحافظو على البيئة", "*xəṣṣna nḥāfḍu ʿla l-bīʾa*.", x="بيئة"),
        na(MC, "voordat het te laat is", "قبل ما {يفوت الفوت/يفوت الوقت/يفوت الحال}", "*qbəl ma yfūt l-fūt*.", x="قبل ما يفوت الفوت"),
    ]),
    ("Zelf spreken", [spreek(MC, "Houd hardop een toespraak van twee minuten over iets wat je in je buurt wilt veranderen. Gebruik de vier stappen: nu, als we zo doorgaan, het gevolg, de oplossing. Eindig met een oproep.",
        """ف الحومة ديالنا، كلشي كايمشي بالطوموبيل، تا للحانوت. | f l-ḥuma dyālna, kulši kaymši b ṭ-ṭumubīl, ta l-l-ḥānūt. | In onze buurt gaat iedereen met de auto, zelfs naar de winkel.
إلا بقينا هاكا، ولادنا ما غاديش يلعبو برا. يالاه نبداو بنهار واحد ف السيمانة! | īla bqīna hāka, wlādna ma ġādīš yləʿbu bərra. yaḷḷāh nəbdāw b-nhār wāḥəd f s-sīmāna! | Als we zo doorgaan, spelen onze kinderen niet meer buiten. Laten we beginnen met één dag in de week!""",
        ["Ik gebruikte de vier stappen in volgorde.", "Ik gebruikte *īla bqīna hāka*.", "Ik gaf aan hoe zeker ik was.", "Ik eindigde met *yaḷḷāh n-*."],
        "Doe zelf één kleine actie deze week en vertel erover in het Darija. Woorden zijn mooi, daden tellen.")]),
]
toets = [
    ko(MC, "پلاستيك | plastic\nحرارة | temperatuur, hitte\nالجيل الجاي | de volgende generatie\nكايتوقعو | ze verwachten\nكانقتاصد ف | ik ben zuinig met"),
    mk(MC, "Welke stap maakt duidelijk dat er nog een keuze is?", ["إلا بقينا هاكا", "أكيد غادي توقع", "فات الفوت"], "De scharnier.", x="إلا بقينا هاكا"),
    mk(MC, "Wat betekent «من هنا لعام»?", ["over een jaar", "een jaar geleden", "al een jaar"], "*Van hier tot een jaar.*", x="من هنا لعشر سنين"),
    mk(MC, "Welke vorm hoort bij twijfel?", ["de kale vorm", "«غادي»", "de verleden tijd"], "«يمكن توقع».", x="يمكن"),
    mk(MC, "Wat doe je met een kraan die lekt?", ["كاتضيع الما إلا ما صاوبتيهاش", "كاتغرس الما", "كاتصوت على الما"], "Water verspillen.", x="كانضيع"),
    lu(MC, "المتطوعين غرسو ميات شجرة ف الغابة", "Wat deden de vrijwilligers?", ["honderd bomen planten", "het bos schoonmaken", "honderd bomen kappen"], "*ġərsu myāt šəjra*."),
    lu(MC, "ما كانضنش المناخ غادي يتحسن بوحدو", "Wat denkt deze persoon?", ["Het klimaat herstelt niet vanzelf.", "Het klimaat herstelt vanzelf.", "Er is niets aan de hand."], "*b-wəḥdu*: vanzelf."),
    iv(MC, "خاصنا نقتاصدو ___ الضو.", "We moeten zuinig zijn met stroom.", ["ف", "على", "ب"], "«كانقتاصد ف».", x="كانقتاصد ف"),
    iv(MC, "حافظو ___ البحر!", "Bescherm de zee!", ["على", "ف", "من"], "«كانحافظ على».", x="كانحافظ على"),
    od(MC, "Als we nu niet beginnen, krijgen we later spijt.", "إلا ما بديناش دابا، غادي نندمو من بعد.", "«إلا ما … ش».", ["غادي نندمو من بعد إلا ما بديناش دابا،"]),
    an(MC, "التلوث ف المدينة ولى خطر على الصحة.", "t-talawwut f l-mdīna wəlla xaṭar ʿla ṣ-ṣəḥḥa.", ["de {vervuiling/luchtvervuiling} in de stad is {een gevaar/gevaarlijk} voor {de/je/onze} gezondheid geworden", "de {vervuiling/luchtvervuiling} in de stad werd {een gevaar/gevaarlijk} voor de gezondheid"], "«ولى»: geworden.", x="تلوث"),
    na(MC, "Laten we een boom planten!", "{يالاه/أجي/أجيو} نغرسو {شي /واحد ال/}شجرة", "*yaḷḷāh nġərsu šəjra!*", x="كانغرس"),
    na(MC, "Verspil het water niet! (tegen een man)", "ما تضيعش الما", "*ma tḍəyyəʿš l-ma!*", x="كانضيع"),
]
les(2, 8, "L90", "Het milieu en de toekomst", "Voorspellen en aansporen", ["vertellen wat er gebeurt als we zo doorgaan.", "aangeven hoe zeker je van iets bent.", "mensen aansporen om samen iets te doen."], wd, gr, oef, toets)

# ───────────────────────────── L91 ─────────────────────────────
wd = woorden(2, 8, "L91", """
كان خاصك | kān xəṣṣək | je had moeten | uitdrukking
ما كانش خاصك | ma kānš xəṣṣək | je had niet moeten | uitdrukking
كان ممكن | kān mumkin | het had gekund, je had kunnen | uitdrukking
حقك عليا | ḥəqqək ʿliya | je hebt gelijk, het is mijn schuld | uitdrukking | Letterlijk: *jouw recht rust op mij*.
كانعتاذر | kanʿtādər | ik bied mijn excuses aan | werkwoord | | كانعتذر
اعتذار | iʿtidār | excuses | zelfstandig naamwoord
العتاب | l-ʿtāb | het verwijt | zelfstandig naamwoord
ما قصدتش | ma qṣədtš | ik bedoelde het niet zo | uitdrukking
جرحتيني | jrəḥtīni | je hebt me gekwetst | werkwoord
هدن راسك | həddən rāsək | kalmeer | uitdrukking
كانشكي | kanški | ik klaag | werkwoord
شكاية | šikāya | klacht | zelfstandig naamwoord
كانقترح | kanqtarəḥ | ik stel voor | werkwoord
حل وسط | ḥəll wasaṭ | compromis | uitdrukking
كانتفاهمو | kantfāhmu | we komen eruit, we worden het eens | werkwoord
اتفاق | ittifāq | afspraak, akkoord | zelfstandig naamwoord
نساو اللي فات | nsāw lli fāt | laten we het vergeten | uitdrukking
بيني وبينك | bīni u bīnək | tussen jou en mij | uitdrukking
سامحني | sāməḥni | vergeef me | werkwoord
السماح | s-smāḥ | vergeving | zelfstandig naamwoord
غلطت ف حقك | ġləṭt f ḥəqqək | ik heb je onrecht gedaan | uitdrukking
كاترفع صوتك | katərfəʿ ṣūtək | je verheft je stem | uitdrukking
""")
gr = [
    gram("Verwijt: je had moeten",
        vb("""كان خاصك تعيط ليا! | kān xəṣṣək tʿəyyəṭ liya! | Je had me moeten bellen!
ما كانش خاصني نقول هادشي. | ma kānš xəṣṣni nqūl hādši. | Ik had dat niet moeten zeggen."""),
        tabel(["Nu", "Toen (te laat)", "Nederlands"], [
            ["خاصك تجي|xəṣṣək tji", "كان خاصك تجي|kān xəṣṣək tji", "je had moeten komen"], ["ممكن تعاونني|mumkin tʿāwənni", "كان ممكن تعاونني|kān mumkin tʿāwənni", "je had me kunnen helpen"], ["ما خاصكش تكدب|ma xəṣṣəkš təkdəb", "ما كانش خاصك تكدب|ma kānš xəṣṣək təkdəb", "je had niet moeten liegen"]], [0, 1]),
        waarom("Je zet er alleen «كان» voor: de plicht verhuist naar het verleden, en de deur valt dicht. Het werkwoord erachter blijft kaal, want het is **nooit gebeurd**. «كان» blijft altijd mannelijk: niet *jij was*, maar *het was*.")),
    gram("Van verwijt naar gevoel",
        tabel(["Aanval", "Gevoel"], [
            ["نتا ديما معطل!|nta dīma mʿəṭṭəl!", "كانتقلق ملي كاتعطل|kantqəlləq məlli katʿəṭṭəl"], ["ما كاتسمعش ليا!|ma katsməʿš liya!", "كانحس براسي بوحدي|kanḥəss b-rāsi b-wəḥdi"], ["كدبتي عليا!|kdəbti ʿliya!", "جرحتيني ملي ما قلتيش الحق|jrəḥtīni məlli ma qəltīš l-ḥəqq"]], [0, 1]),
        waarom("Een zin met *jij* vraagt om een tegenaanval. Een zin met *ik voel* kan niemand tegenspreken. De bouw *ik* + gevoel + «ملي» + wat er gebeurde houdt het gesprek open. Dat werkt in het Nederlands, en net zo goed in het Darija.")),
    gram("Sorry zeggen in drie sterktes",
        tabel(["Hoe erg?", "Darija", "Antwoord"], [
            ["klein", "سمح ليا|sməḥ liya", "ماشي مشكل|māši muškil"], ["groter", "حقك عليا، ما قصدتش|ḥəqqək ʿliya, ma qṣədtš", "صافي، نساو اللي فات|ṣāfi, nsāw lli fāt"], ["ernstig", "غلطت ف حقك، سامحني|ġləṭt f ḥəqqək, sāməḥni", "الله يسامح|ḷḷāh ysāməḥ"]], [1, 2]),
        waarom("«حقك عليا» is het sterkste kleine zinnetje van het Darija: *jouw recht ligt bij mij*. Je geeft de ander gelijk **voordat** je iets uitlegt. Begin je met de uitleg, dan klinkt je excuus als een verdediging."),
        letop("«الله يسامح» kan *het is vergeven* betekenen, maar kortaf gezegd ook: *moge God het je vergeven, want ik doe het niet*. Luister naar de toon.")),
    gram("Gesprek: de vergeten verjaardag",
        vb("""كان خاصك غير تعيط ليا. دقيقة وحدة! | kān xəṣṣək ġīr tʿəyyəṭ liya. dqīqa wəḥda! | Je had me alleen maar hoeven bellen. Eén minuut!
كنت مشغول ف الخدمة… | kunt məšġūl f l-xədma… | Ik had het druk op het werk…
هادشي ماشي على العيد ميلاد. كانحس بلي ما كانهمكش. | hādši māši ʿla l-ʿīd mīlād. kanḥəss bəlli ma kanhəmməkš. | Het gaat niet om de verjaardag. Ik heb het gevoel dat ik je niets doe.
عندك الحق. حقك عليا. ما كانش خاصني ننسا. | ʿəndək l-ḥəqq. ḥəqqək ʿliya. ma kānš xəṣṣni nənsa. | Je hebt gelijk. Het is mijn schuld. Ik had het niet mogen vergeten.
صافي… ولكن العام الجاي؟ | ṣāfi… walākin l-ʿām j-jāy? | Goed dan… maar volgend jaar?
كانقترح عليك حاجة: نخرجو اليوم، وأنا اللي غادي نخلص! | kanqtarəḥ ʿlīk ḥāja: nxərju l-yūm, u āna lli ġādi nxəlləṣ! | Ik stel iets voor: we gaan vandaag uit en ik betaal!"""),
        letop("Let op de volgorde: gelijk geven, schuld nemen, dan pas voorstellen. Draai je dat om, dan begint de ruzie opnieuw.")),
]
oef = [
    ("Woorden herkennen", [
        ko(CO, "اعتذار | excuses\nشكاية | klacht\nاتفاق | afspraak, akkoord\nحل وسط | compromis\nسوء تفاهم | misverstand"),
        ko(CO, "حقك عليا | je hebt gelijk, het is mijn schuld\nما قصدتش | ik bedoelde het niet zo\nهدن راسك | kalmeer\nسامحني | vergeef me\nنساو اللي فات | laten we het vergeten"),
        lu(CO, "كان خاصك تقولها ليا", "Wat hoor je?", ["Je had het me moeten zeggen.", "Je moet het me zeggen.", "Je hoeft het me niet te zeggen."], "*kān xəṣṣək*: te laat."),
        mk(CO, "Je hebt per ongeluk iets kwetsends gezegd. Wat zeg je?", ["ما قصدتش", "كان خاصك", "عندي شكاية"], "*Zo bedoelde ik het niet.*", x="ما قصدتش"),
    ]),
    ("Verwijt en spijt", [
        iv(CO, "كان خاصني ___ بكري.", "Ik had vroeg moeten opstaan.", ["نفيق", "فقت", "كانفيق"], "Kaal: het is niet gebeurd.", x="كان خاصك"),
        iv(CO, "ما ___ خاصكم تخليوها بوحدها.", "Jullie hadden haar niet alleen moeten laten.", ["كانش", "كنتوش", "كاينش"], "Altijd «كان».", x="ما كانش خاصك"),
        iv(CO, "___ غير سمعت ليك!", "Had ik maar naar je geluisterd!", ["كون", "إلا", "كان"], "Spijt: «كون غير».", x="كون غير"),
        mk(CO, "Welke zin houdt het gesprek open?", ["كانتقلق ملي ما كاتجاوبش", "نتا ديما كاتنسا!", "ما كاتفهم والو!"], "*Ik* + gevoel."),
        mk(CO, "Wat zeg je **eerst** bij een goed excuus?", ["حقك عليا", "كنت مشغول", "حتى نتا غلطتي"], "Eerst gelijk geven.", x="حقك عليا"),
        vt(CO, "Zet «سامح» (vergeven) in de verleden tijd:", "sameh", "ana hiya huma", "*sāməḥt, sāmḥat, sāmḥu*."),
    ]),
    ("Zinnen bouwen", [
        od(CO, "Het was maar een misverstand, laten we het vergeten.", "كان غير سوء تفاهم، نساو اللي فات.", "«غير»: maar."),
        od(CO, "Je had me kunnen helpen, maar je bleef zitten.", "كان ممكن تعاونني، ولكن بقيتي گالس.", "«كان ممكن» + kaal."),
        lu(CO, "ما ترفعش صوتك، أنا كانسمعك", "Wat vraagt deze persoon?", ["om niet te schreeuwen", "om harder te praten", "om te luisteren"], "*ma tərfəʿš ṣūtək*."),
    ]),
    ("Vertalen", [
        an(CO, "بيني وبينك، حتى أنا غلطت.", "bīni u bīnək, ḥtta āna ġləṭt.", ["{tussen jou en mij/onder ons} {gezegd/ }{,/} {ik zat ook fout/ook ik zat fout/ik was ook fout/ik heb ook een fout gemaakt/ik heb ook fouten gemaakt/ik maakte ook een fout/ik had het ook mis}"], "Een mooie opening.", x="بيني وبينك"),
        an(CO, "كانقترح عليكم حل وسط.", "kanqtarəḥ ʿlīkum ḥəll wasaṭ.", ["ik stel {jullie /}een {compromis/tussenoplossing/middenweg} voor", "ik stel een {compromis/tussenoplossing/middenweg} aan jullie voor"], "«كانقترح على»: voorstellen aan.", x="حل وسط"),
        na(CO, "Je had moeten komen. (tegen een man)", "كان خاصك تجي", "*kān xəṣṣək tji*.", x="كان خاصك"),
        na(CO, "Het spijt me, het is mijn schuld. (tegen een man)", "{سمح ليا/سامحني}{،/} {حقك عليا/أنا الغالط/أنا اللي غلطت/أنا غلطت}", "*sməḥ liya, ḥəqqək ʿliya*.", x="حقك عليا"),
        na(CO, "Ik had dat niet moeten zeggen.", "ما كانش خاصني {نقولها/نقول هادشي/نقول داكشي}", "*ma kānš xəṣṣni nqūlha*.", x="ما كانش خاصك"),
    ]),
    ("Zelf spreken", [spreek(CO, "Speel hardop een conflict met twee stemmen (een geleende auto met een deuk, een vergeten afspraak, lawaai bij de buren). Doorloop zes stappen: klacht, gevoel, luisteren, sorry, voorstel, akkoord.",
        """تقلقت ملي لقيت الطوموبيل مضروبة. كان خاصك تقولها ليا. | tqəlləqt məlli lqīt ṭ-ṭumubīl məḍrūba. kān xəṣṣək tqūlha liya. | Ik was van streek toen ik de deuk in de auto zag. Je had het me moeten zeggen.
حقك عليا، خفت منك. كانقترح نخلص الطوليي. | ḥəqqək ʿliya, xəft mənnək. kanqtarəḥ nxəlləṣ ṭ-ṭulyi. | Je hebt gelijk, ik was bang voor je. Ik stel voor dat ik de plaatwerker betaal.""",
        ["Ik gebruikte *kān xəṣṣək* en *ma kānš xəṣṣni*.", "Ik zei minstens één keer *ik voel* in plaats van *jij bent*.", "Het excuus kwam vóór de uitleg.", "Het eindigde met een voorstel en een akkoord."],
        "Denk aan een echte kleine ruzie van vroeger. Speel hem opnieuw, nu met een goed einde.")]),
]
toets = [
    ko(CO, "كانعتاذر | ik bied mijn excuses aan\nكانقترح | ik stel voor\nكانشكي | ik klaag\nجرحتيني | je hebt me gekwetst\nالسماح | vergeving"),
    mk(CO, "Wat doet «كان» voor «خاصك»?", ["het verhuist de plicht naar het verleden", "het maakt er een vraag van", "het maakt het beleefder"], "*Je had moeten.*", x="كان خاصك"),
    mk(CO, "Wat betekent «كان ممكن تسول»?", ["Je had het kunnen vragen.", "Je kunt het vragen.", "Je hebt het gevraagd."], "Gemiste kans.", x="كان ممكن"),
    mk(CO, "Welk excuus is het sterkst?", ["غلطت ف حقك، سامحني", "سمح ليا", "ماشي مشكل"], "Voor iets ernstigs.", x="غلطت ف حقك"),
    mk(CO, "Iemand biedt een middenweg aan. Hoe heet dat?", ["حل وسط", "سوء تفاهم", "شكاية"], "Compromis.", x="حل وسط"),
    lu(CO, "صافي، ما كاين مشكل بيني وبينك", "Hoe eindigt het conflict?", ["Het is goed tussen hen.", "Ze praten niet meer.", "Hij dient een klacht in."], "*ma kāyn muškil*."),
    lu(CO, "بغيت ندير شكاية على الصداع", "Waarover klaagt deze persoon?", ["over het lawaai", "over de rekening", "over de geur"], "*ṣ-ṣdāʿ*."),
    iv(CO, "ما كانش خاصها ___.", "Zij had niet moeten liegen.", ["تكدب", "كدبات", "كاتكدب"], "Kaal, zij.", x="ما كانش خاصك"),
    iv(CO, "سامحني، ___ ف حقك.", "Vergeef me, ik heb je onrecht gedaan.", ["غلطت", "قصدت", "شكيت"], "*ġləṭt*.", x="غلطت ف حقك"),
    od(CO, "Als je het me had gezegd, had ik je geholpen.", "كون قلتيها ليا، كون عاونتك.", "Twee keer «كون».", ["كون عاونتك كون قلتيها ليا،"]),
    an(CO, "هدن راسك، وغادي نتفاهمو.", "həddən rāsək, u ġādi ntfāhmu.", ["{kalmeer/rustig/doe rustig/word rustig/kalm}{,/} {en /dan /}{we komen er wel uit/we komen er uit/we komen eruit/we komen er wel uit/komen we eruit/komen we er wel uit/we worden het eens/we worden het wel eens}", "kalmeer{,/} {en /}we {zullen/gaan} {eruit komen/het eens worden}"], "Eerst rust, dan praten.", x="هدن راسك"),
    na(CO, "Laten we het vergeten.", "{نساو اللي فات/ننساو اللي فات/ننساو هادشي}", "*nsāw lli fāt*.", x="نساو اللي فات"),
    na(CO, "Je had me kunnen bellen. (tegen een man)", "كان ممكن {تعيط ليا/تتاصل بيا}", "*kān mumkin tʿəyyəṭ liya*.", x="كان ممكن"),
]
les(2, 8, "L91", "Een conflict oplossen", "Klagen, sorry zeggen en eruit komen", ["zeggen wat iemand had moeten doen.", "een klacht vertellen zonder aan te vallen.", "sorry zeggen en een oplossing voorstellen."], wd, gr, oef, toets)

# ───────────────────────────── L92 ─────────────────────────────
wd = woorden(2, 8, "L92", """
كان يا ما كان | kān ya ma kān | er was eens | uitdrukking
حجاية | ḥjāya | volksverhaal, sprookje | zelfstandig naamwoord | | حجية
سلطان | səlṭān | sultan, koning | zelfstandig naamwoord
السلطانة | s-səlṭāna | de sultane, de koningin | zelfstandig naamwoord
مملكة | məmlaka | koninkrijk | zelfstandig naamwoord
غول | ġūl | reus, menseneter | zelfstandig naamwoord | Vrouw: «غولة» (*ġūla*).
ساحر | sāḥir | tovenaar | zelfstandig naamwoord
ديب | dīb | jakhals, wolf | zelfstandig naamwoord | In verhalen de slimmerik.
قنفود | qənfūd | egel | zelfstandig naamwoord | Kleiner, maar slimmer dan de jakhals.
جحا | jḥa | Jha, de bekende grapjas | eigennaam
كنز | kənz | schat | zelfstandig naamwoord
عفريت | ʿəfrīt | geest, kwelgeest | zelfstandig naamwoord
حيلة | ḥīla | list, truc | zelfstandig naamwoord
طماع | ṭəmmāʿ | hebberig | bijvoeglijk naamwoord
حكيم | ḥakīm | wijs, wijze | bijvoeglijk naamwoord
مسحور | məsḥūr | betoverd | bijvoeglijk naamwoord
وعدها | wʿədha | hij beloofde haar | werkwoord
نجا | nja | hij ontsnapte, hij werd gered | werkwoord
تخبع | txəbbəʿ | hij verstopte zich | werkwoord | | تخبى
تلف | tləf | hij verdwaalde | werkwoord
حتى لواحد النهار | ḥtta l-wāḥəd n-nhār | tot op een dag | uitdrukking
وف ديك الساعة | u f dīk s-sāʿa | en op dat moment | uitdrukking
وعاشو فرحانين | u ʿāšu fərḥānīn | en ze leefden gelukkig | uitdrukking
مشات خبيرتي مع الواد | mšāt xbīrti mʿa l-wād | en toen was het verhaaltje uit | uitdrukking | Slotformule. Letterlijk: *mijn verhaaltje ging met de rivier mee*.
""")
gr = [
    gram("Het skelet van een volksverhaal",
        tabel(["Deel", "Formule", "Werkwoordsvorm"], [
            ["opening", "كان يا ما كان|kān ya ma kān", "kān: er was"], ["hoe het altijd was", "كان كل نهار ك…|kān kul nhār ka-…", "kān + ka-"], ["de breuk", "حتى لواحد النهار|ḥtta l-wāḥəd n-nhār", "verleden"], ["de reeks", "مشا، شاف، هز|mša, šāf, həzz", "verleden, kort"], ["het slot", "وعاشو فرحانين|u ʿāšu fərḥānīn", "verleden"]], [1]),
        waarom("Een verteller op het plein *Jemaa el-Fna* heeft geen boek. De formules zijn zijn **trapleuning**, en die van zijn publiek: bij «حتى لواحد النهار» gaat iedereen rechtop zitten, want nu gebeurt het. Elke tijd die je leerde, heeft hier zijn vaste plek.")),
    gram("Spanning maken",
        vb("""مشا، مشا، مشا… حتى عيا. | mša, mša, mša… ḥtta ʿya. | Hij liep en liep en liep… tot hij moe was.
وهو ناعس، حل الشفار الباب. | u huwa nāʿəs, ḥəll š-šəffār l-bāb. | Terwijl hij sliep, deed de dief de deur open.
وشنو لقا؟ والو! | u šnu lqa? wālu! | En wat vond hij? Niets!"""),
        tekst("Drie trucs: **herhalen** (het duurt lang), **u huwa + deelwoord** (terwijl), **zelf een vraag stellen** en even wachten."),
        waarom("Een verhaal leeft van wat de luisteraar **nog niet** weet. Herhaling rekt de tijd, een vraag opent een gat, een stilte houdt het open. Dit is geen versiering: het is het verschil tussen een verslag en een verhaal.")),
    gram("Verhaal: de jakhals, de egel en de put",
        vb("""كان يا ما كان، واحد الديب وواحد القنفود. الديب كان كبير وطماع، والقنفود صغيور وحكيم. | kān ya ma kān, wāḥəd d-dīb u wāḥəd l-qənfūd. d-dīb kān kbīr u ṭəmmāʿ, u l-qənfūd ṣġīwər u ḥakīm. | Er waren eens een jakhals en een egel. De jakhals was groot en hebberig, de egel klein en wijs.
كل نهار كانو كايقلبو على الما. حتى لواحد النهار، طاح القنفود ف البير. | kul nhār kānu kayqəllbu ʿla l-ma. ḥtta l-wāḥəd n-nhār, ṭāḥ l-qənfūd f l-bīr. | Elke dag zochten ze naar water. Tot op een dag de egel in de put viel.
سولو الديب: شنو كاين لتحت؟ — كاين الما، والقمرة اللي كاتشبه للجبن! | səwwlu d-dīb: šnu kāyn l-təḥt? — kāyn l-ma, u l-gəmra lli katšbəh l-j-jbən! | De jakhals vroeg hem: wat is er beneden? — Er is water, en een maan die op kaas lijkt!
الديب ما تسناش. ركب ف السطل الآخر وهبط. | d-dīb ma tsənnāš. rkəb f s-sṭəl l-āxur u hbəṭ. | De jakhals wachtte niet. Hij stapte in de andere emmer en ging naar beneden.
وملي هبط الديب، طلع القنفود! | u məlli hbəṭ d-dīb, ṭləʿ l-qənfūd! | En toen de jakhals zakte, ging de egel omhoog!
قال ليه القنفود: هاكدا هي الدنيا، واحد طالع وواحد هابط! ومشات خبيرتي مع الواد. | qāl līh l-qənfūd: hākda hiya d-dənya, wāḥəd ṭāləʿ u wāḥəd hābəṭ! u mšāt xbīrti mʿa l-wād. | De egel zei: zo is de wereld, de een gaat omhoog en de ander omlaag! En toen was het verhaaltje uit."""),
        waarom("De put heeft twee emmers aan één touw: gaat de ene omlaag, dan komt de andere omhoog. In Marokkaanse verhalen wint de **kleinste**, niet de sterkste. Kinderen leren zo dat verstand meer waard is dan spieren.")),
    gram("Navertellen: kort, dan lang",
        vb("""الحكاية على واحد الديب طماع دار ليه القنفود واحد الحيلة. | l-ḥikāya ʿla wāḥəd d-dīb ṭəmmāʿ, dār līh l-qənfūd wāḥəd l-ḥīla. | Het verhaal gaat over een hebberige jakhals die door een egel wordt beetgenomen."""),
        tekst("**Eerst in één zin** (waar gaat het over?), **dan in vijf** (opening, gewoonte, breuk, reeks, slot), **dan pas lang**, met stemmen en spanning."),
        waarom("Wie meteen lang vertelt, verdwaalt in de details. Met de zin van één regel in je hoofd weet je steeds waar je heen moet. Zo onthouden vertellers honderden verhalen: niet de woorden, maar het skelet."),
        letop("Verhalen van «جحا» zijn kort en grappig. Vraag een Marokkaan naar zijn favoriete Jha-grap; iedereen heeft er een.")),
]
oef = [
    ("Woorden herkennen", [
        ko(VV, "سلطان | sultan, koning\nقصر | paleis\nغول | reus\nكنز | schat\nشفار | dief"),
        ko(VV, "ديب | jakhals\nقنفود | egel\nحيلة | list\nطماع | hebberig\nحكيم | wijs"),
        lu(VV, "كان يا ما كان", "Wat komt er nu?", ["een sprookje", "het journaal", "een recept"], "*Er was eens.*"),
        mk(VV, "Bij welke formule verandert alles in het verhaal?", ["حتى لواحد النهار", "كان يا ما كان", "وعاشو فرحانين"], "De breuk.", x="حتى لواحد النهار"),
    ]),
    ("Het verhaal begrijpen", [
        mk(VV, "Waarom ging de jakhals de put in?", ["Hij dacht dat er kaas lag.", "Hij wilde de egel redden.", "Hij viel erin."], "De maan leek op kaas.", x="ديب"),
        mk(VV, "Hoe kwam de egel omhoog?", ["De jakhals zakte in de andere emmer.", "De jakhals trok hem omhoog.", "Hij klom langs het touw."], "Twee emmers, één touw.", x="سطل"),
        mk(VV, "Wat is de les van het verhaal?", ["Verstand is meer waard dan kracht.", "Ga nooit alleen naar een put.", "Kaas is slecht voor je."], "De kleinste wint.", x="حكيم"),
        iv(VV, "الديب والقنفود ___ كايقلبو على الما كل نهار.", "De jakhals en de egel zochten elke dag naar water.", ["كانو", "كان", "كاينين"], "Gewoonte: *kānu ka-*.", x="قنفود"),
        iv(VV, "حتى لواحد النهار، ___ القنفود ف البير.", "Tot op een dag de egel in de put viel.", ["طاح", "كايطيح", "يطيح"], "De breuk: verleden.", x="حتى لواحد النهار"),
        iv(VV, "___ ناعس، دخل الغول.", "Terwijl hij sliep, kwam de reus binnen.", ["وهو", "باش هو", "بلي هو"], "«وهو» + deelwoord: terwijl.", x="غول"),
    ]),
    ("Zinnen bouwen", [
        od(VV, "De sultan had een dochter die nooit lachte.", "السلطان كانت عندو بنت عمرها ما ضحكات.", "Onbekend: zonder «اللي»."),
        od(VV, "Ze vond de schat die de tovenaar had verstopt.", "لقات الكنز اللي خبع الساحر.", "«اللي»: die."),
        lu(VV, "هرب الشفار وتخبع ف الغابة", "Wat deed de dief?", ["vluchten en zich verstoppen in het bos", "verdwalen in het bos", "de schat begraven in het bos"], "*hrəb u txəbbəʿ*."),
    ]),
    ("Vertalen", [
        an(VV, "وعدها السلطان بلي غادي يعطيها القصر.", "wʿədha s-səlṭān bəlli ġādi yʿəṭīha l-qṣər.", ["de {sultan/koning} beloofde haar dat hij {haar /}het paleis {zou geven/aan haar zou geven/ging geven}", "de {sultan/koning} beloofde haar {het paleis te geven/dat hij haar het paleis zou geven}"], "«بلي» + «غادي».", x="وعدها"),
        an(VV, "تلفو ف الغابة حتى طاح الليل.", "tləfu f l-ġāba ḥtta ṭāḥ l-līl.", ["{ze/zij} {verdwaalden/waren verdwaald/dwaalden} in het bos tot {de nacht viel/het donker werd/het nacht werd/de avond viel}"], "«حتى» + verleden.", x="تلف"),
        na(VV, "Er was eens een sultan.", "كان يا ما كان{،/} {/كان }واحد السلطان", "*kān ya ma kān, wāḥəd s-səlṭān*.", x="كان يا ما كان"),
        na(VV, "Tot op een dag de dief kwam.", "حتى لواحد النهار{،/} جا الشفار", "*ḥtta l-wāḥəd n-nhār, ja š-šəffār*.", x="شفار"),
        na(VV, "En ze leefden gelukkig.", "{وعاشو/عاشو} {فرحانين/ف التبات والنبات}", "*u ʿāšu fərḥānīn*.", x="وعاشو فرحانين"),
    ]),
    ("Zelf spreken", [spreek(VV, "Vertel het verhaal van de jakhals en de egel hardop na: eerst in één zin, dan in vijf zinnen, dan in drie minuten met stemmen, herhaling en stiltes. Vertel daarna een sprookje uit je eigen jeugd in het Darija.",
        """كان يا ما كان، واحد البنيتة كانت كاتلبس الحمر. حتى لواحد النهار، قالت ليها مها: سيري عند جداتك. | kān ya ma kān, wāḥəd l-bnīta kānət katləbs l-ḥmər. ḥtta l-wāḥəd n-nhār, qālət līha mmha: sīri ʿənd jəddātək. | Er was eens een meisje dat altijd rood droeg. Tot haar moeder op een dag zei: ga naar je oma.
وف ديك الساعة، شنو شافت؟ واحد الديب! | u f dīk s-sāʿa, šnu šāfət? wāḥəd d-dīb! | En wat zag ze op dat moment? Een wolf!""",
        ["Ik gebruikte de openings- en slotformule.", "De gewoonte stond in *kān ka-*, de breuk in het verleden.", "Ik gebruikte herhaling, een vraag en een stilte.", "Elk dier had een eigen stem."],
        "Lees het verhaal voor aan een kind. Dat is het eerlijkste publiek van de wereld.")]),
]
toets = [
    ko(VV, "حجاية | volksverhaal, sprookje\nساحر | tovenaar\nمسحور | betoverd\nجحا | Jha, de bekende grapjas\nالسلطانة | de koningin"),
    mk(VV, "In welke volgorde staat het skelet?", ["opening, gewoonte, breuk, reeks, slot", "opening, breuk, gewoonte, slot, reeks", "gewoonte, opening, reeks, breuk, slot"], "Vijf delen."),
    mk(VV, "Welke vorm hoort bij *hoe het altijd was*?", ["«كان» + *ka-*", "de kale vorm", "«غادي»"], "Gewoonte van vroeger."),
    mk(VV, "Welke zin maakt spanning?", ["وشنو لقا؟… والو!", "ما لقا والو", "قال ليا بلي ما لقا والو"], "Vraag en stilte."),
    mk(VV, "Wat zeg je helemaal aan het eind?", ["مشات خبيرتي مع الواد", "حتى لواحد النهار", "كان يا ما كان"], "De slotformule.", x="مشات خبيرتي مع الواد"),
    lu(VV, "الغولة كانت ساكنة ف قصر مسحور", "Waar woonde de reuzin?", ["in een betoverd paleis", "in een donker bos", "in een diepe put"], "*qṣər məsḥūr*."),
    lu(VV, "دار جحا الحيلة على الشفار", "Wat deed Jha?", ["de dief beetnemen", "de dief helpen", "voor de dief vluchten"], "*dār l-ḥīla ʿla*."),
    iv(VV, "بقا كايمشي حتى ___.", "Hij bleef lopen tot hij verdwaalde.", ["تلف", "يتلف", "كايتلف"], "Al gebeurd: verleden.", x="تلف"),
    iv(VV, "السلطان ___ الراجل الحكيم الكنز.", "De sultan gaf de wijze man de schat.", ["عطا", "خدا", "تلف"], "Hij gaf.", x="كنز"),
    vt(VV, "Zet «هرب» (vluchten) in de verleden tijd:", "hreb", "ana hiya huma", "*hrəbt, hərbat, hərbu*."),
    od(VV, "Terwijl de reus sliep, vluchtte het meisje.", "والغول ناعس، هربات البنت.", "«و» + deelwoord: terwijl.", ["هربات البنت والغول ناعس،"]),
    an(VV, "اللي طماع كايخسر كلشي.", "lli ṭəmmāʿ kayxsər kulši.", ["wie {hebberig/hebzuchtig/inhalig/gierig} is{,/} {verliest/raakt} alles{/ kwijt}"], "«اللي»: wie.", x="طماع"),
    na(VV, "Er was eens een egel.", "كان يا ما كان{،/} {/كان }واحد القنفود", "*kān ya ma kān, wāḥəd l-qənfūd*.", x="قنفود"),
]
les(2, 8, "L92", "Een volksverhaal", "De jakhals, de egel en de put", ["een volksverhaal lezen en begrijpen.", "het verhaal navertellen met de vaste formules.", "spanning maken met herhaling, vragen en stilte."], wd, gr, oef, toets)

# ───────────────────────────── H23 ─────────────────────────────
gr = [
    gram("Overzicht: vier soorten 'als'",
        tabel(["Soort", "Darija", "Nederlands"], [
            ["kan nog", "إلا بقينا هاكا…|īla bqīna hāka…", "als we zo doorgaan"], ["droom", "كون كنت سلطان…|kūn kunt səlṭān…", "als ik sultan was"], ["verwijt", "كان خاصك تسمع|kān xəṣṣək tsməʿ", "je had moeten luisteren"], ["spijt", "كون غير سمعت|kūn ġīr sməʿt", "had ik maar geluisterd"]], [1]),
        waarom("Bij de eerste staat de deur nog open. Bij de tweede was hij er nooit. Bij de derde en vierde is hij dichtgevallen: bij het verwijt door **jou**, bij spijt door **mij**. Kies dus eerst de deur en dan de zin.")),
    gram("Overzicht: vier vertellers, één gebeurtenis",
        tabel(["Verteller", "Zo klinkt het"], [
            ["nieuwslezer", "حسب المصادر، تسدات المدرسة|ḥasaba l-maṣādir, tsəddat l-mədrāsa"], ["buurvrouw", "قالك المدرسة تسدات!|qāllək l-mədrāsa tsəddat!"], ["boze ouder", "كان خاصهم يعلمونا!|kān xəṣṣhum yʿəlmuna!"], ["verteller", "حتى لواحد النهار، لقاو المدرسة مسدودة|ḥtta l-wāḥəd n-nhār, lqāw l-mədrāsa məsdūda"]], [1]),
        waarom("De feiten zijn gelijk: de school is dicht. Het **soort tekst** bepaalt je woorden. Op B1 kun je van de ene naar de andere wisselen. Oefen het met één klein voorval en vier petten.")),
    gram("Een volledig gesprek",
        vb("""سمعتي؟ بغاو يقطعو الشجر د الجردة! | sməʿti? bġāw yqəṭṭʿu š-šjər d j-jərda! | Heb je het gehoord? Ze willen de bomen in het park kappen!
حسب من؟ راه كاينين بزاف د الخبار الكاذبة. | ḥasaba mən? rāh kāynīn bəzzāf d l-xbār l-kādiba. | Volgens wie? Er is veel nepnieuws, hoor.
حسب الجمعية د الحومة. كان خاصهم يسولونا! | ḥasaba j-jamʿiyya d l-ḥuma. kān xəṣṣhum ysəwwlūna! | Volgens de buurtvereniging. Ze hadden het ons moeten vragen!
هدن راسك. إلا بقينا غير كانغوتو، ما غادي يتبدل والو. | həddən rāsək. īla bqīna ġīr kanġəwwtu, ma ġādi ytbəddəl wālu. | Rustig. Als we alleen maar blijven schreeuwen, verandert er niets.
وشنو كاتقترح؟ | u šnu katqtarəḥ? | En wat stel jij voor?
نمشيو عندهم بحل وسط: يخليو الشجر الكبير، ونغرسو معاهم الصغير. | nmšīw ʿəndhum b-ḥəll wasaṭ: yxəlliw š-šjər l-kbīr, u nġərsu mʿāhum ṣ-ṣġīr. | We gaan naar ze toe met een compromis: zij laten de grote bomen staan en wij planten samen de kleine."""),
        letop("Nieuws, bron, verwijt, voorwaarde en voorstel in zes zinnen: dit is een echt B1-gesprek.")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "حكومة | regering\nبيئة | milieu\nاعتذار | excuses\nحيلة | list\nمظاهرة | demonstratie"),
        ko(V, "كانضيع | ik verspil\nكانصوت | ik stem\nكانقترح | ik stel voor\nكانغرس | ik plant\nهرب | hij vluchtte"),
        lu(CO, "ما كانش خاصكم تمشيو بلا ما تقولوها ليا", "Wat hoor je?", ["Jullie hadden niet moeten gaan zonder het me te zeggen.", "Jullie moeten het me zeggen als jullie gaan.", "Jullie hadden met mij moeten gaan."], "Verwijt + *bla ma*."),
        mk(V, "Welk woord hoort bij een sprookje?", ["الغول", "البرلمان", "النفايات"], "De reus.", x="غول"),
    ]),
    ("Welke deur?", [
        iv(MC, "إلا ___ الما، غادي نندمو.", "Als we het water verspillen, krijgen we spijt.", ["ضيعنا", "نضيعو", "كون ضيعنا"], "Kan nog: «إلا» + verleden.", x="كانضيع"),
        iv(ZO, "كون كنت وزير، كون ___ القانون.", "Als ik minister was, zou ik de wet veranderen.", ["بدلت", "نبدل", "كانبدل"], "Droom: «كون» + verleden.", x="وزير"),
        iv(CO, "كان خاصهم ___ الناس.", "Ze hadden de mensen moeten helpen.", ["يعاونو", "عاونو", "كايعاونو"], "Verwijt: kaal.", x="كان خاصك"),
        mk(NI, "Welke zin zou een nieuwslezer zeggen?", ["علنات الحكومة على حملة جديدة", "قالك دارو شي حاجة جديدة!", "كان يا ما كان، واحد الحكومة"], "Nieuwstaal.", x="علنات"),
        mk(VV, "Wat past er na «كان كل نهار…»?", ["كايمشي للبير", "مشا للبير", "يمشي للبير"], "Gewoonte.", x="كان يا ما كان"),
    ]),
    ("Zinnen bouwen", [
        od(CO, "Ik bied mijn excuses aan, het was een misverstand.", "كانعتاذر، كان سوء تفاهم.", "Excuus + uitleg.", ["كان سوء تفاهم. كانعتاذر،"]),
        od(NI, "Volgens de krant raakte er niemand gewond.", "حسب الجريدة، حتى واحد ما تجرح.", "«حتى واحد ما».", ["حتى واحد ما تجرح حسب الجريدة،"]),
        lu(MC, "من هنا لعام، الحومة غادي تولي خضرا", "Wanneer is de buurt groen?", ["over een jaar", "over een maand", "sinds een jaar"], "*mən hna l-ʿām*."),
    ]),
    ("Vertalen", [
        an(VV, "الحكيم قال ليهم: اللي ما كايسمعش، كايتلف.", "l-ḥakīm qāl līhum: lli ma kaysməʿš, kaytləf.", ["de {wijze/wijze man} zei {tegen hen/hun/tegen ze}{:/} wie niet luistert{,/} {verdwaalt/raakt de weg kwijt}"], "«اللي»: wie.", x="حكيم"),
        an(CO, "كان ممكن نلقاو حل بلا صداع.", "kān mumkin nəlqāw ḥəll bla ṣdāʿ.", ["we hadden {een oplossing kunnen vinden zonder ruzie/zonder ruzie een oplossing kunnen vinden/een oplossing kunnen vinden zonder lawaai/zonder herrie een oplossing kunnen vinden/een oplossing kunnen vinden zonder herrie}"], "«صداع»: ook ruzie, gedoe.", x="كان ممكن"),
        na(CO, "Ik had moeten luisteren.", "كان خاصني نسمع", "*kān xəṣṣni nəsməʿ*.", x="كان خاصك"),
        na(NI, "De regering zei dat de wet verandert.", "الحكومة {قالت/علنات} {بلي/باللي} القانون {غادي يتبدل/كايتبدل}", "*l-ḥukūma qālət bəlli l-qānūn ġādi ytbəddəl*.", x="حكومة"),
        na(MC, "Laten we beginnen voordat het te laat is.", "يالاه نبداو قبل ما {يفوت الفوت/يفوت الوقت/يفوت الحال}", "*yaḷḷāh nəbdāw qbəl ma yfūt l-fūt*.", x="قبل ما يفوت الفوت"),
    ]),
    ("Zelf spreken", [spreek(VE, "Neem één klein voorval (een boom viel om, een hond liep weg). Vertel het hardop vier keer: als nieuwslezer, als roddelende buurvrouw, als boze bewoner die een oplossing zoekt, en als sprookjesverteller.",
        """طاحت شجرة ف وسط المدينة. حسب البوليس، ما كاينينش الضحايا. | ṭāḥət šəjra f wəsṭ l-mdīna. ḥasaba l-būlīs, ma kāynīnš ḍ-ḍaḥāya. | In het centrum is een boom omgevallen. Volgens de politie zijn er geen slachtoffers.
كان يا ما كان، واحد الشجرة قديمة عيات بالوقوف… | kān ya ma kān, wāḥəd š-šəjra qdīma ʿyāt b l-wqūf… | Er was eens een oude boom die moe was van het staan…""",
        ["De nieuwslezer gebruikte *ḥasaba* en een *t-*vorm.", "De buurvrouw gebruikte *qāllək* en *zəʿma*.", "De bewoner gebruikte *kān xəṣṣhum* en een voorstel.", "De verteller gebruikte de vaste formules."],
        "Neem de vier versies op. Hoor je zelf vier verschillende mensen? Dan ben je klaar voor de laatste rechte lijn.")]),
]
toets = [
    ko(V, "انتخابات | verkiezingen\nطاقة | energie\nحل وسط | compromis\nكنز | schat\nشكاية | klacht"),
    mk(CO, "Wat is het verschil tussen «كان خاصك تمشي» en «خاصك تمشي»?", ["bij de eerste is het te laat", "de eerste is beleefder", "er is geen verschil"], "*Had moeten* en *moet*.", x="كان خاصك"),
    mk(NI, "Zet om in huistaal: «ارتفاع الأسعار».", ["كلشي غلا", "كلشي رخص", "كلشي سالا"], "Prijsstijging."),
    mk(MC, "Je bent voor de helft zeker. Wat zeg je?", ["يمكن تصب الشتا", "أكيد غادي تصب", "ما غاديش تصب"], "50%.", x="يمكن"),
    mk(VV, "Welke zin is de breuk in het verhaal?", ["حتى لواحد النهار، جا الغول", "كانو كل نهار كايلعبو", "وعاشو فرحانين"], "Dan gebeurt het.", x="حتى لواحد النهار"),
    lu(NI, "المعلمين كايطالبو بقانون جديد", "Wie eisen een nieuwe wet?", ["de leraren", "de arbeiders", "de burgers"], "*l-mʿəllmīn*."),
    lu(CO, "حقك عليا، ما غاديش تعاود", "Wat belooft deze persoon?", ["Het gebeurt niet nog eens.", "Hij komt niet terug.", "Hij vertelt het niet door."], "*ma ġādīš tʿāwəd*."),
    iv(CO, "تقلقت ___ ما جاوبتينيش.", "Ik was van streek toen je me niet antwoordde.", ["ملي", "باش", "بلا ما"], "*Ik* + gevoel + «ملي»."),
    iv(VV, "الشفار ___ ورا الباب وتسنا.", "De dief verstopte zich achter de deur en wachtte.", ["تخبع", "كايتخبع", "يتخبع"], "De reeks: verleden.", x="تخبع"),
    vh(CO, "Vervoeg in het heden: «سامح» (vergeven)", "sameh", "ana hiya huma", "*kansāməḥ, katsāməḥ, kaysāmḥu*."),
    vv(CO, "Zeg \"… had moeten\":", [("ik", "كان خاصني", "kān xəṣṣni"), ("zij (één vrouw)", "كان خاصها", "kān xəṣṣha"), ("wij", "كان خاصنا", "kān xəṣṣna")], "«كان» blijft gelijk."),
    od(ZO, "Had ik maar niets gezegd!", "كون غير ما قلت والو!", "Spijt."),
    an(MC, "إلا بقاو كايقطعو الشجر، الحرارة غادي تطلع.", "īla bqāw kayqəṭṭʿu š-šjər, l-ḥarāra ġādi tṭləʿ.", ["als ze bomen blijven {kappen/omhakken}{,/} {stijgt de temperatuur/zal de temperatuur stijgen/gaat de temperatuur stijgen/gaat de temperatuur omhoog}", "als ze de bomen blijven {kappen/omhakken}{,/} {stijgt de temperatuur/zal de temperatuur stijgen/gaat de temperatuur stijgen/gaat de temperatuur omhoog}"], "«بقى» + *ka-*: blijven.", x="حرارة"),
    na(VV, "De jakhals is hebberig en de egel is wijs.", "الديب طماع والقنفود حكيم", "*d-dīb ṭəmmāʿ u l-qənfūd ḥakīm*.", x="ديب"),
]
les(2, 8, "H23", "Herhaling blok 23", "Nieuws, toekomst, conflict en verhaal", ["kiezen tussen voorwaarde, droom, verwijt en spijt.", "één gebeurtenis in vier stijlen vertellen.", "een probleem bespreken en een oplossing voorstellen."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 89 tot en met 92 in je flashcards.")
