"""Darija, jaar 1 periode 1 blok 1: L02, L03, L04 en H01 (L01 staat in p1_blok1.py).  Gebruik: py tools/darija/p1_blok1b.py"""
from dlib import *
tags(da_voornaamwoorden="Voornaamwoorden", da_naam="Je naam zeggen", da_herkomst="Herkomst en nationaliteit", da_zijn="Zinnen zonder ‘zijn’", da_geslacht="Mannelijk en vrouwelijk")
V, G, A, D, P, N, H, Z, F = "da-woorden", "da-groeten", "da-aanspreken", "da-gesprek", "da-voornaamwoorden", "da-naam", "da-herkomst", "da-zijn", "da-geslacht"

# ───────────────────────────── L02 ─────────────────────────────
wd = woorden(1, 1, "L02", """
أنا | āna | ik | voornaamwoord
نتا | nta | jij (tegen een man) | voornaamwoord | | أنتا;نت
نتي | nti | jij (tegen een vrouw) | voornaamwoord | | أنتي
هو | huwa | hij | voornaamwoord | | هوا
هي | hiya | zij (één vrouw) | voornaamwoord | | هيا
شنو | šnu | wat | vraagwoord | Ook «آشنو» (*āšnu*). | آشنو;اشنو
شكون | škūn | wie | vraagwoord
سميتي | smiyti | mijn naam;ik heet | uitdrukking | «سمية» (*smiyya*) is *naam*.
سميتك | smiytək | jouw naam | uitdrukking | Dezelfde vorm voor een man en een vrouw.
سميتو | smiytu | zijn naam;hij heet | uitdrukking | | سميته
سميتها | smiytha | haar naam;zij heet | uitdrukking
متشرفين | mətšərrfīn | aangenaam | uitdrukking | Letterlijk: *vereerd*. Je zegt het nadat je elkaars naam hoort.
حتى أنا | ḥtta āna | ik ook | uitdrukking
إييه | iyyəh | ja | partikel | Je hoort ook «آه» (*āh*). | إيه;آه;اييه
لا | la | nee | partikel
عافاك | ʿāfāk | alsjeblieft | uitdrukking | Als je iets vraagt. Je zegt het niet als je iets geeft.
سمح ليا | sməḥ liya | sorry;neem me niet kwalijk | uitdrukking | Tegen een vrouw: «سمحي ليا» (*səmḥi liya*). | اسمح ليا
صاحبي | ṣāḥbi | mijn vriend | zelfstandig naamwoord
صاحبتي | ṣāḥəbti | mijn vriendin | zelfstandig naamwoord
سيدي | sīdi | meneer | zelfstandig naamwoord | Tegen een vrouw: «لالة» (*lālla*), mevrouw.
""")
gr = [
    gram("Ik, jij, hij en zij",
        vb("""أنا كريم. | āna Karīm. | Ik ben Karim.
شكون نتا؟ | škūn nta? | Wie ben jij? (tegen een man)
هي فاطمة. | hiya Fāṭima. | Zij is Fatima."""),
        tekst("Dit zijn de vijf voornaamwoorden voor één persoon. «نتا» en «نتي» ken je al uit les 1, uit «ونتا؟»."),
        tabel(["Nederlands", "Darija", "Let op"], [
            ["ik", "أنا|āna", "voor man en vrouw"], ["jij", "نتا|nta", "tegen een man"], ["jij", "نتي|nti", "tegen een vrouw"],
            ["hij", "هو|huwa", ""], ["zij", "هي|hiya", "één vrouw"]], [1]),
        waarom("In het Nederlands hoor je pas bij *hij* en *zij* of het om een man of een vrouw gaat. In het Darija hoor je dat ook al bij **jij**. De **-i** van «نتي» is de klank van het vrouwelijke \"jij\". Die -i komt straks ook terug in werkwoorden."),
        letop("Je hebt misschien gemerkt dat er in «أنا كريم» geen woord voor \"ben\" staat. Dat klopt. In les 4 leer je waarom.")),
    gram("Mijn naam, jouw naam",
        vb("""شنو سميتك؟ | šnu smiytək? | Hoe heet je? (letterlijk: wat jouw-naam?)
سميتي سلمى. | smiyti Salma. | Ik heet Salma.
سميتو يوسف. | smiytu Yūsəf. | Hij heet Youssef.
سميتها ليلى. | smiytha Layla. | Zij heet Layla."""),
        tekst("*Mijn*, *jouw*, *zijn* en *haar* zijn in het Darija geen losse woorden. Ze plakken als **uitgang** achter het woord. De basis is «سمية» (*smiyya*, naam); met een uitgang wordt dat *smiyt-*:"),
        tabel(["Uitgang", "Betekenis", "Darija", "Nederlands"], [
            ["-i", "mijn", "سميتي|smiyti", "mijn naam"], ["-ək", "jouw", "سميتك|smiytək", "jouw naam"],
            ["-u", "zijn", "سميتو|smiytu", "zijn naam"], ["-ha", "haar", "سميتها|smiytha", "haar naam"]], [2]),
        waarom("Het Darija heeft geen werkwoord \"heten\". Je zegt dus letterlijk \"mijn naam Salma\". Deze vier uitgangen zijn goud waard: je gebruikt ze later ook voor *mijn broer*, *ik heb* en *met jou*."),
        letop("Bij «سميتك» maakt het niet uit of je tegen een man of een vrouw praat. Bij «نتا» en «نتي» wel.")),
    gram("Gesprek: twee nieuwe buren",
        vb("""السلام عليكم. شنو سميتك، عافاك؟ | s-salāmu ʿlīkum. šnu smiytək, ʿāfāk? | Goedendag. Hoe heet je, alsjeblieft?
سميتي كريم. ونتي؟ | smiyti Karīm. u nti? | Ik heet Karim. En jij?
أنا سميتي سلمى. متشرفين. | āna smiyti Salma. mətšərrfīn. | Ik heet Salma. Aangenaam.
متشرفين. وشكون هو؟ | mətšərrfīn. u škūn huwa? | Aangenaam. En wie is hij?
هو صاحبي، سميتو يوسف. | huwa ṣāḥbi, smiytu Yūsəf. | Hij is mijn vriend, hij heet Youssef."""),
        letop("«أنا سميتي سلمى» is letterlijk \"ik, mijn naam Salma\". Dat extra «أنا» geeft nadruk: *en ík heet Salma*. Je mag het weglaten.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "أنا | ik\nهو | hij\nهي | zij (één vrouw)\nشكون | wie\nشنو | wat"),
        mk(V, "Wat betekent «متشرفين»?", ["aangenaam", "tot ziens", "sorry"], "Je zegt het als je iemand leert kennen.", x="متشرفين"),
        mk(V, "Je wilt langs iemand in een volle tram. Wat zeg je?", ["سمح ليا", "متشرفين", "حتى أنا"], "«سمح ليا» (*sməḥ liya*) is *sorry* of *pardon*.", x="سمح ليا"),
        lu(V, "شكون", "Wat hoor je?", ["wie", "wat", "ja"], "Je hoorde «شكون» (*škūn*)."),
        lu(V, "عافاك", "Wat hoor je?", ["alsjeblieft", "aangenaam", "ik ook"], "Je hoorde «عافاك» (*ʿāfāk*)."),
    ]),
    ("Ik, jij, hij en zij", [
        mk(P, "Je vraagt aan Fatima wie ze is. Wat zeg je?", ["شكون نتي؟", "شكون نتا؟", "شكون هي؟"], "Je praat **tegen** een vrouw, dus «نتي».", x="نتي"),
        mk(P, "Je wijst naar je vriend Karim en vertelt iets over hem. Welk woord gebruik je?", ["هو", "نتا", "هي"], "Over een man praat je met «هو» (*huwa*).", x="هو"),
        iv(P, "___ صاحبتي ليلى.", "Zij is mijn vriendin Layla.", ["هي", "هو", "نتي"], "Eén vrouw over wie je praat: «هي».", x="هي"),
        iv(P, "___ كريم؟ لا، أنا يوسف.", "Ben jij Karim? Nee, ik ben Youssef.", ["نتا", "نتي", "هي"], "Tegen een man: «نتا».", x="نتا"),
        lu(P, "شكون هي؟", "Over wie gaat deze vraag?", ["een vrouw", "een man", "over jou"], "Je hoorde *hiya*: zij."),
    ]),
    ("Mijn, jouw, zijn, haar", [
        vv(N, "Maak af: \"… naam\"", [("mijn", "سميتي", "smiyti"), ("jouw", "سميتك", "smiytək"), ("zijn", "سميتو", "smiytu"), ("haar", "سميتها", "smiytha")], "*-i* mijn, *-ək* jouw, *-u* zijn, *-ha* haar."),
        iv(N, "شنو ___؟ سميتي سلمى.", "Hoe heet je? Ik heet Salma.", ["سميتك", "سميتي", "سميتها"], "De vraag gaat over **jouw** naam: *-ək*.", x="سميتك"),
        iv(N, "هو صاحبي، ___ يوسف.", "Hij is mijn vriend, hij heet Youssef.", ["سميتو", "سميتها", "سميتك"], "Het gaat over **hem**: *-u*.", x="سميتو"),
        od(N, "Hoe heet je, alsjeblieft?", "شنو سميتك، عافاك؟", "Vraagwoord eerst; «عافاك» meestal achteraan.", ["عافاك؟ شنو سميتك،"]),
        od(D, "Zij is mijn vriendin, ze heet Layla.", "هي صاحبتي، سميتها ليلى.", "*Zij – mijn vriendin – haar naam – Layla*."),
    ]),
    ("Vertalen", [
        an(N, "شنو سميتك؟", "šnu smiytək?", ["hoe heet {je/jij}?", "wat is {je/jouw} naam?"], "Letterlijk \"wat jouw naam?\".", x="سميتك"),
        an(D, "هو صاحبي، سميتو كريم.", "huwa ṣāḥbi, smiytu Karīm.", ["hij is mijn vriend{,/ en} {hij heet/zijn naam is} karim", "dat is mijn vriend{,/ en} hij heet karim"], "«صاحبي» is *mijn vriend*, «سميتو» *zijn naam*."),
        na(N, "Ik heet Salma.", ["{أنا /}سميتي سلمى"], "*smiyti Salma*. «أنا» ervoor mag.", x="سميتي"),
        na(P, "Wie ben jij? (tegen een man)", "شكون {نتا/أنتا}", "*škūn nta?*", x="شكون"),
        na(V, "Aangenaam.", "متشرفين", "*mətšərrfīn*.", x="متشرفين"),
    ]),
    ("Zelf spreken", [spreek(D, "Stel jezelf hardop voor aan een nieuwe buurman en vraag hoe hij heet. Vertel daarna de naam van een vriend of vriendin.",
        """السلام عليكم. أنا سميتي سارة. شنو سميتك؟ | s-salāmu ʿlīkum. āna smiyti Sāra. šnu smiytək? | Goedendag. Ik heet Sara. Hoe heet je?
متشرفين. وهي صاحبتي، سميتها نور. | mətšərrfīn. u hiya ṣāḥəbti, smiytha Nūr. | Aangenaam. En zij is mijn vriendin, ze heet Nour.""",
        ["Ik begon met een groet.", "Ik zei mijn naam met *smiyti*.", "Ik vroeg *šnu smiytək?*", "Ik zei *mətšərrfīn* na zijn naam.", "Ik gebruikte *smiytu* voor een vriend of *smiytha* voor een vriendin."],
        "Let op de lange ī in *mətšərrfīn* en de keelklank in *ʿlīkum*.")]),
]
toets = [
    ko(V, "سميتي | mijn naam\nصاحبي | mijn vriend\nحتى أنا | ik ook\nعافاك | alsjeblieft"),
    mk(V, "Wat betekent «شكون»?", ["wie", "wat", "waar"], "«شكون» is *wie*, «شنو» is *wat*.", x="شكون"),
    mk(P, "Welk woord gebruik je als je tegen een vrouw praat?", ["نتي", "نتا", "هي"], "«هي» is *over* een vrouw, «نتي» *tegen* een vrouw.", x="نتي"),
    mk(N, "Hoe zeg je \"zij heet\"?", ["سميتها", "سميتو", "سميتك"], "*-ha* is *haar*.", x="سميتها"),
    mk(D, "Iemand zegt: «أنا سميتي كريم». Wat antwoord je?", ["متشرفين", "عافاك", "سمح ليا"], "Na het horen van een naam: *aangenaam*.", x="متشرفين"),
    lu(N, "سميتو يوسف", "Wat hoor je?", ["Hij heet Youssef.", "Ik heet Youssef.", "Heet jij Youssef?"], "*-u* is *zijn*."),
    lu(V, "شنو", "Wat hoor je?", ["wat", "wie", "nee"], "Je hoorde «شنو» (*šnu*)."),
    iv(P, "شكون ___؟ هو صاحبي.", "Wie is hij? Hij is mijn vriend.", ["هو", "هي", "نتي"], "Het antwoord begint met «هو».", x="هو"),
    vv(N, "Maak af: \"… naam\"", [("mijn", "سميتي", "smiyti"), ("jouw", "سميتك", "smiytək"), ("zijn", "سميتو", "smiytu")], "*-i*, *-ək*, *-u*."),
    od(D, "Ik heet Salma. En jij? (tegen een man)", "أنا سميتي سلمى. ونتا؟", "Eerst jezelf, dan de vraag terug."),
    an(P, "شكون هي؟", "škūn hiya?", ["wie is {zij/ze/dat}?"], "«هي» is *zij*.", x="هي"),
    na(N, "Hoe heet je?", "{شنو/آشنو} سميتك", "*šnu smiytək?*", x="سميتك"),
    na(V, "Ik ook.", "حتى أنا", "*ḥtta āna*.", x="حتى أنا"),
]
les(1, 1, "L02", "Kennismaken", "Je naam zeggen en naar een naam vragen", ["mijn naam zeggen en vragen hoe iemand heet.", "de juiste vorm van *jij* kiezen voor een man of een vrouw.", "iemand anders voorstellen."], wd, gr, oef, toets)

