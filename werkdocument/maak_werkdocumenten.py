#!/usr/bin/env python3
"""
maak_werkdocumenten.py
Genereert het werkdocument voor les 19 "De naambadge" (Onthaal 2, NovaDepot, 3ORLO en 4ORLOa/b):

  ON2_Naambadge.docx   het werkdocument dat de leerling INLEVERT (wordt in Classroom een Google-document,
                       een kopie voor elke leerling)
  sleutel/ON2_Naambadge - verbetersleutel.docx   het ingevulde werkdocument voor Jonas (niet op GitHub)

Gebruik:  python3 maak_werkdocumenten.py     (vereist python-docx en Pillow; huisstijl.py, go-dalton-gent.png en
          ../assets/novadepot-logo.png staan ernaast)

Geen zip en geen losse bestanden: het logo komt van de lespagina (rechtsklikken › Afbeelding kopiëren), alles wat de
leerling maakt, maakt hij IN dit werkdocument.

LET OP bij aanpassen:
 - Alle namen, bedrijven en gegevens zijn verzonnen; de gsm-nummers en nummerplaten zijn zichtbaar fictief, de
   e-mailadressen eindigen op .example.
 - Het voorbeeld (rij *naam*) staat al ingevuld, in het grijs. Laat het ingevuld.
 - De badgekaders zijn een tabel van één cel van 8,5 x 5,5 cm (het formaat van een visitekaartje) met een stippelrand
   (om te knippen). De hoogte is een minimum: een te groot logo laat het kader groeien in plaats van tekst af te knippen.
   Na het omzetten naar Google Documenten blijft de maat behouden (zie README, § 2b).
 - Elk antwoord staat in een eigen vak, en elk vak hoort bij één criterium van lesvoorbereiding § 22
   (_afspraken/verbeteren.md, *Een les die je kan verbeteren*). Wijzig je de vakken, wijzig dan § 14 en § 22 en ANTWOORDEN.
 - De punten in deel 4 (4 · 1 · 2 · 3 · 2 · 2 · 2 · 2 · 2 = 20) komen overeen met lesvoorbereiding § 22.
 - Het codewoord (BADGEHOUDER) staat bovenaan deel 4. De lespagina toont het pas als de zelftest juist is.
 - De tekeningen (drie badges A, B en C; het bouwplan) worden hier met Pillow getekend en niet bewaard.
"""
import os
import tempfile

from PIL import Image, ImageDraw, ImageFont

import huisstijl as hs
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
UIT = os.path.join(HERE, "ON2_Naambadge.docx")
LOGO = os.path.join(HERE, "..", "assets", "novadepot-logo.png")
B = hs.BREEDTE

# De criteria van lesvoorbereiding § 22 (samen 20): 4 · 1 · 2 · 3 · 2 · 2 · 2 · 2 · 2
CRITERIA = [
    ("Deel 1, vraag 1: bij elk van de 8 gegevens staat Ja of Nee, en de privégegevens zeggen Nee.", 4),
    ("Deel 1, vraag 2: ik leg uit waarom het gsm-nummer niet op de badge staat.", 1),
    ("Deel 1, vraag 3: ik koos de goede badge, met twee redenen.", 2),
    ("Deel 2: het logo staat in de badge van Yasmine, past in het kader en is niet uitgerekt.", 3),
    ("Deel 2: BEZOEKER staat in een blauwe band; de naam is de grootste tekst en vet.", 2),
    ("Deel 2: het bedrijf, Komt voor: Tom Peeters en de datum staan op de badge, en geen privégegevens.", 2),
    ("Deel 3: de badge van Dirk heeft het logo, LEVERANCIER in een oranje band, en de naam groot en vet.", 2),
    ("Deel 3: het bedrijf, Toegang: alleen de laadkade en de datum staan op de badge, en vraag 2 is juist.", 2),
    ("Deel 4: het codewoord en de exitvraag zijn ingevuld.", 2),
]


# ---------------------------------------------------------------- tekeningen (Pillow)
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIAL_VET = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
PX_CM = 118            # 300 dpi
BLAUW, ORANJE = (46, 98, 198), (232, 124, 20)
NAVY, GRIJS, LIJN = (42, 57, 115), (95, 99, 104), (167, 177, 222)


def lettertype(vet, px):
    return ImageFont.truetype(ARIAL_VET if vet else ARIAL, px)


