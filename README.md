# Handleiding voor de leraar — Les 19: De naambadge

**Vak:** Toegepaste Informatica
**Doelgroep:** 3ORLO, 4ORLOa en 4ORLOb — 2de graad Organisatie en logistiek, arbeidsmarktgerichte finaliteit
**Lesduur:** 1 × 50 minuten: **10 minuten instructie + 40 minuten keuzewerktijd**
**Context:** NovaDepot (fictief), Onthaal 2: Lotte Maes (personeelsdienst) vraagt twee badges voor donderdag 3 december 2026, een voor een bezoeker (Yasmine Lambrecht) en een voor een leverancier (Dirk Vervaet)
**Waar:** lokaal 18 (Windows 11)
**Lesdag:** 3ORLO wo 2 december (2de uur, 9.15–10.05) · 4ORLOb wo 2 december (3de uur, 10.25–11.15) · 4ORLOa do 3 december (7de uur, 13.45–14.35)
**Kernleerplandoelen:** `BK2_02.11.04` (een eenvoudig toegangsbewijs voor de bezoeker) en `BK2_02.05.02` (tekstverwerking op basis van criteria; vandaag: afbeeldingen) · ondersteunend `BV2_04.02` en `BV2_04.04`
**Titel in Classroom:** Onthaal 2 — De naambadge · **Werkdocument:** ON2_Naambadge · deadline vrijdag 4 december 2026, 20.00 uur

<!-- Beginvragen (stap 1 van CONTEXT.md), beantwoord door Jonas op 01-12-2026:
     klassen 3ORLO, 4ORLOa, 4ORLOb · les 19 van het jaarplan (module 4), uur 2 van W13: 3ORLO wo 2-12 (2de uur),
     4ORLOb wo 2-12 (3de uur), 4ORLOa do 3-12 (7de uur) ("Les 18 + 19 zoals gepland") · vorige les: les 18, een dag
     eerder in elke klas → lesstart met retrieval van les 18 · lokaal 18, Windows 11 · werkdocument volgens de standaard,
     geen zip (het logo komt van de lespagina). -->

## 1. Inhoud van het pakket

```text
W13 - Les 19 - ORLO - De naambadge/
├── index.html              de lespagina: startpagina in beelden · route · drie stappen · Inleveren · Extra · checklist (8 taken)
├── presentatie.html        6 dia's voor het bord; dia 1 is de vaste startdia, dia 6 heeft kloktijden uit de planning
├── css/, js/               opmaak en interactie (zelftest + codewoord BADGEHOUDER in stap 4, kloktijden)
├── assets/                 novadepot-logo.png (het logo om te kopiëren) en .svg, Dalton-logo, lettertypes, mascotte, video/inleveren.mp4
├── werkdocument/
│   ├── ON2_Naambadge.docx          het werkdocument dat de leerling INLEVERT (een kopie per leerling)
│   ├── maak_werkdocumenten.py      genereert het docx en de verbetersleutel (python-docx, Pillow)
│   └── huisstijl.py, go-dalton-gent.png
├── lesvoorbereiding.md · dalton-lesfiche.html · lesdoelen.json · classroom.json · README.md
```

Geen zip en geen losse bestanden. De verbetersleutel (`werkdocument/sleutel/`) staat nooit op GitHub.

### 1b. Hoe de lespagina werkt

Volgens de regels van 19-11 en 26-11-2026: één kern (een logo in een document zetten en een badge maken), drie delen, één nieuwe
handeling, de uitleg in een blauw kader onderaan de stap, zes dia's.

