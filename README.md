# Proof of concept VTB — kennisbehoudend herontwerp

Tweede, zelfstandige praktijkproef van [AGM 2.0](../README.md), parallel aan de [proof of concept Sociaal domein](../AGM%20-%20Sociaal%20Domein/OpenPlan/README.md).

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

**Status: activiteit 5 — conceptueel ontwerpen; kern van Verzoek, Taak en Bericht geaccepteerd, samenhang nog te beproeven.**

Volg dezelfde [acht iteratieve ontwerpactiviteiten](../README.md#richtinggevende-hoofdstructuur) en hetzelfde architectuurkader als de eerste praktijkproef. Begin met [activiteit 1](../activiteiten/01-input-beoordelen.md): identificeer relevante bestaande bronnen en hun status, erken geldige kennis en bepaal alleen de lacunes die eerstvolgende ontwerpbeslissingen belemmeren.

Onderscheid bij beoordeling expliciet:

- feitelijke bestaande implementatie en gedrag;
- beoogde behoeften en geldende eisen;
- geaccepteerde ontwerpkennis en onderbouwde beslissingen;
- voorlopige of niet-beoordeelde specificaties;
- bekende tekortkomingen, aannames en open vragen.

Een import of overname van een model is geen inhoudelijke acceptatie. Zoek bij tekortkomingen naar het hoogste inhoudelijk geraakte niveau; werk geaccepteerde herzieningen alleen door naar afhankelijke onderdelen. Houd gevolgen voor productiegegevens, afnemers, continuïteit en historische betekenis herkenbaar als realisatiecontext, zonder inhoudelijke ontwerpkeuzes daaraan bij voorbaat ondergeschikt te maken.

## Scheiding van de praktijkproeven

Deze map bevat uitsluitend casusspecifieke bronnen, context en ontwerpresultaten van deze tweede proef. De eerste proof of concept wordt niet aangepast. Generieke methodische inzichten worden afzonderlijk beoordeeld en, na inhoudelijke besluitvorming, verwerkt in de [methode](../README.md) of de autonome [ontwerpstandaard](../architectuurkader/ontwerpstandaard.yaml), niet stilzwijgend in een andere casus.

## Beschikbare bronnen

Zie [bronnenregister](bronnen.md). Openbare implementatiecode, VNG-informatiemodellen, platformpatronen, een onafhankelijk kritisch rapport en voortschrijdend onderzoek zijn verschillende typen bewijs; behandel geen van deze bronnen zonder beoordeling als vastgesteld doelontwerp.

## Ontwerpresultaten

- [Kennisbasis](kennisbasis.md) en [bronnen](bronnen.md): activiteit 1, gericht beoordeeld; volledige implementatievergelijking open.
- [Behoeften](behoeften.md): activiteit 2 voorlopig afgerond.
- [Hergebruik](hergebruik.md): activiteit 3 voorlopig afgerond; geschiktheidstoetsen open.
- [Registratiearchitectuur](registratiearchitectuur.md): activiteit 4 geaccepteerd.
- [Conceptueel ontwerp](conceptueel-ontwerp.md) en [voorstellenlog](afwijkingen-en-voorstellen.md): activiteit 5 in uitvoering.

## Eerstvolgende stap

Beproef de samenhang met scenario’s voor aanvragen, procesinitiatie, termijnoverschrijding, vertegenwoordiging, formele mededelingen en correcties. ‘Kanaaloverstijgende leesstatus’ blijft voorlopig; bulkmailing valt buiten scope. Activiteiten 6–8 zijn nog niet uitgevoerd.