def gecentreerd(d, x_midden, y, tekst, font, kleur=(31, 31, 31)):
    breedte = d.textlength(tekst, font=font)
    d.text((x_midden - breedte / 2, y), tekst, font=font, fill=kleur)


def badge_tekening(w, regels, logo=True, band=None, schaal=1.0):
    """Een badge van w px breed (verhouding 8,5 : 5,5). regels: lijst van (tekst, grootte, vet). band: (tekst, kleur)."""
    h = int(w * 5.5 / 8.5)
    im = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, w - 3, h - 3), radius=int(w * .03), outline=(120, 124, 130), width=3)
    y = int(h * .06)
    if logo:
        lg = Image.open(LOGO).convert("RGBA")
        lw = int(w * .40)
        lg = lg.resize((lw, int(lw * lg.height / lg.width)), Image.LANCZOS)
        im.paste(lg, (int(w * .05), y), lg)
        y += lg.height + int(h * .05)
    else:
        y += int(h * .10)
    if band:
        bh = int(h * .12)
        d.rectangle((int(w * .05), y, w - int(w * .05), y + bh), fill=band[1])
        gecentreerd(d, w / 2, y + int(bh * .1), band[0], lettertype(True, int(bh * .78)), (255, 255, 255))
        y += bh + int(h * .05)
    for tekst, px, vet in regels:
        px = int(px * schaal)
        gecentreerd(d, w / 2, y, tekst, lettertype(vet, px))
        y += int(px * 1.5)
    return im


def tekening_abc(pad):
    """Drie badges voor Yasmine (A, B, C), naast elkaar, 17 cm breed."""
    bw = 640
    marge, tussen = 20, 50
    totaal = marge * 2 + 3 * bw + 2 * tussen
    im = Image.new("RGB", (totaal, int(bw * 5.5 / 8.5 * 0.82) + 110), "white")
    d = ImageDraw.Draw(im)
    badges = [
        ("A", badge_tekening(bw, [("Yasmine Lambrecht", 25, False), ("Koeltechniek Verhaeghe", 25, False),
                                  ("Komt voor: Tom Peeters", 25, False), ("3 december 2026", 25, False)])),
        ("B", badge_tekening(bw, [("Yasmine Lambrecht", 50, True), ("Koeltechniek Verhaeghe", 28, False),
                                  ("Komt voor: Tom Peeters", 28, False), ("3 december 2026", 28, False)],
                             band=("BEZOEKER", BLAUW))),
        ("C", badge_tekening(bw, [("Yasmine Lambrecht", 46, True), ("Koeltechniek Verhaeghe", 26, False),
                                  ("0499 00 00 17", 26, False), ("Komt voor: Tom Peeters", 26, False),
                                  ("3 december 2026", 26, False)], logo=False, band=("BEZOEKER", BLAUW))),
    ]
    for i, (letter, b) in enumerate(badges):
        x = marge + i * (bw + tussen)
        d.text((x + bw / 2 - 18, 6), letter, font=lettertype(True, 62), fill=NAVY)
        im.paste(b.crop((0, 0, bw, int(b.height * 0.82))), (x, 100))
    im.save(pad, dpi=(300, 300))