- **Startpagina**: *Wat heb je nodig?* in drie beelden, *Dit maak je vandaag* (twee badges als skelet, zonder namen), *Na deze les kan je*, *Vast?*.
- **Stap 1** *Wat hoort op de badge?* (deel 1; blauw kader: de huisregel met de twee soorten en privégegevens) · **stap 2** *De badge van Yasmine*
  (deel 2; het logo staat er groot, met *Rechtsklik op het logo › Afbeelding kopiëren*; blauw kader: een afbeelding in een document) ·
  **stap 3** *De badge van Dirk* (deel 3; het logo opnieuw; blauw kader: een badge is een toegangsbewijs) · **stap 4** *Inleveren* (zelftest met
  drie vragen, daarna het codewoord **BADGEHOUDER**).
- Alle beelden zijn tekeningen in HTML en CSS (rechtsklikmenu, het logo met vierkantjes, de badges, de tabbladen); geen schermafbeeldingen.
- **De notitie van Lotte staat alleen in het werkdocument** (sinds 19-11-2026 staat een tekst om mee te werken daar en niet ook op de lespagina).

## 2. Klaarzetten

### Stap 1 — Publiceren via GitHub Pages

Gepubliceerd op 01-12-2026: repository `jonasdaltongent/Badge-NovaDepot`, Pages op `main`, map `/`:
- **Lespagina:** <https://jonasdaltongent.github.io/Badge-NovaDepot/>
- **Presentatie:** <https://jonasdaltongent.github.io/Badge-NovaDepot/presentatie.html>

### Stap 2 — De opdracht in Classroom, met de koppeling

