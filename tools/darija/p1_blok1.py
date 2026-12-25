"""Darija, jaar 1 periode 1 blok 1 (L01 …). Schrijft content/darija/jaar-1/periode-1/*.json.  Gebruik: py tools/darija/p1_blok1.py"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
sys.stdout.reconfigure(encoding="utf-8")
import lesson_lib as L
from lesson_lib import *
L.CURSUS = "darija"

lid = "da-j1-p1-l01"
W = lambda n: w(lid, n)
U = "uitdrukking"
woorden = words(lid, [
    ("سلام", "slām", ["hallo", "hoi"], U, "De gewone groet onder vrienden, familie en leeftijdgenoten."),
    ("السلام عليكم", "s-salāmu ʿlīkum", ["goedendag", "vrede zij met jullie"], U, "Altijd goed: in een winkel, bij ouderen, bij een groep."),
    ("وعليكم السلام", "u ʿlīkum s-salām", ["goedendag (als antwoord)", "en vrede zij met jullie"], U, "Het vaste antwoord op {ar|السلام عليكم}."),
    ("صباح الخير", "ṣbāḥ l-xīr", ["goedemorgen"], U, "Je antwoordt gewoon met hetzelfde."),
    ("مسا الخير", "msa l-xīr", ["goedemiddag", "goedenavond"], U, "Vanaf de namiddag."),
    ("لاباس؟", "lābās?", ["alles goed?"], U, "Letterlijk: *geen kwaad?* Zonder vraagtoon is het ook het antwoord: *alles goed*."),
    ("كي داير؟", "ki dāyr?", ["hoe gaat het? (tegen een man)"], U, "Ook aan elkaar geschreven: {ar|كيداير}."),
    ("كي دايرة؟", "ki dāyra?", ["hoe gaat het? (tegen een vrouw)"], U),
    ("كي دايرين؟", "ki dāyrīn?", ["hoe gaat het? (tegen een groep)"], U),
    ("بخير", "b-xīr", ["goed", "het gaat goed"], U, "Letterlijk: *met het goede*."),
    ("الحمد لله", "l-ḥəmdu li-llāh", ["godzijdank", "God zij dank"], U, "Hoort er bijna altijd bij als je zegt dat het goed gaat."),
    ("ونتا؟", "u nta?", ["en jij? (tegen een man)"], U),
    ("ونتي؟", "u nti?", ["en jij? (tegen een vrouw)"], U),
    ("شكرا", "šukran", ["dank je", "bedankt"], U),
    ("بلا جميل", "bla jmīl", ["graag gedaan"], U, "Letterlijk: *zonder gunst*, dus: het was geen moeite."),
    ("مرحبا", "mərḥba", ["welkom"], U, "In Marokko vooral *welkom*. Voor *hallo* zeg je {ar|سلام}."),
    ("بسلامة", "b-slāma", ["tot ziens", "dag"], U, "Letterlijk: *met veiligheid*. Alleen bij het weggaan."),
    ("تصبح على خير", "təṣbəḥ ʿla xīr", ["welterusten", "slaap lekker"], U, "Tegen een vrouw: {ar|تصبحي على خير} (*təṣbḥi ʿla xīr*)."),
])
for i, alt in {7: ["كيداير", "كداير"], 8: ["كيدايرة", "كدايرة"], 9: ["كيدايرين", "كدايرين"], 2: ["سلام عليكم"], 5: ["مساء الخير"], 12: ["و نتا", "وأنتا"], 13: ["و نتي", "وأنتي"], 17: ["بالسلامة"]}.items():
    woorden[i - 1]["alt"] = alt
woorden[17]["review"] = {"status": "onzeker", "note": "Transliteratie van de vrouwelijke vorm (təṣbḥi) laten bevestigen."}

grammatica = [
    gram("Een groet en zijn vaste antwoord",
        vb(("السلام عليكم. — وعليكم السلام.", "s-salāmu ʿlīkum. — u ʿlīkum s-salām.", "Goedendag. — Goedendag."),
           ("لاباس؟ — لاباس، الحمد لله.", "lābās? — lābās, l-ḥəmdu li-llāh.", "Alles goed? — Alles goed, godzijdank.")),
        tekst("Veel groeten in het Darija komen in **paren**: op de ene zin hoort een vast antwoord. Je hoeft dus niet na te denken over een antwoord, je leert de twee samen.",
              "Kijk goed naar het eerste paar. In het antwoord draait de volgorde om: {ar|السلام عليكم} wordt {ar|وعليكم السلام}, met {ar|و} (*u*, \"en\") ervoor."),
        tabel(["Iemand zegt", "Jij antwoordt", "Wanneer"], [
            ["السلام عليكم|s-salāmu ʿlīkum", "وعليكم السلام|u ʿlīkum s-salām", "altijd goed, ook tegen onbekenden"],
            ["سلام|slām", "سلام|slām", "vrienden en familie"],
            ["صباح الخير|ṣbāḥ l-xīr", "صباح الخير|ṣbāḥ l-xīr", "'s ochtends"],
            ["لاباس؟|lābās?", "لاباس، الحمد لله|lābās, l-ḥəmdu li-llāh", "na de groet"],
            ["شكرا|šukran", "بلا جميل|bla jmīl", "bij bedanken"],
            ["بسلامة|b-slāma", "بسلامة|b-slāma", "bij het weggaan"]], [0, 1]),
        waarom("Een begroeting is in Marokko een klein ritueel. Na de groet volgen bijna altijd een of twee vragen (*lābās?*, *ki dāyr?*). Die zijn beleefdheid, net als \"alles goed?\" bij ons. Je antwoordt dus kort en positief, en vraagt het terug."),
        letop("{ar|لاباس} is vraag én antwoord. Alleen je toon verschilt: omhoog is de vraag, vlak of omlaag is het antwoord.")),
    gram("Tegen een man, een vrouw of een groep",
        vb(("كي داير؟", "ki dāyr?", "Hoe gaat het? (tegen een man)"),
           ("كي دايرة؟", "ki dāyra?", "Hoe gaat het? (tegen een vrouw)"),
           ("كي دايرين؟", "ki dāyrīn?", "Hoe gaat het? (tegen een groep)")),
        tekst("In het Nederlands zeg je tegen iedereen \"hoe gaat het?\". In het Darija **verandert het woord mee** met degene tegen wie je praat. Het begin blijft gelijk, alleen het einde verschilt:"),
        tabel(["Tegen", "Einde", "Hoe gaat het?", "En jij / jullie?"], [
            ["een man", "niets", "كي داير؟|ki dāyr?", "ونتا؟|u nta?"],
            ["een vrouw", "-a (ة)", "كي دايرة؟|ki dāyra?", "ونتي؟|u nti?"],
            ["een groep", "-īn (ين)", "كي دايرين؟|ki dāyrīn?", "ونتوما؟|u ntuma?"]], [2, 3]),
        waarom("{ar|داير} gedraagt zich als een bijvoeglijk naamwoord, en die passen zich in het Darija altijd aan. Dezelfde uitgangen, **-a** voor vrouwelijk en **-īn** voor een groep, kom je in bijna elke les weer tegen. Wat je hier leert, gebruik je dus nog honderden keren."),
        letop("Let op wie je **aanspreekt**, niet op wie je zelf bent. Een vrouw die een man begroet, zegt {ar|كي داير؟}. En {ar|بخير} verandert nooit: man, vrouw en groep zeggen allemaal *b-xīr*.")),
    gram("Klanken die het Nederlands niet heeft",
        tekst("Het Arabische schrift ken je al, maar Darija klinkt anders dan je misschien verwacht. Dit zijn de klanken uit deze les waar je op moet letten:"),
        tabel(["Letter", "In deze cursus", "Hoe klinkt het?", "Voorbeeld"], [
            ["ح", "ḥ", "een hese h, diep uit de keel, alsof je op een bril ademt", "صباح|ṣbāḥ"],
            ["خ", "x", "de harde g van 'lachen'", "بخير|b-xīr"],
            ["ع", "ʿ", "je knijpt je keel even samen; oefen met een lange a", "عليكم|ʿlīkum"],
            ["ص", "ṣ", "een donkere, zware s", "صباح|ṣbāḥ"],
            ["", "ə", "de doffe klinker van 'de', heel kort", "مرحبا|mərḥba"]], [0, 3]),
        waarom("Darija slikt korte klinkers in. Daardoor staan er vaak twee of drie medeklinkers achter elkaar, zoals in *slām* en *bla jmīl*. Zeg er geen extra klinker tussen: het is *slām*, niet *salām*. Dat ritme maakt dat je Marokkaans klinkt."),
        letop("Darija heeft **geen officiële spelling**. In berichten zie je hetzelfde woord op verschillende manieren, zoals {ar|كي داير} en {ar|كيداير}. In deze cursus krijgt elk woord één vaste vorm, maar gangbare varianten rekent de app ook goed. Kijk voor de uitspraak altijd naar de transliteratie.")),
    gram("Gesprek: Youssef komt Salma tegen",
        vb(("سلام سلمى! لاباس؟", "slām Salma! lābās?", "Hoi Salma! Alles goed?"),
           ("لاباس، الحمد لله. كي داير؟", "lābās, l-ḥəmdu li-llāh. ki dāyr?", "Alles goed, godzijdank. Hoe gaat het met jou?"),
           ("بخير، شكرا. ونتي؟", "b-xīr, šukran. u nti?", "Goed, dank je. En met jou?"),
           ("بخير، الحمد لله.", "b-xīr, l-ḥəmdu li-llāh.", "Goed, godzijdank."),
           ("بسلامة!", "b-slāma!", "Tot ziens!")),
        tekst("Zoek in het gesprek deze drie dingen terug:",
              "**1.** Salma zegt {ar|كي داير؟}, want ze praat tegen een man. **2.** Youssef vraagt {ar|ونتي؟}, want hij praat tegen een vrouw. **3.** Allebei zeggen ze {ar|بخير}, zonder verschil."),
        letop("Lees het gesprek eerst hardop met de transliteratie. Dek die daarna af en lees alleen het Arabisch.")),
]

G, A, K, V, D = "da-groeten", "da-aanspreken", "da-klanken", "da-woorden", "da-gesprek"
oefeningen = [
    ("Woorden herkennen", [
        ko(V, [("سلام", "hallo", W(1)), ("بخير", "goed", W(10)), ("شكرا", "dank je", W(14)), ("بسلامة", "tot ziens", W(17)), ("مرحبا", "welkom", W(16))]),
        mk(V, "Wat betekent {ar|صباح الخير}?", ["goedemorgen", "goedenavond", "welterusten"], "{ar|صباح} (*ṣbāḥ*) is de ochtend.", woord=W(4)),
        mk(V, "Wat betekent {ar|بلا جميل}?", ["graag gedaan", "dank je", "alles goed"], "Je zegt {ar|بلا جميل} als iemand je bedankt.", woord=W(15)),
        lu(V, "شكرا", "Wat hoor je?", ["dank je", "tot ziens", "welkom"], "Je hoorde {ar|شكرا} (*šukran*)."),
        lu(V, "مسا الخير", "Wat hoor je?", ["goedenavond", "goedemorgen", "graag gedaan"], "Je hoorde {ar|مسا الخير} (*msa l-xīr*)."),
        mk(K, "Welke klank staat er in {ar|بخير}?", ["x, zoals de g in *lachen*", "ḥ, een hese h", "ʿ, een samengeknepen keel"], "De {ar|خ} schrijven we als *x*: *b-xīr*.", woord=W(10)),
    ]),
    ("Het juiste antwoord geven", [
        mk(G, "Iemand zegt {ar|السلام عليكم}. Wat antwoord je?", ["وعليكم السلام", "بلا جميل", "بسلامة"], "In het antwoord draait de volgorde om, met {ar|و} (\"en\") ervoor.", woord=W(3)),
        mk(G, "Je verlaat een winkel. Wat zeg je?", ["بسلامة", "مرحبا", "صباح الخير"], "{ar|بسلامة} zeg je alleen bij het weggaan.", woord=W(17)),
        iv(G, "لاباس، ___ لله.", "Alles goed, godzijdank.", ["الحمد", "الخير", "السلام"], "الحمد", "De vaste uitdrukking is {ar|الحمد لله} (*l-ḥəmdu li-llāh*).", woord=W(11)),
        iv(G, "صباح ___!", "Goedemorgen!", ["الخير", "السلام", "الحمد"], "الخير", "{ar|صباح الخير} is letterlijk *ochtend van het goede*.", woord=W(4)),
        mk(G, "Je vriend zegt {ar|شكرا}. Wat antwoord je?", ["بلا جميل", "لاباس؟", "وعليكم السلام"], "Op {ar|شكرا} hoort {ar|بلا جميل}.", woord=W(15)),
        od(D, "Goed, godzijdank. En jij? (tegen een vrouw)", ["بخير", "الحمد", "لله", "ونتي؟"], "Eerst je antwoord, dan {ar|الحمد لله}, dan vraag je het terug."),
    ]),
    ("Een man, een vrouw of een groep", [
        vv(A, "Vraag \"hoe gaat het?\" aan:", [("je broer", "كي داير", "ki dāyr"), ("je moeder", "كي دايرة", "ki dāyra"), ("je vrienden", "كي دايرين", "ki dāyrīn")], "Man: geen uitgang. Vrouw: *-a*. Groep: *-īn*."),
        vv(A, "Vraag terug: \"en jij?\"", [("tegen Karim", "ونتا", "u nta"), ("tegen Fatima", "ونتي", "u nti")], "Tegen een man {ar|ونتا}, tegen een vrouw {ar|ونتي}."),
        mk(A, "Salma groet haar broer. Wat zegt ze?", ["كي داير؟", "كي دايرة؟", "كي دايرين؟"], "Het gaat om degene die je aanspreekt: een man. Dat Salma zelf een vrouw is, maakt niet uit.", woord=W(7)),
        mk(A, "Fatima antwoordt dat het goed gaat. Wat zegt ze?", ["بخير", "بخيرة", "بخيرين"], "{ar|بخير} verandert nooit.", woord=W(10)),
        lu(A, "كي دايرين؟", "Tegen wie praat deze persoon?", ["een groep", "een man", "een vrouw"], "Je hoorde *-īn* aan het eind, dus een groep."),
    ]),
    ("Vertalen", [
        an(G, "سلام، لاباس؟", ["hoi, alles goed?", "hallo, alles goed?", "hoi, gaat het goed?", "hallo, gaat het goed?"], "{ar|سلام} is de losse groet, {ar|لاباس؟} vraagt of alles goed is.", tr="slām, lābās?"),
        an(D, "بخير، شكرا. ونتا؟", ["goed, dank je. en jij?", "goed, bedankt. en jij?", "het gaat goed, dank je. en jij?", "goed, dank je. en met jou?", "goed, bedankt. en met jou?", "goed, dank je wel. en jij?"], "{ar|و} is \"en\", {ar|نتا} is \"jij\" tegen een man.", tr="b-xīr, šukran. u nta?"),
        na(G, "Goedemorgen!", "صباح الخير", "*ṣbāḥ l-xīr*: met {ar|ص} en {ar|ح}.", woord=W(4)),
        na(G, "Tot ziens!", ["بسلامة", "بالسلامة"], "*b-slāma*, letterlijk \"met veiligheid\".", woord=W(17)),
        na(A, "Hoe gaat het? (tegen een vrouw)", ["كي دايرة", "كيدايرة", "كدايرة"], "Tegen een vrouw komt er *-a* achter: *ki dāyra*.", woord=W(8)),
        na(G, "Goed, godzijdank.", ["بخير الحمد لله", "لاباس الحمد لله"], "{ar|بخير} of {ar|لاباس}, gevolgd door {ar|الحمد لله}.", woord=W(11)),
    ]),
    ("Zelf spreken", [
        sb(D, "Je komt een buurvrouw tegen. Speel het gesprek hardop na, met beide rollen: groet haar, vraag hoe het gaat, antwoord op haar vraag en neem afscheid.",
           [("السلام عليكم. كي دايرة؟", "s-salāmu ʿlīkum. ki dāyra?", "Goedendag. Hoe gaat het?"),
            ("وعليكم السلام. بخير، الحمد لله. ونتا؟", "u ʿlīkum s-salām. b-xīr, l-ḥəmdu li-llāh. u nta?", "Goedendag. Goed, godzijdank. En jij?"),
            ("لاباس، الحمد لله. بسلامة!", "lābās, l-ḥəmdu li-llāh. b-slāma!", "Alles goed, godzijdank. Tot ziens!")],
           ["Ik begon met een groet en gaf het vaste antwoord.", "Ik gebruikte de vorm voor een vrouw: *ki dāyra*.", "Ik zei *l-ḥəmdu li-llāh* na mijn antwoord.", "Ik sprak de *x* in *b-xīr* uit als de g in *lachen*.", "Ik sloot af met *b-slāma*."],
           "Ben jij een vrouw, dan vraagt je buurvrouw {ar|ونتي؟} in plaats van {ar|ونتا؟}.", modus="spreken"),
    ]),
]
toets = [
    ko(V, [("مرحبا", "welkom", W(16)), ("مسا الخير", "goedenavond", W(5)), ("الحمد لله", "godzijdank", W(11)), ("بلا جميل", "graag gedaan", W(15))]),
    mk(V, "Wat betekent {ar|تصبح على خير}?", ["welterusten", "goedemorgen", "tot ziens"], "Je zegt het bij het slapengaan.", woord=W(18)),
    mk(G, "Wat is het vaste antwoord op {ar|السلام عليكم}?", ["وعليكم السلام", "الحمد لله", "مرحبا"], "Omgekeerde volgorde, met {ar|و} ervoor.", woord=W(3)),
    mk(G, "Welk woord kan vraag én antwoord zijn?", ["لاباس", "شكرا", "بسلامة"], "{ar|لاباس؟ — لاباس.} Alleen je toon verschilt.", woord=W(6)),
    mk(A, "Je groet twee vrienden. Wat vraag je?", ["كي دايرين؟", "كي داير؟", "كي دايرة؟"], "Een groep krijgt *-īn*.", woord=W(9)),
    mk(K, "Hoe spreek je {ar|سلام} in het Darija uit?", ["slām", "salāmun", "sulām"], "Korte klinkers vallen weg: *slām*."),
    lu(V, "بسلامة", "Wat hoor je?", ["tot ziens", "hallo", "dank je"], "Je hoorde {ar|بسلامة} (*b-slāma*)."),
    lu(A, "كي دايرة؟", "Tegen wie praat deze persoon?", ["een vrouw", "een man", "een groep"], "Je hoorde *-a* aan het eind, dus een vrouw."),
    iv(G, "وعليكم ___.", "Goedendag. (als antwoord)", ["السلام", "الخير", "الحمد"], "السلام", "{ar|وعليكم السلام} is het vaste antwoord.", woord=W(3)),
    vv(A, "Vraag \"hoe gaat het?\" aan:", [("een man", "كي داير", "ki dāyr"), ("een vrouw", "كي دايرة", "ki dāyra"), ("een groep", "كي دايرين", "ki dāyrīn")], "Geen uitgang, *-a*, *-īn*."),
    od(D, "Alles goed, godzijdank. En jij? (tegen een man)", ["لاباس", "الحمد", "لله", "ونتا؟"], "Antwoord, {ar|الحمد لله}, en dan de vraag terug."),
    an(G, "مسا الخير", ["goedenavond", "goedemiddag", "goeden avond"], "{ar|مسا} (*msa*) is de namiddag en avond.", tr="msa l-xīr", woord=W(5)),
    na(A, "En jij? (tegen een vrouw)", "ونتي", "*u nti*: {ar|و} (\"en\") + {ar|نتي}.", woord=W(13)),
    na(G, "Dank je.", "شكرا", "*šukran*.", woord=W(14)),
]
save(1, 1, "L01", "les", "Begroeten en afscheid", "Iemand tegenkomen, vragen hoe het gaat en weer weggaan",
     ["iemand begroeten en het vaste antwoord geven.", "vragen hoe het gaat, aan een man, een vrouw of een groep.", "zeggen dat het goed gaat, bedanken en afscheid nemen."],
     woorden, grammatica, oefeningen, toets)