# ───────────────────────────── L03 ─────────────────────────────
wd = woorden(1, 1, "L03", """
منين | mnīn | waarvandaan | vraagwoord
من | mən | uit;van | voorzetsel
ف | f | in | voorzetsel | Eén letter, vaak vast aan het volgende woord geschreven: «فالمغرب». | في
ساكن | sākən | woont (over een man);wonend | bijvoeglijk naamwoord
ساكنة | sākna | woont (over een vrouw) | bijvoeglijk naamwoord
مغربي | məġribi | Marokkaan;Marokkaans | bijvoeglijk naamwoord
مغربية | məġribiyya | Marokkaanse | bijvoeglijk naamwoord
هولندي | hulandi | Nederlander;Nederlands | bijvoeglijk naamwoord
هولندية | hulandiyya | Nederlandse | bijvoeglijk naamwoord
بلجيكي | bəljīki | Belg;Belgisch | bijvoeglijk naamwoord | Vrouwelijk: «بلجيكية» (*bəljīkiyya*).
المغرب | l-məġrib | Marokko | naam
هولندا | hulanda | Nederland | naam | Je hoort ook «لاهولاند» (*lā-hulānd*), uit het Frans.
بلجيكا | bəljīka | België | naam
مدينة | mdīna | stad | zelfstandig naamwoord | «المدينة» is ook de oude binnenstad.
بلاد | blād | land;geboortestreek | zelfstandig naamwoord | «البلاد» is voor veel mensen: *het dorp of de streek van de familie*. | بلد
كازا | kāza | Casablanca | naam | De gewone, korte naam van «الدار البيضا».
الرباط | r-rbāṭ | Rabat | naam
فاس | fās | Fes | naam
طنجة | ṭanja | Tanger | naam
ولكن | walākin | maar | voegwoord
""")
gr = [
    gram("Waar kom je vandaan?",
        vb("""منين نتا؟ | mnīn nta? | Waar kom je vandaan? (tegen een man)
أنا من هولندا. | āna mən hulanda. | Ik kom uit Nederland.
هي من فاس. | hiya mən fās. | Zij komt uit Fes."""),
        tekst("De vraag is kort: «منين» (*mnīn*, waarvandaan) met de persoon erachter. Het antwoord is: **persoon + «من» + plaats**. Er is geen werkwoord \"komen\" nodig."),
        waarom("«منين» bestaat uit «من» (*van, uit*) en een oud woord voor *waar*. Je hoort het voorzetsel dus al in de vraag en gebruikt het in het antwoord weer: *mnīn? — mən…*"),
        letop("Tegen een vrouw vraag je «منين نتي؟». Alleen het voornaamwoord verandert, «منين» blijft gelijk.")),
    gram("Marokkaan of Marokkaanse: de uitgang -i en -iyya",
        vb("""أنا مغربي. | āna məġribi. | Ik ben Marokkaan. (een man spreekt)
أنا هولندية. | āna hulandiyya. | Ik ben Nederlandse. (een vrouw spreekt)"""),
        tekst("Van een plaats maak je een herkomst met **-i** voor een man en **-iyya** voor een vrouw. Een lidwoord of een -a aan het eind van de plaatsnaam valt weg:"),
        tabel(["Plaats", "Man (-i)", "Vrouw (-iyya)"], [
            ["المغرب|l-məġrib", "مغربي|məġribi", "مغربية|məġribiyya"], ["هولندا|hulanda", "هولندي|hulandi", "هولندية|hulandiyya"],
            ["بلجيكا|bəljīka", "بلجيكي|bəljīki", "بلجيكية|bəljīkiyya"], ["فاس|fās", "فاسي|fāsi", "فاسية|fāsiyya"]], [0, 1, 2]),
        waarom("Het is dezelfde regel als bij *ki dāyr / ki dāyra* in les 1: vrouwelijk herken je aan de **-a** aan het eind. Omdat het woord al op -i eindigt, komt er een *yy* tussen, zodat je het goed kunt uitspreken: *məġribi + a → məġribiyya*."),
        letop("Hier gaat het om wie je **bent**, niet om wie je aanspreekt. Een vrouw zegt over zichzelf altijd «أنا مغربية», ook tegen een man.")),
    gram("Waar woon je?",
        vb("""أنا ساكن ف هولندا. | āna sākən f hulanda. | Ik woon in Nederland. (een man spreekt)
هي ساكنة ف كازا. | hiya sākna f kāza. | Zij woont in Casablanca.
أنا مغربي، ولكن ساكن ف بلجيكا. | āna məġribi, walākin sākən f bəljīka. | Ik ben Marokkaan, maar ik woon in België."""),
        tekst("«ساكن» betekent letterlijk *wonend*. Het gedraagt zich als een bijvoeglijk naamwoord: *sākən* voor een man, *sākna* voor een vrouw. Daarna komt «ف» (*in*) met de plaats."),
        waarom("In *sākna* is de ə verdwenen: *sākən + a → sākna*. Een korte ə valt in het Darija weg zodra er een klinker achter komt. Dat gebeurt bij heel veel woorden, dus je hoeft het maar één keer te begrijpen."),
        letop("Verwar «من» en «ف» niet: *mən* zegt waar je **vandaan** komt, *f* waar je nu **bent** of woont.")),
    gram("Gesprek: in de trein naar Rabat",
        vb("""منين نتي؟ | mnīn nti? | Waar kom je vandaan?
أنا من الرباط، ولكن ساكنة ف بلجيكا. ونتا؟ | āna mən r-rbāṭ, walākin sākna f bəljīka. u nta? | Ik kom uit Rabat, maar ik woon in België. En jij?
أنا هولندي. ساكن ف هولندا. | āna hulandi. sākən f hulanda. | Ik ben Nederlander. Ik woon in Nederland.
متشرفين! | mətšərrfīn! | Aangenaam!"""),
        letop("In «ساكن ف هولندا» is «أنا» weggelaten. Dat mag als duidelijk is over wie het gaat, net als in een appje: *woon in Nederland*.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "المغرب | Marokko\nهولندا | Nederland\nمدينة | stad\nولكن | maar\nطنجة | Tanger"),
        mk(V, "Wat betekent «منين»?", ["waarvandaan", "wie", "maar"], "«منين» vraagt naar herkomst.", x="منين"),
        mk(V, "Welke stad noemen Marokkanen meestal «كازا»?", ["Casablanca", "Rabat", "Fes"], "«كازا» is de korte naam van Casablanca.", x="كازا"),
        lu(V, "بلجيكا", "Welk land hoor je?", ["België", "Nederland", "Marokko"], "Je hoorde «بلجيكا» (*bəljīka*)."),
    ]),
    ("Man of vrouw?", [
        vv(H, "Geef de vorm voor een vrouw:", [("مغربي", "مغربية", "məġribiyya"), ("هولندي", "هولندية", "hulandiyya"), ("بلجيكي", "بلجيكية", "bəljīkiyya")], "*-i* wordt *-iyya*."),
        mk(H, "Salma vertelt over zichzelf. Wat zegt ze?", ["أنا مغربية", "أنا مغربي", "نتي مغربية"], "Ze is een vrouw en praat over zichzelf: «أنا» + *-iyya*.", x="مغربية"),
        iv(H, "كريم ___ ف طنجة.", "Karim woont in Tanger.", ["ساكن", "ساكنة", "من"], "Karim is een man: *sākən*.", x="ساكن"),
        iv(H, "هي ___ ف المغرب.", "Zij woont in Marokko.", ["ساكنة", "ساكن", "مغربي"], "Bij «هي» hoort de vrouwelijke vorm: *sākna*.", x="ساكنة"),
        lu(H, "أنا هولندية", "Wie spreekt hier?", ["een Nederlandse vrouw", "een Nederlandse man", "een Belgische vrouw"], "Je hoorde *-iyya*, dus een vrouw."),
    ]),
    ("Van of in?", [
        iv(H, "منين نتا؟ أنا ___ فاس.", "Waar kom je vandaan? Ik kom uit Fes.", ["من", "ف", "منين"], "Herkomst: «من».", x="من"),
        iv(H, "أنا ساكن ___ هولندا.", "Ik woon in Nederland.", ["ف", "من", "ولكن"], "Waar je woont: «ف».", x="ف"),
        od(H, "Ik ben Marokkaan, maar ik woon in België. (man)", "أنا مغربي، ولكن ساكن ف بلجيكا.", "«ولكن» verbindt de twee delen."),
        od(H, "Waar kom je vandaan? (tegen een vrouw)", "منين نتي؟", "Vraagwoord eerst, dan de persoon."),
    ]),
    ("Vertalen", [
        an(H, "أنا من الرباط.", "āna mən r-rbāṭ.", ["ik {kom/ben} uit rabat", "ik kom van rabat"], "«من» is *uit*.", x="من"),
        an(H, "هي ساكنة ف كازا.", "hiya sākna f kāza.", ["{zij/ze} woont in {casablanca/casa}"], "«ساكنة» is de vrouwelijke vorm.", x="ساكنة"),
        na(H, "Waar kom je vandaan? (tegen een man)", "منين {نتا/أنتا}", "*mnīn nta?*", x="منين"),
        na(H, "Ik kom uit Nederland.", "أنا من هولندا", "*āna mən hulanda*.", x="هولندا"),
        na(H, "Zij is Marokkaanse.", "هي مغربية", "*hiya məġribiyya*.", x="مغربية"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel hardop waar je vandaan komt, wat je nationaliteit is en waar je woont. Vraag daarna waar de ander vandaan komt.",
        """أنا هولندي. أنا من هولندا، ساكن ف مدينة كبيرة. ونتا، منين نتا؟ | āna hulandi. āna mən hulanda, sākən f mdīna kbīra. u nta, mnīn nta? | Ik ben Nederlander. Ik kom uit Nederland en woon in een grote stad. En jij, waar kom jij vandaan?
أنا مغربية، ولكن ساكنة ف هولندا. | āna məġribiyya, walākin sākna f hulanda. | Ik ben Marokkaanse, maar ik woon in Nederland.""",
        ["Ik zei mijn herkomst met *mən*.", "Ik koos *-i* of *-iyya*, passend bij mezelf.", "Ik zei waar ik woon met *sākən* of *sākna* en *f*.", "Ik vroeg *mnīn nta?* of *mnīn nti?*"],
        "Kies het voorbeeld dat bij je past. «كبيرة» (*kbīra*, groot) leer je in les 7.")]),
]
toets = [
    ko(V, "بلاد | land\nفاس | Fes\nهولندي | Nederlander\nبلجيكا | België"),
    mk(V, "Wat betekent «ولكن»?", ["maar", "en", "uit"], "«ولكن» (*walākin*) geeft een tegenstelling.", x="ولكن"),
    mk(H, "Hoe vraag je een vrouw waar ze vandaan komt?", ["منين نتي؟", "منين نتا؟", "شكون نتي؟"], "«منين» + «نتي».", x="منين"),
    mk(H, "Wat zegt een Belgische vrouw over zichzelf?", ["أنا بلجيكية", "أنا بلجيكي", "أنا من بلجيكي"], "Vrouwelijk is *-iyya*.", x="بلجيكي"),
    mk(H, "Wat past: \"Youssef … f kāza\"?", ["ساكن", "ساكنة", "منين"], "Youssef is een man: *sākən*.", x="ساكن"),
    lu(H, "أنا من طنجة", "Waar komt deze persoon vandaan?", ["Tanger", "Fes", "Rabat"], "Je hoorde «طنجة» (*ṭanja*)."),
    lu(H, "أنا مغربي", "Wie spreekt hier?", ["een Marokkaanse man", "een Marokkaanse vrouw", "een Nederlandse man"], "*-i* zonder *-yya*: een man."),
    iv(H, "أنا ___ هولندا، ولكن ساكن ف المغرب.", "Ik kom uit Nederland, maar ik woon in Marokko.", ["من", "ف", "ساكن"], "Herkomst: «من».", x="من"),
    vv(H, "Maak de herkomst (man, daarna vrouw):", [("المغرب (man)", "مغربي", "məġribi"), ("المغرب (vrouw)", "مغربية", "məġribiyya"), ("هولندا (vrouw)", "هولندية", "hulandiyya")], "Man *-i*, vrouw *-iyya*."),
    od(H, "Zij komt uit Fes, maar ze woont in Nederland.", "هي من فاس، ولكن ساكنة ف هولندا.", "Eerst *mən*, dan *walākin*, dan *f*."),
    an(H, "منين نتا؟", "mnīn nta?", ["waar kom {je/jij} vandaan?", "waarvandaan kom {je/jij}?", "waar ben {je/jij} vandaan?"], "Letterlijk \"waarvandaan jij?\".", x="منين"),
    na(H, "Ik woon in Marokko. (man)", "أنا ساكن {ف المغرب/في المغرب/فالمغرب}", "*āna sākən f l-məġrib*.", x="ساكن"),
    na(H, "Hij is Nederlander.", "هو هولندي", "*huwa hulandi*.", x="هولندي"),
]
les(1, 1, "L03", "Waar kom je vandaan?", "Herkomst, nationaliteit en woonplaats", ["zeggen waar ik vandaan kom en waar ik woon.", "een nationaliteit noemen voor een man en een vrouw.", "vragen waar iemand vandaan komt."], wd, gr, oef, toets)