Op 01-12-2026 als **concept** gemaakt per klas (`3ORLO 2027 - Informatica`, `4ORLOa 2027 - Informatica`, `4ORLOb 2027 - Informatica`), 20 punten, onderwerp *Digitale competenties* (opdracht-id's: 3ORLO 162877397317, 4ORLOa 25628552681, 4ORLOb 25628536053),
in te plannen een half uur vóór het lesuur (door de hoofdsessie): 3ORLO wo 2-12 om 8.45, 4ORLOb wo 2-12 om 9.55, 4ORLOa do 3-12 om 13.15. Bijlagen: de lespagina (link) en `ON2_Naambadge` (kopie per leerling).

```bash
python3 "/Volumes/Littlecisboy/Google drive/Toegepaste Informatica/_tools/zet_opdracht_klaar.py" "/Volumes/Littlecisboy/Google drive/Toegepaste Informatica/2026-2027/W13 - Les 19 - ORLO - De naambadge" --proef
```

### Stap 3 — Met de hand, als de koppeling niet werkt

Upload `werkdocument/ON2_Naambadge.docx` in Drive zelf (**Nieuw** › **Bestand uploaden**; met de instelling *Uploads converteren* wordt het een Google-document).
In Classroom: **Bijvoegen** › **Link** (de lespagina) en **Bijvoegen** › **Drive** (het werkdocument, **Een kopie maken voor elke leerling**).

### Afvinklijst vóór de les

- [ ] De lespagina en presentatie staan online (HTTP 200); de opdracht staat als concept klaar en is ingepland.
- [ ] Test in lokaal 18: rechtsklik op het logo op de lespagina › kopiëren, plakken in een tabelcel van Documenten, aan een hoekje slepen (de demo moet werken).
- [ ] Het wachtwoord van de klascomputers op het bord (staat nooit op een dia).
- [ ] Open `presentatie.html` op **dia 1 (*Zo start je*)** terwijl de leerlingen binnenkomen.
- [ ] Kopieer de Dalton-lesfiche uit `dalton-lesfiche.html` naar je planner.
- [ ] Optioneel: een paar badges afdrukken en in een badgehouder steken (afdrukken door de leerlingen: les 20).

### 2b. Nagelezen klikpaden

Staat sinds 01-12-2026 ook in `_afspraken/klikpaden.md`.

| Handeling | Klikpad / naam | Bron |
|---|---|---|
| Een afbeelding van een website kopiëren | rechtermuisknop op de afbeelding › **Kopiëren**; in het document **Plakken** (Ctrl + V). Het kan even duren voor ze verschijnt | Docs-help 97447, gelezen op 01-12-2026 met `lees_help.py` |
| De naam in het rechtsklikmenu van **Chrome** | de lespagina schrijft **Afbeelding kopiëren** | **niet nagekeken**: een menu van Chrome zelf is niet te automatiseren; de pak-bestanden van Chrome (nl) konden niet doorzocht worden. Nog na te kijken in lokaal 18 (`_vakinhoud/tekstverwerking.md`, *Nog na te kijken* 4) |
| Een afbeelding invoegen (andere weg) | **Invoegen** › **Afbeelding** (niet gebruikt in de les) | Docs-help 97447 |
| Precieze grootte | **Afbeeldingsopties** › **Grootte en rotatie** (niet gebruikt in de les) | Docs-help 97447 |
| Aan een hoekje slepen: blijft de verhouding gelijk? | de lespagina en de dia's zeggen **ja** | zie *Wat nog moet blijken* |
| Kleur van de band | werkbalk **Markeringskleur** (de markeerstift; niet **Achtergrondkleur**: dat is de kleur van de cel) | nagelezen in Documenten (Nederlands; de namen in de werkbalk: *Markeringskleur*, *Achtergrondkleur*, *Lettergrootte*), hoofdsessie, 01-12-2026 |
| Lettergrootte, vet, centreren | het getal bij **Lettergrootte** in de werkbalk, **Ctrl + B**, **Ctrl + Shift + E** | zoals in les 04 en 05 |
| Inleveren | **Inleveren** › venster **Je werk inleveren?** › **Inleveren** | `_afspraken/klikpaden.md` (demoleerling3, 15-10-2026) |

## 3. Het verloop van de les

### Instructie en demo (10 minuten, dia 1–6)

- **Dia 1 (0–1'):** *Zo start je.* Wacht tot de meesten de lespagina open hebben.
- **Dia 2 (1–4'):** *Weet je het nog?* Vingervraag over les 18 (filter op een lege *Vertrek*) → **1**. Brug: een bezoeker draagt een **badge**.
- **Dia 3 (4–5'):** het bericht van Lotte en de twee badges als skelet; lees de tekening één keer hardop.
- **Dia 4 (5–8'):** demo: het logo kopiëren van de lespagina, plakken in een kader, aan een hoekje kleiner maken; dan bewust aan een zijkant (uitgerekt) en **Ctrl + Z**. **Niet** voorgedaan: de tabel van deel 1 en het typen van de tekst.
- **Dia 5 (8–9'):** *Controle · iedereen antwoordt.* Waar sleep je? → **1** (aan een hoekje).
- **Dia 6 (10'):** *Zo werk je verder.* Stap 1 doen ze samen (3'): werkdocument openen en het bericht van Lotte lezen.

### Keuzewerktijd (40 minuten)

- **Eerste rondgang (stap 1 en 2):** Nee bij gsm-nummer, nummerplaat en allergie? Logo in het kader, niet uitgerekt? Naam de grootste tekst?
- **Tweede rondgang (stap 3):** Dirk in het tweede kader, oranje band, *Toegang: alleen de laadkade*?
- **Laatste minuut:** de exitvraag in deel 4, en zeg mondeling dat wie niet klaar is, toch inlevert.

## 4. Verbetersleutel

Het ingevulde werkdocument staat in `werkdocument/sleutel/ON2_Naambadge - verbetersleutel.docx` (niet op GitHub; privé in Drive met `zet_sleutel_klaar.py`). Per criterium van § 22 (samen 20):

- **Codewoord** bovenaan deel 4: **BADGEHOUDER** (leeg of fout = −2; een tikfout telt als juist). Het codewoord geeft geen punten in § 22.
- **Deel 1, vraag 1 (4 punten):** 8 rijen, 0,5 per rij. bedrijf, soort badge, datum, komt voor = Ja; uur van aankomst, gsm-nummer, nummerplaat, allergie = Nee.
- **Deel 1, vraag 2 (1 punt):** een gsm-nummer is privé en iedereen kan de badge lezen. Niet: *omdat het niet nodig is*.
- **Deel 1, vraag 3 (3 punten):** B (1), met twee juiste redenen (1 per reden).
- **Deel 2 (7 punten):** logo in het kader, niet uitgerekt (3: de verhouding ± 4,2 : 1 en het past in 8,5 × 5,5 cm); BEZOEKER in een blauwe band, de naam groot en vet (2); bedrijf, *Komt voor: Tom Peeters* en de datum 3 december 2026, geen privégegevens (2).
- **Deel 3 (4 punten):** de badge van Dirk met logo, LEVERANCIER in een oranje band, naam groot en vet (2); bedrijf, *Toegang: alleen de laadkade*, datum en vraag 2 (2).
- **Deel 4 (1 punt):** de exitvraag juist: aan een hoekje slepen (niet aan een zijkant).

Wat niet telt: het lettertype, de exacte lettergrootte, de tint blauw of oranje, een tikfout in een naam (een verkeerde naam of bedrijf telt wel).

### Essentiële fouten — geef hier altijd feedback op

- **Privégegevens op de badge** (gsm-nummer, nummerplaat, allergie, geboortedatum, e-mailadres).
- Een **uitgerekt logo**.
- De **naam even klein als de rest**.
- De **verkeerde soort badge** (bv. een chauffeur met BEZOEKER).

## 5. Schermafbeeldingen (optioneel)

Alle beelden zijn tekeningen in HTML en CSS. `assets/screenshots/LEESMIJ.md` houdt dat bij.

## 6. Het materiaal opnieuw maken

```bash
cd "/Volumes/Littlecisboy/Google drive/Toegepaste Informatica/2026-2027/W13 - Les 19 - ORLO - De naambadge/werkdocument" && python3 maak_werkdocumenten.py
```

Het script maakt ook de **verbetersleutel**. Daarna in Drive zetten:

```bash
cd "/Volumes/Littlecisboy/Google drive/Toegepaste Informatica" && python3 _tools/zet_sleutel_klaar.py "2026-2027/W13 - Les 19 - ORLO - De naambadge" && python3 _tools/maak_overzicht.py
```

De badgekaders zijn een tabel van één cel van **8,5 × 5,5 cm** met een stippelrand; na het omzetten naar een Google-document meet de pdf van Google 8,49 × 5,56 cm. De hoogte is een minimum: een te groot logo laat het kader groeien.

## 7. Leerplandoelen in je jaaroverzicht

`lesdoelen.json` (klasgroep `ORLO`): `BK2_02.11.04` (kern) · `BK2_02.05.02` (kern) · `BV2_04.02` · `BV2_04.04` (ondersteunend). De pre-push hook werkt `Leerplandoelen 2026-2027.xlsx` bij.

## 8. Wat nog moet blijken in de klas

- **Het woord in het rechtsklikmenu van Chrome:** staat er **Afbeelding kopiëren**? (Niet nagekeken.)
- **Plakken in een tabelcel:** past het logo zich aan de cel aan, of blijft het te groot tot de leerling het kleiner maakt? Houdt Documenten de verhouding bij een hoekje? (Niet nagekeken met demoleerling3.)
- **Markeringskleur:** heet de knop zo, en vinden de leerlingen ze? Werkt een blauwe markering met zwarte tekst leesbaar?
- **Tijd:** past deel 2 (logo, tekst, band, naam, centreren) in 16 minuten?
- **Uur van aankomst:** zeggen leerlingen *Ja*? De huisregel zegt van niet.
- **Het formaat 8,5 × 5,5 cm:** bij afdrukken (les 20) nameten.
- **De verbetertool:** kan ze de afbeelding (grootte), de markeerkleur en de lettergrootte uit het omgezette Google-document lezen?
- **Niet goedgekeurd:** `_vakinhoud/tekstverwerking.md` (§ *Een afbeelding in een document*, § *Een naambadge*) is een concept van 01-12-2026.