def tekening_bouwplan(pad):
    """Het bouwplan van een bezoekersbadge, op ware grootte (8,5 x 5,5 cm), met de onderdelen genummerd."""
    bw = int(8.5 * PX_CM)
    totaal = int(17 * PX_CM)
    h = int(5.5 * PX_CM) + 20
    im = Image.new("RGB", (totaal, h), "white")
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 4, 4, bw, int(5.5 * PX_CM) + 4
    # stippelrand
    for x in range(x0, x1, 14):
        d.line((x, y0, min(x + 7, x1), y0), fill=(95, 99, 104), width=3)
        d.line((x, y1, min(x + 7, x1), y1), fill=(95, 99, 104), width=3)
    for y in range(y0, y1, 14):
        d.line((x0, y, x0, min(y + 7, y1)), fill=(95, 99, 104), width=3)
        d.line((x1, y, x1, min(y + 7, y1)), fill=(95, 99, 104), width=3)
    pad_x = 36
    font = lettertype(True, 26)

    def nummer(n, cx, cy):
        d.ellipse((cx - 17, cy - 17, cx + 17, cy + 17), fill=NAVY)
        gecentreerd(d, cx, cy - 15, str(n), lettertype(True, 26), (255, 255, 255))

    # 1 logo (grijs vak links boven)
    d.rounded_rectangle((pad_x, 28, pad_x + 300, 28 + 70), radius=10, fill=(228, 232, 246), outline=LIJN, width=3)
    gecentreerd(d, pad_x + 150, 44, "logo", lettertype(False, 36), NAVY)
    nummer(1, pad_x + 300 + 6, 28)
    # 2 band
    d.rectangle((pad_x, 120, bw - pad_x, 168), fill=BLAUW)
    gecentreerd(d, bw / 2, 128, "BEZOEKER", lettertype(True, 36), (255, 255, 255))
    nummer(2, bw - pad_x - 6, 120)
    # 3 naam
    gecentreerd(d, bw / 2, 195, "Naam", lettertype(True, 58), NAVY)
    nummer(3, bw / 2 + 120, 200)
    # 4 bedrijf · 5 komt voor · 6 datum
    for n, tekst, y in ((4, "Bedrijf", 275), (5, "Komt voor: collega", 355), (6, "Datum", 435)):
        gecentreerd(d, bw / 2, y, tekst, lettertype(False, 36), (31, 31, 31))
        nummer(n, bw / 2 + 36 + d.textlength(tekst, font=lettertype(False, 36)) / 2 + 12, y + 20)
    # rechts: de lijst
    x = bw + 70
    d.text((x, 10), "Bouwplan van een badge", font=lettertype(True, 38), fill=NAVY)
    lijst = ["Logo: links boven, klein", "Soort: BEZOEKER in een blauwe band", "Naam: de grootste tekst, vet",
             "Bedrijf van de bezoeker", "Komt voor: de collega", "Datum van het bezoek"]
    for i, t in enumerate(lijst, start=1):
        y = 80 + (i - 1) * 62
        nummer(i, x + 17, y + 20)
        d.text((x + 50, y), t, font=lettertype(False, 30), fill=(31, 31, 31))
    im.save(pad, dpi=(300, 300))


# ---------------------------------------------------------------- het badgekader
def stippelrand(cel):
    """Een stippellijn rondom de cel: een badge om uit te knippen."""
    tcPr = cel._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for kant in ("top", "left", "bottom", "right"):
        e = OxmlElement("w:" + kant)
        e.set(qn("w:val"), "dotted")
        e.set(qn("w:sz"), "12")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "5F6368")
        b.append(e)
    tcPr.append(b)


def badgekader(doc):
    """Een tabel van één cel, 8,5 x 5,5 cm (formaat visitekaartje), met een stippelrand. De cel is een vak
    (lichtblauw): daar typt de leerling en plakt hij het logo. De hoogte is een minimum."""
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    hs.randen(t)
    hs.breedtes(t, [8.5])
    cel = t.rows[0].cells[0]
    hs.vak(cel)
    stippelrand(cel)
    hs.marges(cel, boven=0.2, onder=0.2, links=0.25, rechts=0.25)
    hs.hoogte(t.rows[0], 5.5)
    hs.niet_splitsen(t)
    hs.ruimte(doc, 6)
    return t


def afbeelding(doc, pad, breedte_cm):
    p = doc.add_paragraph()
    hs.zonder_ruimte(p)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(pad, width=Cm(breedte_cm))
    hs.ruimte(doc, 4)
    return p