# ───────────────────────────── L04 ─────────────────────────────
wd = woorden(1, 1, "L04", """
طالب | ṭālib | student | zelfstandig naamwoord
طالبة | ṭāliba | studente | zelfstandig naamwoord
أستاذ | ustād | leraar | zelfstandig naamwoord
أستاذة | ustāda | lerares | zelfstandig naamwoord
طبيب | ṭbīb | dokter (man) | zelfstandig naamwoord
طبيبة | ṭbība | dokter (vrouw) | zelfstandig naamwoord
خدام | xəddām | aan het werk (over een man);heeft werk | bijvoeglijk naamwoord
خدامة | xəddāma | aan het werk (over een vrouw) | bijvoeglijk naamwoord
راجل | rājəl | man | zelfstandig naamwoord
مرا | mra | vrouw | zelfstandig naamwoord | | مرأة
ولد | wəld | jongen;zoon | zelfstandig naamwoord
بنت | bənt | meisje;dochter | zelfstandig naamwoord
مشغول | məšġūl | druk, bezet (over een man) | bijvoeglijk naamwoord
مشغولة | məšġūla | druk, bezet (over een vrouw) | bijvoeglijk naamwoord
جار | jār | buurman | zelfstandig naamwoord
جارة | jāra | buurvrouw | zelfstandig naamwoord
هنا | hna | hier | bijwoord | Let op de *h*: «حنا» (*ḥna*, wij) heeft een hese ḥ. | هنايا
تما | təmma | daar | bijwoord
دابا | dāba | nu | bijwoord
اليوم | l-yūm | vandaag | bijwoord
مزيان | məzyān | goed, mooi | bijvoeglijk naamwoord | Als antwoord: *prima!*
و | u | en | voegwoord | Vast aan het volgende woord geschreven: «ونتا».
""")
gr = [
    gram("Een zin zonder \"zijn\"",
        vb("""أنا طالب. | āna ṭālib. | Ik ben student.
هي أستاذة. | hiya ustāda. | Zij is lerares.
هو مشغول دابا. | huwa məšġūl dāba. | Hij is nu druk."""),
        tekst("Het Darija heeft in de tegenwoordige tijd **geen woord voor ben, bent of is**. Je zet de persoon en de informatie gewoon naast elkaar:"),
        tabel(["Wie?", "Wat of hoe?", "Nederlands"], [
            ["أنا|āna", "طالب|ṭālib", "Ik ben student."], ["نتي|nti", "أستاذة|ustāda", "Jij bent lerares."],
            ["كريم|Karīm", "طبيب|ṭbīb", "Karim is dokter."], ["هي|hiya", "هنا|hna", "Zij is hier."]], [0, 1]),
        waarom("\"Zijn\" voegt in het Nederlands geen betekenis toe: uit \"ik student\" begrijp je ook wat er bedoeld wordt. Het Darija laat het daarom weg. Je kende dit patroon al: *āna Karīm*, *āna mən fās*, *āna sākən f kāza*. Het is steeds dezelfde zin."),
        letop("Zoek niet naar een vertaling van *is*. De meest gemaakte beginnersfout is «هو» invullen op die plek. «كريم طبيب» is al een volledige zin.")),
    gram("Beroepen en rollen: met of zonder -a",
        vb("""هو طبيب وهي طبيبة. | huwa ṭbīb u hiya ṭbība. | Hij is dokter en zij is dokter.
سلمى خدامة اليوم. | Salma xəddāma l-yūm. | Salma is vandaag aan het werk."""),
        tekst("Wat je over iemand zegt, past zich aan die persoon aan. Een vrouw krijgt **-a**, in schrift «ة»:"),
        tabel(["Man", "Vrouw", "Nederlands"], [
            ["طالب|ṭālib", "طالبة|ṭāliba", "student / studente"], ["أستاذ|ustād", "أستاذة|ustāda", "leraar / lerares"],
            ["جار|jār", "جارة|jāra", "buurman / buurvrouw"], ["خدام|xəddām", "خدامة|xəddāma", "aan het werk"]], [0, 1]),
        waarom("In een zin zonder werkwoord is de uitgang de lijm: aan *-a* hoor je dat het woord bij de vrouw hoort. Daarom mag je hem nooit weglaten."),
        letop("Er zijn paren die je apart leert, net als in het Nederlands: «راجل» (*rājəl*, man) en «مرا» (*mra*, vrouw), «ولد» (*wəld*) en «بنت» (*bənt*). Ook heeft het Darija geen woord voor \"een\" nodig: *āna ṭālib* is \"ik ben (een) student\".")),
    gram("Vragen met je stem",
        vb("""نتا طالب؟ | nta ṭālib? | Ben jij student?
يوسف هنا؟ | Yūsəf hna? | Is Youssef hier?
لا، هو خدام دابا. | la, huwa xəddām dāba. | Nee, hij is nu aan het werk."""),
        tekst("Een vraag met ja of nee als antwoord maak je door je **stem omhoog** te laten gaan. De volgorde blijft precies hetzelfde als in een gewone zin."),
        waarom("In het Nederlands draaien we de volgorde om: *jij bent* wordt *ben jij*. Zonder werkwoord valt er niets om te draaien, dus doet je stem al het werk."),
        letop("In les 8 leer je een woordje dat je vóór de vraag kunt zetten. Verplicht is dat niet.")),
    gram("Gesprek: wie is dat?",
        vb("""شكون هي؟ | škūn hiya? | Wie is zij?
هي ليلى، جارة سلمى. | hiya Layla, jārət Salma. | Dat is Layla, de buurvrouw van Salma.
هي طالبة؟ | hiya ṭāliba? | Is ze studente?
لا، هي طبيبة. خدامة ف الرباط. | la, hiya ṭbība. xəddāma f r-rbāṭ. | Nee, ze is dokter. Ze werkt in Rabat.
مزيان! | məzyān! | Mooi!"""),
        letop("In «جارة سلمى» hoor je een *t*: *jārət Salma*. De ة wordt een t als er meteen een bezitter achter komt. Je hoeft dat nu alleen te herkennen.")),
]
oef = [
    ("Woorden herkennen", [
        ko(V, "راجل | man\nمرا | vrouw\nولد | jongen\nبنت | meisje\nجار | buurman"),
        ko(V, "هنا | hier\nتما | daar\nدابا | nu\nاليوم | vandaag"),
        mk(V, "Wat betekent «خدام»?", ["aan het werk", "student", "druk"], "«خدام» komt van *werken*.", x="خدام"),
        lu(V, "مشغول", "Wat hoor je?", ["druk, bezet", "aan het werk", "goed"], "Je hoorde «مشغول» (*məšġūl*)."),
        lu(V, "بنت", "Wat hoor je?", ["meisje", "jongen", "vrouw"], "Je hoorde «بنت» (*bənt*)."),
    ]),
    ("Zinnen zonder \"zijn\"", [
        mk(Z, "Hoe zeg je \"Karim is dokter\"?", ["كريم طبيب", "كريم من طبيب", "طبيب شكون كريم"], "Persoon + informatie, zonder *is*.", x="طبيب"),
        od(Z, "Hij is nu aan het werk.", "هو خدام دابا.", "Persoon, informatie, tijd.", ["دابا. هو خدام"]),
        od(Z, "Zij is vandaag hier.", "هي هنا اليوم.", "Ook een plaats kan het tweede deel zijn.", ["هي اليوم. هنا", "اليوم. هي هنا"]),
        iv(Z, "أنا ___.", "Ik ben studente.", ["طالبة", "طالب", "أستاذة"], "\"Studente\" is een vrouw: *-a*.", x="طالبة"),
        mk(Z, "Wat betekent «هو هنا؟»", ["Is hij hier?", "Hij is hier.", "Wie is hier?"], "Het vraagteken (je stem omhoog) maakt er een vraag van.", x="هنا"),
    ]),
    ("Mannelijk en vrouwelijk", [
        vv(F, "Geef de vorm voor een vrouw:", [("أستاذ", "أستاذة", "ustāda"), ("جار", "جارة", "jāra"), ("مشغول", "مشغولة", "məšġūla"), ("طبيب", "طبيبة", "ṭbība")], "Zet *-a* («ة») achter het woord."),
        iv(F, "سلمى ___ دابا.", "Salma is nu druk.", ["مشغولة", "مشغول", "خدام"], "Salma is een vrouw: *məšġūla*.", x="مشغولة"),
        iv(F, "يوسف ___.", "Youssef is leraar.", ["أستاذ", "أستاذة", "طالبة"], "Youssef is een man: *ustād*.", x="أستاذ"),
        lu(F, "أنا خدامة اليوم", "Wie spreekt hier?", ["een vrouw", "een man", "een groep"], "*xəddāma* eindigt op *-a*."),
    ]),
    ("Vertalen", [
        an(Z, "هي طبيبة ف فاس.", "hiya ṭbība f fās.", ["{zij/ze} is {dokter/arts} in {fes/fez}"], "Geen woord voor *is*.", x="طبيبة"),
        an(Z, "نتا طالب؟", "nta ṭālib?", ["ben {jij/je} {student/een student}?"], "Een vraag zonder andere volgorde.", x="طالب"),
        na(Z, "Ik ben hier.", "أنا {هنا/هنايا}", "*āna hna*.", x="هنا"),
        na(Z, "Hij is leraar.", "هو أستاذ", "*huwa ustād*.", x="أستاذ"),
        na(F, "Zij is nu aan het werk.", "هي خدامة دابا", "*hiya xəddāma dāba*.", x="خدامة"),
    ]),
    ("Zelf spreken", [spreek(D, "Vertel in vijf korte zinnen over jezelf en één bekende: naam, herkomst, woonplaats en wat jullie zijn of doen.",
        """أنا سميتي كريم. أنا طالب، ساكن ف هولندا. | āna smiyti Karīm. āna ṭālib, sākən f hulanda. | Ik heet Karim. Ik ben student en woon in Nederland.
جارتي سميتها نادية. هي أستاذة وهي مشغولة بزاف. | jārti smiytha Nādya. hiya ustāda u hiya məšġūla bəzzāf. | Mijn buurvrouw heet Nadia. Ze is lerares en ze is heel druk.""",
        ["Ik gebruikte geen woord voor *zijn*.", "Ik zei *-a* bij een vrouw.", "Ik noemde een woonplaats met *f*.", "Ik verbond twee zinnen met *u*."],
        "«بزاف» (*bəzzāf*, heel) krijg je in les 5.")]),
]
toets = [
    ko(V, "أستاذة | lerares\nجارة | buurvrouw\nمزيان | goed, mooi\nتما | daar"),
    mk(V, "Wat betekent «دابا»?", ["nu", "vandaag", "hier"], "«دابا» is *nu*, «اليوم» is *vandaag*.", x="دابا"),
    mk(Z, "Welke zin betekent \"Ik ben student\"?", ["أنا طالب", "أنا هو طالب", "أنا من طالب"], "Er komt niets tussen.", x="طالب"),
    mk(F, "Nadia is druk. Welk woord hoort erbij?", ["مشغولة", "مشغول", "مشغولي"], "Vrouwelijk: *-a*.", x="مشغولة"),
    mk(Z, "Hoe maak je van «هو هنا» een vraag?", ["Je stem gaat omhoog.", "Je draait de woorden om.", "Je voegt een woord voor *is* toe."], "De volgorde blijft gelijk."),
    lu(V, "راجل", "Wat hoor je?", ["man", "vrouw", "jongen"], "Je hoorde «راجل» (*rājəl*)."),
    lu(F, "هي طالبة", "Wat hoor je?", ["Zij is studente.", "Hij is student.", "Zij is lerares."], "«طالبة» met *-a*."),
    iv(F, "كريم ___ وسلمى طالبة.", "Karim is student en Salma is studente.", ["طالب", "طالبة", "أستاذة"], "Karim is een man.", x="طالب"),
    vv(F, "Geef de vorm voor een vrouw:", [("طالب", "طالبة", "ṭāliba"), ("خدام", "خدامة", "xəddāma"), ("أستاذ", "أستاذة", "ustāda")], "Met *-a*."),
    od(Z, "Zij is dokter en hij is leraar.", "هي طبيبة وهو أستاذ.", "Twee zinnen zonder *zijn*, verbonden met «و».", ["وهو أستاذ. هي طبيبة"]),
    an(Z, "هو مشغول اليوم.", "huwa məšġūl l-yūm.", ["hij is {vandaag druk/druk vandaag/vandaag bezet/bezet vandaag}", "hij heeft het {vandaag druk/druk vandaag}"], "«مشغول» is *druk*.", x="مشغول"),
    na(Z, "Zij is lerares.", "هي أستاذة", "*hiya ustāda*.", x="أستاذة"),
    na(Z, "Ik ben nu hier.", ["أنا هنا دابا", "أنا دابا هنا", "دابا أنا هنا"], "*āna hna dāba*.", x="دابا"),
]
les(1, 1, "L04", "Zijn zonder \"zijn\"", "Zeggen wie, wat of waar iemand is", ["zeggen wie of wat iemand is, zonder een woord voor *zijn*.", "beroepen en rollen mannelijk en vrouwelijk maken.", "een ja/nee-vraag stellen met mijn stem."], wd, gr, oef, toets)

