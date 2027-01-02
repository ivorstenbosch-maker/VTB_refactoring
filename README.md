# VTB refactoring — kennisbehoudend herontwerp

Tweede, zelfstandige praktijkproef van [AGM 2.0](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/README.md), parallel aan de [proof of concept Sociaal domein](https://github.com/ivorstenbosch-maker/ArchitectuurSociaalDomein/blob/main/Registratieontwerpen/OpenPlan/README.md).

## Doel

Beproeven hoe AGM een reeds gerealiseerde registratie met bestaand informatiemodel, gedeeltelijk beschikbare definities en bedrijfsregels inhoudelijk kan herontwerpen wanneer een ingrijpende iteratie noodzakelijk is. Het doel is geldige kennis te behouden en tekortkomingen op het juiste ontwerpniveau te herzien, zonder bestaande modelstructuren automatisch als norm te nemen.

## Uitgangssituatie

- Er bestaat een gerealiseerde registratie.
- Er is een bestaand informatiemodel met tot op zekere hoogte definities en regels.
- De huidige inrichting volstaat niet; een stevige inhoudelijke iteratie is nodig.
- De casus is **Verzoeken, Taken en Berichten (VTB)** binnen Platform Dienstverlening. Volgens de casustoelichting zijn deze bij architectuurbesluit in één registratie samengebracht; de bindende motivering is bevestigd in AD-VTB-01 (kennisbasis.md); het oorspronkelijke besluitdocument ontbreekt.
- Niet aangenomen wordt dat de eerdere architectuurfunnel volledig of ordelijk is doorlopen. Beschikbare ontwerpkennis kan fragmentarisch zijn en is niet automatisch geaccepteerd.
- Een eerste reeks bronnen is aangeleverd; een volledige inhoudelijke bronbeoordeling en beoordeling van de huidige implementatie ontbreken nog.

Bovenstaande beschrijft de voorlopige casusopzet, niet reeds gevalideerde casuskennis.

## Werkwijze en status

**Status: activiteit 5 — scenariobeproeving uitgevoerd als analytische walkthrough; activiteit 6 — eerste logisch ontwerp in uitwerking, ter beoordeling. De kernbesluiten blijven geaccepteerd; nieuwe beslisvragen zijn open.**

Volg dezelfde [acht iteratieve ontwerpactiviteiten](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/README.md#richtinggevende-hoofdstructuur) en hetzelfde architectuurkader als de eerste praktijkproef. Begin met [activiteit 1](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/activiteiten/01-input-beoordelen.md): identificeer relevante bestaande bronnen en hun status, erken geldige kennis en bepaal alleen de lacunes die eerstvolgende ontwerpbeslissingen belemmeren.

Onderscheid bij beoordeling expliciet:

- feitelijke bestaande implementatie en gedrag;
- beoogde behoeften en geldende eisen;
- geaccepteerde ontwerpkennis en onderbouwde beslissingen;
- voorlopige of niet-beoordeelde specificaties;
- bekende tekortkomingen, aannames en open vragen.

Een import of overname van een model is geen inhoudelijke acceptatie. Zoek bij tekortkomingen naar het hoogste inhoudelijk geraakte niveau; werk geaccepteerde herzieningen alleen door naar afhankelijke onderdelen. Houd gevolgen voor productiegegevens, afnemers, continuïteit en historische betekenis herkenbaar als realisatiecontext, zonder inhoudelijke ontwerpkeuzes daaraan bij voorbaat ondergeschikt te maken.

## Scheiding van de praktijkproeven

Deze openbare projectrepository bevat de gezaghebbende casusspecifieke bronnen, context en ontwerpresultaten van VTB. De generieke AGM 2.0-methodiek blijft in de methoderepository. De eerste proof of concept wordt niet aangepast. Generieke methodische inzichten worden afzonderlijk beoordeeld en, na inhoudelijke besluitvorming, verwerkt in de [methode](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/README.md) of de autonome [ontwerpstandaard](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/architectuurkader/ontwerpstandaard.yaml), niet stilzwijgend in een andere casus.

## Projectregie

Volg [AGENTS.md](AGENTS.md) voor de projectgrens en de verwijzingen naar de methodiek. De [migratieherkomst](migratieherkomst.json) bevat de oorspronkelijke broncommit en blob-ID’s. De migratie verandert de beoordelingstoestand of inhoudelijke besluiten niet.

## Beschikbare bronnen

Zie [bronnenregister](bronnen.md). Openbare implementatiecode, VNG-informatiemodellen, platformpatronen, een onafhankelijk kritisch rapport en voortschrijdend onderzoek zijn verschillende typen bewijs; behandel geen van deze bronnen zonder beoordeling als vastgesteld doelontwerp.

## Ontwerpresultaten

- [Kennisbasis](kennisbasis.md) en [bronnen](bronnen.md): activiteit 1, gericht beoordeeld; volledige implementatievergelijking open.
- [Behoeften](behoeften.md): activiteit 2 voorlopig afgerond.
- [Hergebruik](hergebruik.md): activiteit 3 voorlopig afgerond; geschiktheidstoetsen open.
- [Registratiearchitectuur](registratiearchitectuur.md): activiteit 4 geaccepteerd.
- [Conceptueel ontwerp](conceptueel-ontwerp.md), [voorstellenlog](afwijkingen-en-voorstellen.md) en [scenariobeproeving](toetsing/scenariobeproeving.md): activiteit 5 in uitvoering; analytische walkthrough afgerond.
- [Logisch ontwerp](ontwerp/logisch-ontwerp.yaml): activiteit 6 gestart; eerste voorlopige specificatie zonder technische keuzes.

## Modelviewer en integratie

VTB is de tweede zelfstandige toepassing van de [generieke AGM-ontwerpservices en hun visuele doelarchitectuur](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/activiteiten/Subtooling/DOELARCHITECTUUR.md). Er komt geen VTB-specifieke kopie van de viewer of de integratieservice. Zie [publicatie](publicatie/README.md) voor de projectgrens, actuele ontwerpvolwassenheid en publicatieaanpak.

## Eerstvolgende stap

De 18 feedbackpunten uit de registratieviewer van 30 december 2026 zijn beoordeeld; zie de [besluiten AV-27..34](afwijkingen-en-voorstellen.md#beoordeelde-vieweriteratie-30-12-2026), [scenariobeproeving](toetsing/scenariobeproeving.md) en [logisch ontwerp 0.2.0](ontwerp/logisch-ontwerp.yaml). Beoordeel de voorlopige logische representatie van Taaktoestand en Uitvoeringswijze, de resterende broncontracten en selectie-/historisatieregels. Leesstatus is begrensd tot Gelezen in Portaal; bulkmailing blijft buiten scope. Geen eindacceptatie van activiteit 6; activiteiten 7–8 niet uitgevoerd.

## VTB-viewer

[Open de VTB-registratieviewer (GitHub Pages)](https://ivorstenbosch-maker.github.io/VTB_refactoring/). De [zelfstandige HTML](index.html) kan ook lokaal worden geopend. De publieke viewer is afgeleid uit de aanwezige ontwerpbronnen; zie [configuratie en regeneratie](publicatie/README.md).

## Doorlopende hiatenwerkvoorraad

Raadpleeg de [actuele ontwerphiaten](toetsing/hiaten.md). Actualiseer de bronselectie en beoordeelde bevindingen in `toetsing/hiaten.json` bij iedere broniteratie; volg de [AGM-hiatenservice](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/activiteiten/Subtooling/hiaten/README.md). De lijst geeft de actuele toetsgrens en open punten weer, niet een verklaring van integrale acceptatie.