def werkdocument(map_tekeningen):
    """In de huisstijl van 26-11-2026 (huisstijl.py): per deel de opdracht, het materiaal en de vragen met cijfers; de
    uitleg staat op de lespagina, in het blauwe kader van de stap. Elk deel op een eigen blad."""
    abc = os.path.join(map_tekeningen, "abc.png")
    bouwplan = os.path.join(map_tekeningen, "bouwplan.png")
    tekening_abc(abc)
    tekening_bouwplan(bouwplan)

    doc = hs.nieuw_document()
    doc.core_properties.title = "Onthaal 2 - De naambadge - werkdocument"
    doc.core_properties.author = "Toegepaste Informatica"
    hs.kopblok(doc, "NAAMBADGE NOVADEPOT", punten=20)

    hs.kader(doc, "Een bericht van Lotte Maes, personeelsdienst NovaDepot: op donderdag 3 december 2026 komen twee mensen die een badge nodig hebben", [
        ("Yasmine Lambrecht:", "technieker bij Koeltechniek Verhaeghe. Ze komt om 10.00 uur voor Tom Peeters, voor het "
                              "onderhoud van de koelcel. Haar gsm: 0499 00 00 17. Ze komt met de auto, nummerplaat "
                              "1-XXX-017. Ze is allergisch voor noten (voor de lunch)."),
        ("Dirk Vervaet:", "chauffeur bij Transport De Leie. Hij brengt om 13.30 uur pallets naar de laadkade. Zijn "
                          "geboortedatum: 12-04-1981. Zijn e-mail: dirk.vervaet@transportdeleie.example."),
    ])

    # ---- Deel 1: wat hoort op de badge?
    hs.deel(doc, 1, "Wat hoort op de badge?")
    hs.opdracht(doc, "Lees het bericht van Lotte. Kies wat op de badge van Yasmine hoort.")
    hs.vraag(doc, "1.  Hoort het op de badge van Yasmine? Typ Ja of Nee. De eerste rij is een voorbeeld.")
    hs.tabel(doc, ["Gegeven", "Bij Yasmine", "Op de badge?"], [
        ("naam", "Yasmine Lambrecht", "Ja"),
        ("bedrijf", "Koeltechniek Verhaeghe", ""),
        ("soort badge", "bezoeker", ""),
        ("datum", "donderdag 3 december 2026", ""),
        ("komt voor", "Tom Peeters", ""),
        ("uur van aankomst", "10.00 uur", ""),
        ("gsm-nummer", "0499 00 00 17", ""),
        ("nummerplaat", "1-XXX-017", ""),
        ("allergie", "allergisch voor noten", ""),
    ], [4.0, B - 4.0 - 3.4, 3.4], invul=(2,), voorbeeld_rij=1, rijhoogte=0.6, klein=(0, 1))
    hs.vraag(doc, "2.  Yasmine draagt haar badge de hele dag, ook in de kantine. Waarom zet je haar gsm-nummer niet op "
                  "haar badge? Eén zin, kort mag.")
    hs.antwoordvak(doc, 0.9)
    hs.vraag(doc, "3.  Dit zijn drie badges voor Yasmine. Welke is goed? Geef twee redenen.")
    afbeelding(doc, abc, 12.5)
    hs.tabel(doc, ["Welke badge? (A, B of C)", "Reden 1", "Reden 2"], [("", "", "")],
             [3.8, (B - 3.8) / 2, (B - 3.8) / 2], invul=(0, 1, 2), rijhoogte=1.2)

    # ---- Deel 2: de badge van Yasmine
    hs.deel(doc, 2, "De badge van Yasmine")
    hs.opdracht(doc, "Maak de badge van Yasmine, de bezoeker. Het bouwplan toont waar alles komt.")
    afbeelding(doc, bouwplan, B)
    hs.vraag(doc, "1.  Maak de badge in het lichtblauwe kader. De stippellijn is om te knippen.")
    badgekader(doc)

    # ---- Deel 3: de badge van Dirk
    hs.deel(doc, 3, "De badge van Dirk")
    p = hs.opdracht(doc, "Maak de badge van Dirk, de leverancier. Dezelfde stappen als in deel 2.")
    for zin in ("De soort is LEVERANCIER, in een oranje band.",
                "In plaats van Komt voor typ je: Toegang: alleen de laadkade."):
        p.add_run().add_break()
        p.add_run(zin).bold = True
    hs.vraag(doc, "1.  Maak de badge in het lichtblauwe kader.")
    badgekader(doc)
    hs.vraag(doc, "2.  Wat staat er op de badge van Dirk dat niet op die van Yasmine staat? Waarom? Twee korte zinnen.")
    hs.antwoordvak(doc, 2.0)

    # ---- Deel 4: klaar
    hs.deel(doc, 4, "Klaar?")
    hs.opdracht(doc, "Typ het codewoord. Kruis aan wat klopt. Beantwoord de exitvraag.")
    hs.vraag(doc, "Het codewoord van de zelftest (stap 4 op de lespagina):")
    hs.antwoordvak(doc, 0.9)
    hs.controletabel(doc, CRITERIA)
    hs.vraag(doc, "Exitvraag: Lotte zette het logo te groot in een document. Hoe maak je het kleiner zonder dat het "
                  "uitrekt? Eén zin, kort mag.")
    hs.antwoordvak(doc, 1.4)

    # ---- Extra
    hs.deel(doc, None, "Extra — niet verplicht")
    hs.opdracht(doc, "Maak een badge voor jezelf als jobstudent bij NovaDepot. De soort is JOBSTUDENT, in een groene "
                     "band. Zet er geen privégegevens op.")
    hs.vraag(doc, "1.  Maak je badge in het lichtblauwe kader.")
    badgekader(doc)

    doc.save(UIT)