# ───────────────────────────── H01 ─────────────────────────────
gr = [
    gram("Overzicht: wat je nu kunt",
        tabel(["Je wilt…", "Darija", "Les"], [
            ["vragen hoe het gaat (man / vrouw / groep)", "كي داير؟ / كي دايرة؟ / كي دايرين؟|ki dāyr? / ki dāyra? / ki dāyrīn?", "L01"],
            ["een naam vragen", "شنو سميتك؟|šnu smiytək?", "L02"], ["je naam zeggen", "سميتي …|smiyti …", "L02"],
            ["herkomst vragen", "منين نتا؟ / منين نتي؟|mnīn nta? / mnīn nti?", "L03"], ["zeggen waar je woont", "ساكن ف … / ساكنة ف …|sākən f … / sākna f …", "L03"],
            ["zeggen wat iemand is", "هي طبيبة.|hiya ṭbība.", "L04"]], [1]),
        waarom("In alle vier de lessen zat één regel verstopt: **vrouwelijk klinkt als -a**. *dāyr → dāyra*, *sākən → sākna*, *məġribi → məġribiyya*, *ṭbīb → ṭbība*. Als je die -a hoort en zelf gebruikt, heb je de rode draad van dit blok te pakken.")),
    gram("Een volledig gesprek",
        vb("""السلام عليكم. سمح ليا، نتا هولندي؟ | s-salāmu ʿlīkum. sməḥ liya, nta hulandi? | Goedendag. Sorry, ben je Nederlander?
وعليكم السلام. إييه، أنا من هولندا. ونتي، منين نتي؟ | u ʿlīkum s-salām. iyyəh, āna mən hulanda. u nti, mnīn nti? | Goedendag. Ja, ik kom uit Nederland. En jij, waar kom jij vandaan?
أنا من فاس، ولكن ساكنة ف كازا. شنو سميتك؟ | āna mən fās, walākin sākna f kāza. šnu smiytək? | Ik kom uit Fes, maar ik woon in Casablanca. Hoe heet je?
سميتي توم. أنا طالب. | smiyti Tom. āna ṭālib. | Ik heet Tom. Ik ben student.
متشرفين. أنا نادية، أستاذة. | mətšərrfīn. āna Nādya, ustāda. | Aangenaam. Ik ben Nadia, lerares.
متشرفين. بسلامة! | mətšərrfīn. b-slāma! | Aangenaam. Tot ziens!""")),
]
oef = [
    ("Gemengde woordenschat", [
        ko(V, "بسلامة | tot ziens\nشكون | wie\nمدينة | stad\nدابا | nu\nجارة | buurvrouw"),
        ko(V, "لاباس؟ | alles goed?\nعافاك | alsjeblieft\nولكن | maar\nمزيان | goed, mooi"),
        mk(V, "Welk woord is **geen** vraagwoord?", ["تما", "منين", "شكون"], "«تما» is *daar*.", x="تما"),
        lu(V, "صباح الخير", "Wat hoor je?", ["goedemorgen", "goedenavond", "welkom"], "Je hoorde *ṣbāḥ l-xīr*."),
    ]),
    ("Man of vrouw?", [
        vv(F, "Geef de vorm voor een vrouw:", [("كي داير؟", "كي دايرة", "ki dāyra"), ("ساكن", "ساكنة", "sākna"), ("مغربي", "مغربية", "məġribiyya"), ("خدام", "خدامة", "xəddāma")], "Overal komt er *-a* achter."),
        iv(H, "سميتها ليلى. هي ___.", "Ze heet Layla. Ze is Nederlandse.", ["هولندية", "هولندي", "هولندا"], "Vrouw: *-iyya*. «هولندا» is het land zelf.", x="هولندية"),
        iv(A, "سلام كريم! ___", "Hoi Karim! Hoe gaat het?", ["كي داير؟", "كي دايرة؟", "كي دايرين؟"], "Karim is één man.", x="كي داير؟"),
        mk(P, "Je stelt je vriendin voor. Hoe begin je?", ["هي صاحبتي", "نتي صاحبتي", "هو صاحبتي"], "Je praat **over** een vrouw: «هي».", x="صاحبتي"),
    ]),
    ("Zinnen bouwen", [
        od(D, "Ik heet Tom en ik kom uit Nederland.", "سميتي توم وأنا من هولندا.", "Twee korte zinnen met «و» ertussen.", ["وأنا من هولندا. سميتي توم"]),
        od(H, "Hij komt uit Rabat, maar hij woont in Fes.", "هو من الرباط، ولكن ساكن ف فاس.", "*mən* voor herkomst, *f* voor woonplaats."),
        iv(H, "منين نتي؟ أنا ___ طنجة.", "Waar kom je vandaan? Ik kom uit Tanger.", ["من", "ف", "منين"], "Herkomst: «من».", x="من"),
        iv(N, "هو جار سلمى، ___ يوسف.", "Hij is de buurman van Salma, hij heet Youssef.", ["سميتو", "سميتي", "سميتها"], "*Zijn* naam: *-u*.", x="سميتو"),
    ]),
    ("Vertalen", [
        an(D, "شكون هو؟ هو صاحبي كريم.", "škūn huwa? huwa ṣāḥbi Karīm.", ["wie is {hij/dat}? {hij/dat} is mijn vriend karim"], "Geen woord voor *is*."),
        an(Z, "أنا أستاذة ف الرباط.", "āna ustāda f r-rbāṭ.", ["ik ben {lerares/een lerares} in rabat"], "Een vrouw spreekt: *ustāda*.", x="أستاذة"),
        na(D, "Hoe heet je? — Ik heet Salma.", "{شنو/آشنو} سميتك {أنا /}سميتي سلمى", "*šnu smiytək? — smiyti Salma.*"),
        na(H, "Ik woon in Nederland. (vrouw)", "أنا ساكنة {ف هولندا/في هولندا/فهولندا}", "*āna sākna f hulanda*.", x="ساكنة"),
        na(G, "Alles goed, godzijdank.", "{لاباس/بخير} الحمد لله", "*lābās, l-ḥəmdu li-llāh*.", x="الحمد لله"),
    ]),
    ("Zelf spreken", [spreek(D, "Voer hardop een kennismakingsgesprek van minstens acht zinnen. Speel beide rollen: een man en een vrouw.",
        """السلام عليكم. شنو سميتك؟ | s-salāmu ʿlīkum. šnu smiytək? | Goedendag. Hoe heet je?
سميتي نور. أنا طالبة، من بلجيكا. ونتا؟ | smiyti Nūr. āna ṭāliba, mən bəljīka. u nta? | Ik heet Nour. Ik ben studente, uit België. En jij?
أنا يوسف، من كازا. خدام هنا. | āna Yūsəf, mən kāza. xəddām hna. | Ik ben Youssef, uit Casablanca. Ik werk hier.""",
        ["Ik groette en nam afscheid.", "Beide personen noemden naam, herkomst en beroep.", "De vrouw gebruikte vormen op *-a*.", "Ik vroeg minstens twee dingen terug."],
        "Neem het eventueel op met je telefoon en luister terug.")]),
]
toets = [
    ko(V, "بلا جميل | graag gedaan\nمتشرفين | aangenaam\nبلاد | land\nمرا | vrouw"),
    mk(G, "Wat antwoord je op «شكرا»?", ["بلا جميل", "متشرفين", "وعليكم السلام"], "Bij bedanken hoort «بلا جميل».", x="بلا جميل"),
    mk(N, "Wat betekent «سميتها»?", ["haar naam", "zijn naam", "jouw naam"], "*-ha* is *haar*.", x="سميتها"),
    mk(H, "Een man uit Marokko zegt:", ["أنا مغربي", "أنا مغربية", "أنا المغرب"], "Man: *-i*.", x="مغربي"),
    mk(Z, "Wat is de juiste vertaling van \"Zij is hier\"?", ["هي هنا", "هي من هنا", "هي هو هنا"], "Geen woord voor *is*. «هي من هنا» is *zij komt hiervandaan*.", x="هنا"),
    lu(A, "كي دايرين؟", "Tegen wie praat deze persoon?", ["een groep", "een vrouw", "een man"], "*-īn* is een groep."),
    lu(H, "أنا ساكنة ف كازا", "Wie spreekt hier?", ["een vrouw die in Casablanca woont", "een man die in Casablanca woont", "een vrouw die uit Casablanca komt"], "*sākna* is vrouwelijk, *f* is *in*."),
    iv(P, "سلام سلمى! منين ___؟", "Hoi Salma! Waar kom je vandaan?", ["نتي", "نتا", "هي"], "Tegen een vrouw: «نتي».", x="نتي"),
    iv(F, "جارتي ___.", "Mijn buurvrouw is dokter.", ["طبيبة", "طبيب", "أستاذ"], "Een vrouw: *ṭbība*.", x="طبيبة"),
    vv(N, "Maak af: \"… naam\"", [("mijn", "سميتي", "smiyti"), ("zijn", "سميتو", "smiytu"), ("haar", "سميتها", "smiytha")], "*-i*, *-u*, *-ha*."),
    od(D, "Hij is mijn vriend, hij is student.", "هو صاحبي، هو طالب.", "Twee zinnen zonder *zijn*.", ["هو طالب. هو صاحبي،"]),
    an(H, "أنا مغربية، ولكن ساكنة ف هولندا.", "āna məġribiyya, walākin sākna f hulanda.", ["ik ben {marokkaanse/marokkaans/een marokkaanse}{,/} maar ik woon in nederland", "ik ben {marokkaanse/marokkaans}{,/} maar woon in nederland"], "«ولكن» is *maar*."),
    na(D, "Hoe heet je?", "{شنو/آشنو} سميتك", "*šnu smiytək?*", x="سميتك"),
    na(Z, "Hij is dokter in Tanger.", "هو طبيب {ف طنجة/في طنجة/فطنجة}", "*huwa ṭbīb f ṭanja*.", x="طبيب"),
]
les(1, 1, "H01", "Herhaling blok 1", "Begroeten, kennismaken, herkomst en zinnen zonder \"zijn\"", ["een kort kennismakingsgesprek voeren.", "mannelijke en vrouwelijke vormen kiezen.", "zinnen maken zonder een woord voor *zijn*."], [], gr, oef, toets, typ="herhaling",
    uitleg="Een herhalingsles heeft geen nieuwe woorden. Herhaal eerst de woorden van les 1 tot en met 4 in je flashcards; hieronder komen ze door elkaar terug.")