# ---- De verbetersleutel: hetzelfde werkdocument, elk lichtblauw vak ingevuld met het verwachte antwoord
# Uit lesvoorbereiding § 14 en § 22 (en README § 4). Het bestand komt in werkdocument/sleutel/ (niet op GitHub:
# .gitignore) en gaat met _tools/zet_sleutel_klaar.py als privé Google-document naar Jonas' Drive.
SLEUTEL = os.path.join(HERE, "sleutel", "ON2_Naambadge - verbetersleutel.docx")
TELT_NIET = hs.TELT_NIET
ANTWOORDEN = [
    # Deel 1, vraag 1 (4 punten: 0,5 per rij, 8 rijen)
    "Ja",
    "Ja",
    "Ja",
    "Ja",
    "Nee   (het uur staat niet in de huisregel: alleen logo, naam, bedrijf, soort en datum, en Komt voor of Toegang)",
    "Nee   (privé)",
    "Nee   (privé)",
    "Nee   (privé: gezondheid)",
    # Deel 1, vraag 2 (1 punt)
    "Iedereen die haar tegenkomt kan de badge lezen, en een gsm-nummer is een privégegeven (ook goed: dan kan iedereen "
    "haar bellen)." + TELT_NIET + "'omdat het niet nodig is' of 'omdat het te lang is', zonder iets over lezen of privé.",
    # Deel 1, vraag 3 (2 punten: letter 1, elke reden 0,5)
    "B   (1 punt)",
    "B heeft het logo en de soort badge (BEZOEKER), of: de naam staat groot en vet, of: Komt voor staat erop "
    "(0,5 per juiste reden, hoogstens 2 samen met de letter)",
    "B heeft geen gsm-nummer (privé), of een andere reden uit de lijst hierboven"
    + TELT_NIET + "'B ziet er mooi uit'.",
    # Deel 2 (7 punten: logo 3 · band en naam 2 · bedrijf, Komt voor, datum, geen privé 2)
    "[logo NovaDepot linksboven, klein, niet uitgerekt (verhouding ± 4,2 : 1), past in het kader] · BEZOEKER in een "
    "blauwe markering · Yasmine Lambrecht (de grootste tekst, minstens 18 pt, vet) · Koeltechniek Verhaeghe · "
    "Komt voor: Tom Peeters · 3 december 2026 (ook 03-12-2026)   (geen gsm-nummer, nummerplaat of allergie)"
    + TELT_NIET + "het lettertype, de exacte grootte, welke tint blauw, een tikfout in de naam.",
    # Deel 3, vraag 1 (2 punten logo/band/naam + 1 bedrijf/Toegang/datum)
    "[logo, klein] · LEVERANCIER in een oranje markering · Dirk Vervaet (groot, vet) · Transport De Leie · "
    "Toegang: alleen de laadkade · 3 december 2026   (geen geboortedatum, e-mail of uur)"
    + TELT_NIET + "de tint oranje, het lettertype.",
    # Deel 3, vraag 2 (1 punt)
    "Op de badge van Dirk staat Toegang: alleen de laadkade (en LEVERANCIER in een oranje band), op die van Yasmine "
    "Komt voor: Tom Peeters (0,5). Dirk mag alleen naar de laadkade, Yasmine loopt mee met een collega: de badge zegt "
    "waar je mag komen (0,5)." + TELT_NIET + "'omdat hij een andere naam heeft', of een antwoord zonder de laadkade.",
    # Deel 4: codewoord (−2 als het leeg of fout is; een tikfout telt als juist)
    "BADGEHOUDER",
    # Deel 4: controletabel, kolom Klopt?
    *["x"] * 9,
    # Deel 4: exitvraag (telt alleen als ingevuld)
    "Ik sleep aan een hoekje van het logo, niet aan een zijkant: dan blijft de verhouding gelijk (ook goed: Ctrl + Z "
    "als het uitrekt)." + TELT_NIET + "'ik maak het kleiner' zonder hoekje.",
    # Extra (telt niet mee)
    "[logo] · JOBSTUDENT in een groene markering · de eigen naam (groot, vet) · NovaDepot · de datum   (geen privégegevens)",
]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        werkdocument(tmp)
    print("Gemaakt: ON2_Naambadge.docx")
    hs.sleutel(UIT, SLEUTEL, ANTWOORDEN, titel="ON2_Naambadge - verbetersleutel")
    print("Gemaakt: sleutel/ON2_Naambadge - verbetersleutel.docx (niet op GitHub)")
