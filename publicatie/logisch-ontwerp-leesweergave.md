# VTB — logische ontwerpweergave

Afgeleide, reproduceerbare leesweergave; geen tweede gezaghebbend ontwerp. Zie [logische ontwerpbron](../ontwerp/logisch-ontwerp.yaml).
Status: Voorlopig ontwerp — activiteit 6; feedback 30-12-2026 verwerkt, detailuitwerking ter beoordeling.
Bronbestand SHA-256: 6bb4b0107d3ab8dee51f02b881b2b79f638ee0174d9335e3b6f478e828cb894a.
Bekende kardinaliteiten worden expliciet getoond. Niet ingevulde waarden zijn open; geen automatische default of technische opslagkeuze.
De bestaande conceptuele definities en normen blijven leidend. De modelrepresentaties, attributen en operaties zijn voorstellen ter beoordeling.


## Objecttypen

### OT-V — Verzoek
Een zelfstandig herkenbare interactie met eigen verwerkingstoestand; de oorspronkelijke opgave en het verwerkingsresultaat blijven onderscheiden.
Verzoek
Feit
VTB
Zelfstandig object (voorlopig)
Concreet
Verzoekstatus — VerzoekstatusWaarde; kardinaliteit 1; De functionele toestand van de initiatieverwerking. Voorlopig; projectie van bestaande levenscyclus.
VTB is authentieke bron van de oorspronkelijke gestructureerde opgave (AV-27). OpenFormulieren pusht; dezelfde interactie wordt idempotent geregistreerd. Representatie, interactiesleutel, intrekkingsfeit en verwerkingsfeit nog te specificeren.
AV-03 · AV-04 · AV-06 · AV-07 · BR-V-01 · BR-V-02 · BR-V-03 · BR-V-04 · BR-V-05 · AV-27
Q-VTB-01 · Q-VTB-02 · Q-VTB-03 · Q-VTB-07 · Q-VTB-09 · Q-VTB-10
ontwerp/logisch-ontwerp.yaml · OT-V

### OT-T — Taak
Een zelfstandig opvolgbare gevraagde handeling met één betekenisvol uitvoeringsresultaat. Uitvoering, inhoudelijke beoordeling en procesverwerking zijn onderscheiden.
Taak
Feit
VTB
Zelfstandig object (voorlopig)
Concreet
Taakstatus — TaakstatusWaarde; kardinaliteit 1; De functionele toestand van de uitvoering van de gevraagde handeling. Voorlopig; projectie van bestaande levenscyclus.
Taak kent versiehistorie met geldende voorwaarden, termijn en Uitvoeringswijze (AV-28/29). De voorgestelde Taaktoestand is de logische representatie; tijdsvelden, patroonvariant, overige attributen en broncontracten nog uitwerken.
AV-02 · AV-08 · AV-09 · AV-10 · AV-11 · AV-12 · AV-13 · AV-14 · AV-15 · AV-16 · AV-17 · AV-18 · AV-28 · AV-29 · AV-33 · AV-34
Q-VTB-03 · Q-VTB-04 · Q-VTB-05 · Q-VTB-06 · Q-VTB-07 · Q-VTB-09 · Q-VTB-10 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OT-T

### OT-B — Bericht
Een zelfstandig vastgelegde mededeling met eigen beschikbaarstellingstoestand, uitsluitend voor één inhoudelijke geadresseerde.
Bericht
Feit
VTB
Zelfstandig object (voorlopig)
Concreet
Berichtstatus — BerichtstatusWaarde; kardinaliteit 1; De functionele toestand van de beschikbaarstelling van de mededeling. Voorlopig; projectie van bestaande levenscyclus.
Onderwerp, mededeling, communicatievoorwaarden en documentreferenties specificeren; alleen Gelezen in Portaal (AV-31), bronhouderschap en semantiek nog open; geen juridisch kennisnemingsfeit.
AV-01 · AV-19 · AV-20 · AV-21 · AV-22 · AV-24 · AV-25 · AV-31 · AV-33
Q-VTB-01 · Q-VTB-06 · Q-VTB-07 · Q-VTB-09 · Q-VTB-10 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OT-B

### OT-VT — VerzoekType
De eigen typering van Verzoeken; de toepasselijke specificatie moet reconstrueerbaar blijven.
VerzoekType
Type
VTB
Zelfstandig typeobject (voorlopig)
Concreet
Nog geen attributen gespecificeerd.
Typeidentificatie, versieobject of versie-eigenschappen, specificatievorm en externe typeringsrelaties blijven open.
AV-05
Q-VTB-01 · Q-VTB-10
ontwerp/logisch-ontwerp.yaml · OT-VT

### OT-TT — TaakType
De typering betreft de aard van de handeling, niet de gekozen uitvoeringswijze.
TaakType
Type
VTB
Zelfstandig typeobject (voorlopig)
Concreet
Nog geen attributen gespecificeerd.
Type-identiteit, versies en type-eigenschappen te bepalen; Uitvoeringswijze is afzonderlijk concept (AV-28).
AV-08
Q-VTB-10
ontwerp/logisch-ontwerp.yaml · OT-TT

### OT-BT — BerichtType
De typering van aard en vast te leggen informatie van een Bericht; de logische objectrepresentatie is een voorstel.
BerichtType
Type
VTB
Zelfstandig typeobject (voorlopig)
Concreet
Nog geen attributen gespecificeerd.
Type-identiteit, versiebeheer en type-eigenschappen zijn nog te bepalen.
AP-VTB-02 · AV-22 · conceptueel-ontwerp.md#bericht
Q-VTB-10 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OT-BT

### OT-UW — Uitvoeringswijze
De wijze waarop de gevraagde handeling kan worden uitgevoerd, onafhankelijk van de inhoudelijke TaakType-classificatie.
Uitvoeringswijze
Voorlopige zelfstandige objectrepresentatie
VTB voor de gekozen wijze, externe uitvoeringsbronnen via referentie
Objectgrens en identiteit ter beoordeling
Concreet
Nog geen attributen gespecificeerd.
Formulier-/betaalwijze en andere vormen toetsen aan ReSpec; externe verwijzingen, eigen levenscyclus, hergebruik en exacte attributen open.
AV-08 · AV-28
Q-VTB-04 · Q-VTB-10
ontwerp/logisch-ontwerp.yaml · OT-UW

### OT-TS — Taaktoestand
Historisch herkenbare versie van veranderlijke voorwaarden en uitvoeringswijze van dezelfde Taak, met geldigheid vanaf het relevante beschikbare Bericht. Registratietijd en effectieve tijd onderscheiden.
Taak (toestandsrepresentatie)
Voorlopige logische toestand
VTB
Inherente toestand van Taak; geen zelfstandig domein-hoofdobject
Concreet
Verplicht karakter — Boolean; kardinaliteit open; Of de handeling in deze toestand verplicht of vrijwillig is. Voorstel; minimum open.
Conceptueel vereist versiehistorie; StableID/StateID, formele en materiële tijd, temporele classificatie en precieze minimale gegevens uitwerken volgens IM20/21. Geen nieuw zelfstandig Taakobject per wijziging.
AV-09 · AV-15 · AV-16 · AV-17 · AV-29
Q-VTB-04 · Q-VTB-06 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OT-TS

## Relaties en externe referenties

### REL-V-VT — Verzoek — typering
Verwijst naar de toepasselijke VerzoekType-specificatie; versie-identiteit is open.
Verzoek
VerzoekType
Associatie
Open
Open
Intern
AV-05
Q-VTB-10
ontwerp/logisch-ontwerp.yaml · REL-V-VT

### REL-V-Z — Verzoek — rechtstreeks ontstane Zaken
Verwijst naar de Zaken die rechtstreeks uit de verwerking van het Verzoek zijn ontstaan.
Verzoek
Zaak
Associatie
0..*
Open
Extern
BR-V-03 · BR-V-04
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · REL-V-Z

### REL-V-P1 — Verzoek — afnemer
Verwijst naar de partij voor wie de dienstverlening wordt gevraagd.
Verzoek
Partij
Associatie
Open
Open
Extern
AV-03
Q-VTB-07
ontwerp/logisch-ontwerp.yaml · REL-V-P1

### REL-V-P2 — Verzoek — indiener
Verwijst naar de partij die het Verzoek kenbaar maakt, voor zover van toepassing.
Verzoek
Partij
Associatie
Open
Open
Extern
AV-03
Q-VTB-03 · Q-VTB-07
ontwerp/logisch-ontwerp.yaml · REL-V-P2

### REL-V-D — Verzoek — bijbehorend document
Verwijst naar een extern document dat bij de interactie betrokken is.
Verzoek
Document
Associatie
Open
Open
Extern
AP-VTB-06
Q-VTB-01
ontwerp/logisch-ontwerp.yaml · REL-V-D

### REL-T-TT — Taak — typering
Verwijst naar de toepasselijke aard van de gevraagde handeling.
Taak
TaakType
Associatie
Open
Open
Intern
AV-08
Q-VTB-10
ontwerp/logisch-ontwerp.yaml · REL-T-TT

### REL-T-Z — Taak — Zaakcontext
Verwijst naar een Zaak als dienstverleningscontext.
Taak
Zaak
Associatie
Open
Open
Extern
AP-VTB-06 · AP-VTB-08
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · REL-T-Z

### REL-T-PR — Taak — Productcontext
Verwijst naar een individueel Product als dienstverleningscontext.
Taak
Product
Associatie
Open
Open
Extern
AP-VTB-06 · AP-VTB-08
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · REL-T-PR

### REL-T-P — Taak — geadresseerde
Verwijst naar de partij van wie de gevraagde handeling wordt verwacht.
Taak
Partij
Associatie
Open
Open
Extern
AV-15
Q-VTB-07
ontwerp/logisch-ontwerp.yaml · REL-T-P

### REL-T-D — Taak — bijbehorend document
Een Taak kan verwijzen naar een bijbehorend extern Document; de authentieke documentinhoud en het documentbeheer blijven bij de aangewezen documentregistratie.
Taak
Document
Associatie
Open
Open
Extern
AV-11 · AP-VTB-06 · conceptueel-ontwerp.md#kernweergave
Q-VTB-01
ontwerp/logisch-ontwerp.yaml · REL-T-D

### REL-B-BT — Bericht — typering
Verwijst naar de aard en toepasselijke specificatie van het Bericht.
Bericht
BerichtType
Associatie
Open
Open
Intern
conceptueel-ontwerp.md#bericht
Q-VTB-10
ontwerp/logisch-ontwerp.yaml · REL-B-BT

### REL-B-P — Bericht — geadresseerde
Verwijst naar precies één inhoudelijke geadresseerde, niet naar de feitelijke ontvangers.
Bericht
Partij
Associatie
1
Open
Extern
AV-19 · AV-25
Q-VTB-07
ontwerp/logisch-ontwerp.yaml · REL-B-P

### REL-B-Z — Bericht — Zaakcontext
Verwijst naar een Zaak wanneer het Bericht die context heeft.
Bericht
Zaak
Associatie
Open
Open
Extern
AP-VTB-06 · AP-VTB-08
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · REL-B-Z

### REL-B-PR — Bericht — Productcontext
Verwijst naar een Product wanneer het Bericht die context heeft.
Bericht
Product
Associatie
Open
Open
Extern
AP-VTB-06 · AP-VTB-08
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · REL-B-PR

### REL-B-D — Bericht — bijbehorend document
Verwijst naar een aangeboden extern document.
Bericht
Document
Associatie
Open
Open
Extern
AP-VTB-06 · AV-19
Q-VTB-01
ontwerp/logisch-ontwerp.yaml · REL-B-D

### REL-B-V — Bericht — informeert over Verzoek
Geeft de betekenisvolle betrekking van een Bericht op een Verzoek weer.
Bericht
Verzoek
Associatie
Open
Open
Intern
conceptueel-ontwerp.md#kernweergave
Q-VTB-01 · Q-VTB-02
ontwerp/logisch-ontwerp.yaml · REL-B-V

### REL-B-T — Bericht — informeert over Taak
Geeft de betrekking van een Bericht op een of meer Taken weer. De voorwaarden voor openstelling en wijziging blijven de bestaande normen.
Bericht
Taak
Associatie
Open
Open
Intern
AV-13 · AV-16 · AV-17 · AV-18 · AV-21
Q-VTB-06
ontwerp/logisch-ontwerp.yaml · REL-B-T

### REL-B-B — Bericht — corrigeert of vult aan
Verwijst waar nodig naar het oorspronkelijke Bericht waarop de nieuwe mededeling betrekking heeft.
Bericht
Bericht
Associatie
Open
Open
Intern
AV-20
Q-VTB-01
ontwerp/logisch-ontwerp.yaml · REL-B-B

### REL-T-TS — Taak — historische toestanden
Versiehistorie van dezelfde Taak. Concrete kardinaliteit en patroonvariant ter beoordeling.
Taak
Taaktoestand
Associatie
Open
Open
Intern
AV-15 · AV-29
Q-VTB-04
ontwerp/logisch-ontwerp.yaml · REL-T-TS

### REL-TS-UW — Taaktoestand — geldende uitvoeringswijze
De gekozen Uitvoeringswijze bij de geldende/historische voorwaarden; concrete vorm en kardinaliteit open.
Taaktoestand
Uitvoeringswijze
Associatie
Open
Open
Intern
AV-28 · AV-29
Q-VTB-04 · Q-VTB-10
ontwerp/logisch-ontwerp.yaml · REL-TS-UW

### EXT-P — Externe referentie — Partij
Het object wordt niet lokaal door VTB als authentiek object beheerd.
OpenKlant (aangewezen; contract nog niet getoetst)
../hergebruik.md#bevestigde-architecturale-hergebruikkeuzes
Q-VTB-07
ontwerp/logisch-ontwerp.yaml · EXT-P

### EXT-Z — Externe referentie — Zaak
Het object wordt niet lokaal door VTB als authentiek object beheerd.
Zaakregistratie
../hergebruik.md#dienstverleningscontext
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · EXT-Z

### EXT-PR — Externe referentie — Product
Het object wordt niet lokaal door VTB als authentiek object beheerd.
Productregistratie; individueel Product
../hergebruik.md#dienstverleningscontext
Q-VTB-03 · Q-VTB-09
ontwerp/logisch-ontwerp.yaml · EXT-PR

### EXT-D — Externe referentie — Document
Het object wordt niet lokaal door VTB als authentiek object beheerd.
DRC
../hergebruik.md#documenten
Q-VTB-01
ontwerp/logisch-ontwerp.yaml · EXT-D

## Logische operaties

### OP-V-01 — Verzoek registreren
Het zelfstandige Verzoek is kenbaar vóór eventuele Zaakvorming.
Verzoek
Een zelfstandige interactie, oorspronkelijke opgave, toepasselijke typering en beschikbare betrokkenheid of herkomst.
De interactie valt binnen scope; een heraanbieding van dezelfde interactie is geen nieuw Verzoek. OpenFormulieren en andere bevoegde initiatiebronnen bieden een herleidbare interactie aan; dezelfde interactie mag niet opnieuw worden geregistreerd.
Leg het Verzoek en de oorspronkelijke opgave vast als Geregistreerd, of behoud de bestaande registratie bij een bewezen heraanbieding.
BR-V-01 · BR-V-02 · AV-03 · AV-07 · AV-27
Q-VTB-01 · Q-VTB-03 · Q-VTB-07 · Q-VTB-10
ontwerp/logisch-ontwerp.yaml · OP-V-01

### OP-V-02 — Verzoekverwerking registreren
De initiatieverwerking is reconstrueerbaar zonder de voortgang van Zaken over te nemen.
Verzoek
Het Verzoek en de door het behandelend proces bepaalde uitkomst over direct ontstane Zaken.
Het Verzoek is geregistreerd; verwerking van de initiatie is door het behandelend proces afgehandeld.
Registreer het verwerkingsfeit en de direct ontstane Zaken (nul, één of meerdere); zet de functionele toestand op Verwerkt.
BR-V-03 · BR-V-04 · BR-V-05 · AV-06
Q-VTB-02 · Q-VTB-03
ontwerp/logisch-ontwerp.yaml · OP-V-02

### OP-T-01 — Taak registreren
Een zelfstandige Taak is vastgelegd maar nog niet opengesteld.
Taak
Gevraagde handeling, geadresseerde, dienstverleningscontext, voorwaarden en toepasselijke typering.
De handeling is zelfstandig uitvoerbaar, binnen scope en heeft een Zaak of Product als context. Controleer aanwezigheid van eventuele vereiste procesvoorwaarden, niet hun inhoudelijke juistheid.
Registreer de oorspronkelijke uitvoeringsopgave en voorwaarden in toestand Geregistreerd.
AV-09 · AV-11 · AV-12 · AV-18 · AV-33
Q-VTB-03 · Q-VTB-04 · Q-VTB-06 · Q-VTB-07 · Q-VTB-10 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OP-T-01

### OP-T-02 — Taak openstellen
De geadresseerde kan kennisnemen van de Taak, onafhankelijk van succesvolle verzending.
Taak
Geregistreerde Taak en een bijbehorend beschikbaar Bericht.
Een passend Bericht is beschikbaar of wordt tegelijk beschikbaar gesteld.
Maak de Taak functioneel beschikbaar in toestand Open.
AV-13 · AV-18
Q-VTB-06
ontwerp/logisch-ontwerp.yaml · OP-T-02

### OP-T-03 — Taakvoorwaarden betekenisvol wijzigen
De geldende voorwaarden en mededeling zijn onderling consistent.
Taak
Gewijzigde voorwaarden of uitvoeringswijze en bijbehorend wijzigingsbericht.
De taakidentiteit blijft gelijk; de Taak is Open; de wijziging wordt effectief met beschikbaarstelling van het Bericht.
Registreer de wijziging met behoud van historie en handhaaf toestand Open. Bewaar voorgaande toestand en registreer gewijzigde voorwaarden en Uitvoeringswijze als nieuwe toestand zodra het bijbehorende Bericht beschikbaar is.
AV-15 · AV-16 · AV-17 · AV-18 · AV-29
Q-VTB-04 · Q-VTB-06 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OP-T-03

### OP-T-04 — Termijnoverschrijding vaststellen
Het proces kan zelfstandig beslissen over het vervolg.
Taak
De toepasselijke termijn en relevante uitvoeringstoestand.
De termijn wordt overschreden volgens de nog te preciseren temporele betekenis.
Stel overschrijding vast en maak deze kenbaar; sluit de Taak niet automatisch.
AV-14
Q-VTB-04 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OP-T-04

### OP-T-05 — Taakuitvoering registreren
Uitvoering is kenbaar voor het proces, zonder te impliceren dat het resultaat is geaccepteerd.
Taak
Een bevoegd gemeld of vastgesteld uitvoeringsfeit bij een Taak.
De Taak is Open en de uitvoering is bevoegd gemeld.
Leg de vastgestelde uitvoering vast en zet de toestand op Uitgevoerd.
AV-10 · AV-18
Q-VTB-05
ontwerp/logisch-ontwerp.yaml · OP-T-05

### OP-T-06 — Niet-uitvoering registreren
De niet-uitvoering is als zelfstandige functionele toestand kenbaar.
Taak
Het vastgestelde feit dat een gevraagde handeling niet wordt uitgevoerd.
De Taak is Open; de bevoegdheid en aanleiding voor de vaststelling zijn nog te specificeren.
Registreer Niet uitgevoerd; termijnoverschrijding op zichzelf mag deze overgang niet veroorzaken.
AV-14 · AV-18
Q-VTB-05
ontwerp/logisch-ontwerp.yaml · OP-T-06

### OP-T-07 — Taak intrekken
De oorspronkelijke Taak blijft reconstrueerbaar; een wezenlijk andere handeling wordt afzonderlijk geregistreerd.
Taak
De Taak en een besluit tot intrekking.
De Taak is Geregistreerd of Open; de precieze mededelingsverplichting bij intrekking is nog te toetsen.
Registreer de toestand Ingetrokken zonder de oorspronkelijke uitvoeringsopgave te wissen.
AV-15 · AV-18
Q-VTB-05 · Q-VTB-06
ontwerp/logisch-ontwerp.yaml · OP-T-07

### OP-T-08 — Procesverwerkingsfeit registreren
Uitvoering en verwerking blijven onderscheiden en reconstrueerbaar.
Taak
De door het proces teruggemelde verwerking van de uitgevoerde handeling.
De terugmelding betreft daadwerkelijke procesverwerking, geen technische ontvangstbevestiging.
Leg het verwerkingsfeit afzonderlijk vast; maak Verwerkt niet tot Taakstatus.
AV-10 · AV-18
Q-VTB-05
ontwerp/logisch-ontwerp.yaml · OP-T-08

### OP-B-01 — Bericht registreren
Een zelfstandige mededeling is vastgelegd voorafgaand aan beschikbaarstelling.
Bericht
Mededeling, inhoudelijke geadresseerde, toepasselijke typering en eventuele document- of contextreferenties.
De mededeling valt binnen scope en heeft precies één inhoudelijke geadresseerde. Controleer aanwezigheid van eventuele vereiste procesvoorwaarden, niet hun inhoudelijke juistheid.
Registreer de mededeling in toestand Geregistreerd.
AV-01 · AV-19 · AV-24 · AV-25 · AV-33
Q-VTB-01 · Q-VTB-07 · Q-VTB-10 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OP-B-01

### OP-B-02 — Bericht beschikbaar stellen
De mededeling kan kanaalonafhankelijk worden ontsloten; beschikbaarstelling is geen bewijs van ontvangst.
Bericht
De geregistreerde mededeling.
Het Bericht is Geregistreerd; voorwaarden voor feitelijke verzending worden niet als functionele voorwaarde aangenomen.
Zet het Bericht op Beschikbaar; wijzig de oorspronkelijke mededeling daarna niet.
AV-17 · AV-20 · AV-24
Q-VTB-06 · Q-VTB-11
ontwerp/logisch-ontwerp.yaml · OP-B-02

### OP-B-03 — Correctiebericht of aanvullend bericht registreren
Beide mededelingen blijven reconstrueerbaar.
Bericht
Een nieuwe zelfstandige mededeling en waar nodig het eerdere Bericht.
De eerdere mededeling is al beschikbaar en de nieuwe mededeling corrigeert of vult die aan.
Registreer een nieuw Bericht en leg waar nodig de relatie naar het origineel vast; overschrijf het origineel niet.
AV-20 · AV-24
Q-VTB-01
ontwerp/logisch-ontwerp.yaml · OP-B-03

## Datatypes en ontwerpstandaard

### VerzoekstatusWaarde — VerzoekstatusWaarde
De waarden zijn ontleend aan de huidige functionele levenscyclus.
Enumeratie
Geregistreerd; Verwerkt
AV-06
Q-VTB-02
ontwerp/logisch-ontwerp.yaml · VerzoekstatusWaarde

### TaakstatusWaarde — TaakstatusWaarde
De waarden zijn ontleend aan de huidige functionele levenscyclus.
Enumeratie
Geregistreerd; Open; Uitgevoerd; Niet uitgevoerd; Ingetrokken
AV-18
ontwerp/logisch-ontwerp.yaml · TaakstatusWaarde

### BerichtstatusWaarde — BerichtstatusWaarde
De waarden zijn ontleend aan de huidige functionele levenscyclus.
Enumeratie
Geregistreerd; Beschikbaar
AV-24
ontwerp/logisch-ontwerp.yaml · BerichtstatusWaarde

### PROFIEL-VTB — Toepassing ontwerpstandaard
Eerste toepassing, geen volledige profielvalidatie of vastgestelde patroontoepassing.
0.11.0
IM04: Authenticiteit is intern voor de VTB-interacties; externe objecten zijn alleen als referentie opgenomen. · IM05: Eén registratiegrens; de drie onderdelen blijven logisch onderscheiden. · IM06: De drie hoofdobjecten zijn voorlopige kandidaten. Definitieve aggregate-grenzen zijn nog niet bepaald. · IM63: Geen algemeen interactiesupertype, nieuw deelstatusobject, verzendstatus, eigen partij- of documentobject toegevoegd. Gelezen in Portaal beperkt tot AV-31; verdere representatie open. Taakversie en Uitvoeringswijze volgens AV-28/29. · IM64: Logische operaties en relaties verwijzen naar bestaande normen en besluiten; er is geen tweede regelinventaris. · IM20/IM21: AV-29 verlangt Taakhistorie. Taaktoestand is voorlopige logische representatie; temporele specificatie nog uit te werken. · IM22/IM23: Registratietijd onderscheiden van effectieve tijd bij beschikbaarstelling Bericht; logische specificatie nog open.
RP01: De één-registergrens is bevestigd; concrete patroonvariant blijft te bepalen. · RP02: Onafhankelijke identiteit vereist een herleidbare identificatiekeuze; de vorm en toepasselijke variant zijn open. · RP03: Taakversionering vereist; patroonvariant, tijd en toestandshistorie nog uitwerken. · RP08: Externe referenties zijn noodzakelijk; broncontracten, identiteit en representatie nog toetsen. · RP15: AV-32 leidt informatiebeheer via meest recent relevante Zaak/Product, geïsoleerd Verzoek/Bericht eigen classificatie; concrete selectie-/overgangsregels open. · RP16: Betekenisvolle gebeurtenissen zijn bevestigd; eventcatalogus en patroonvariant nog niet vastgesteld. · RP17: De kandidaatoperaties concretiseren het gedrag; patroonparameters en technische afleiding volgen pas na afstemming.
Terugmeldvoorziening, concrete standaardconformiteit en volledigheid van model en afwijkingstoets.
Businessidentificatie, definitieve hoofdobjectgrenzen, temporaliteit, eigenaarschap, betrouwbaarheid, plusvelden, persoonsgegevens, archivering, zoek- en sorteerbaarheid en regelherkomst.
Verplichting indien niet bepaald, uniciteit, identificatie, betrouwbaarheid, persoonsgegeven, temporele betekenis, zoekbaarheid, sorteerbaarheid, verdere beperkingen en type-referentie.
Niet-bepaalde kardinaliteiten, muteerbaarheid, specificiteit, verwijder- en bewaarafhankelijkheid, verdere beperkingen.
Definitieve toepasselijkheid, volledige voorwaarden, feitelijke bron van input, alternatieve en foutuitkomsten en domeinspecifieke beperkingen.
ontwerp/logisch-ontwerp.yaml · PROFIEL-VTB

## VTB — voorlopig logisch overzicht

```mermaid
classDiagram
direction LR
class OT_V["Verzoek"]
OT_V : Verzoekstatus : VerzoekstatusWaarde [1]
class OT_T["Taak"]
OT_T : Taakstatus : TaakstatusWaarde [1]
class OT_B["Bericht"]
OT_B : Berichtstatus : BerichtstatusWaarde [1]
class OT_VT["VerzoekType"]
class OT_TT["TaakType"]
class OT_BT["BerichtType"]
class OT_UW["Uitvoeringswijze"]
class OT_TS["Taaktoestand"]
OT_TS : Verplicht karakter : Boolean [open]
class EXT_P["Partij"]
<<extern>> EXT_P
class EXT_Z["Zaak"]
<<extern>> EXT_Z
class EXT_PR["Product"]
<<extern>> EXT_PR
class EXT_D["Document"]
<<extern>> EXT_D
OT_V --> OT_VT : typering
OT_V --> "0..*" EXT_Z : rechtstreeks ontstane Zaken
OT_V --> EXT_P : afnemer
OT_V --> EXT_P : indiener
OT_V --> EXT_D : bijbehorend document
OT_T --> OT_TT : typering
OT_T --> EXT_Z : Zaakcontext
OT_T --> EXT_PR : Productcontext
OT_T --> EXT_P : geadresseerde
OT_T --> EXT_D : bijbehorend document
OT_B --> OT_BT : typering
OT_B --> "1" EXT_P : geadresseerde
OT_B --> EXT_Z : Zaakcontext
OT_B --> EXT_PR : Productcontext
OT_B --> EXT_D : bijbehorend document
OT_B --> OT_V : informeert over Verzoek
OT_B --> OT_T : informeert over Taak
OT_B --> OT_B : corrigeert of vult aan
OT_T --> OT_TS : historische toestanden
OT_TS --> OT_UW : geldende uitvoeringswijze
```

## Logisch — Verzoek

```mermaid
classDiagram
direction LR
class OT_V["Verzoek"]
OT_V : Verzoekstatus : VerzoekstatusWaarde [1]
class OT_B["Bericht"]
OT_B : Berichtstatus : BerichtstatusWaarde [1]
class OT_VT["VerzoekType"]
class EXT_P["Partij"]
<<extern>> EXT_P
class EXT_Z["Zaak"]
<<extern>> EXT_Z
class EXT_D["Document"]
<<extern>> EXT_D
OT_V --> OT_VT : typering
OT_V --> "0..*" EXT_Z : rechtstreeks ontstane Zaken
OT_V --> EXT_P : afnemer
OT_V --> EXT_P : indiener
OT_V --> EXT_D : bijbehorend document
OT_B --> OT_V : informeert over Verzoek
```

## Logisch — Taak

```mermaid
classDiagram
direction LR
class OT_T["Taak"]
OT_T : Taakstatus : TaakstatusWaarde [1]
class OT_B["Bericht"]
OT_B : Berichtstatus : BerichtstatusWaarde [1]
class OT_TT["TaakType"]
class OT_UW["Uitvoeringswijze"]
class OT_TS["Taaktoestand"]
OT_TS : Verplicht karakter : Boolean [open]
class EXT_P["Partij"]
<<extern>> EXT_P
class EXT_Z["Zaak"]
<<extern>> EXT_Z
class EXT_PR["Product"]
<<extern>> EXT_PR
class EXT_D["Document"]
<<extern>> EXT_D
OT_T --> OT_TT : typering
OT_T --> EXT_Z : Zaakcontext
OT_T --> EXT_PR : Productcontext
OT_T --> EXT_P : geadresseerde
OT_T --> EXT_D : bijbehorend document
OT_B --> OT_T : informeert over Taak
OT_T --> OT_TS : historische toestanden
OT_TS --> OT_UW : geldende uitvoeringswijze
```

## Logisch — Bericht

```mermaid
classDiagram
direction LR
class OT_V["Verzoek"]
OT_V : Verzoekstatus : VerzoekstatusWaarde [1]
class OT_T["Taak"]
OT_T : Taakstatus : TaakstatusWaarde [1]
class OT_B["Bericht"]
OT_B : Berichtstatus : BerichtstatusWaarde [1]
class OT_BT["BerichtType"]
class EXT_P["Partij"]
<<extern>> EXT_P
class EXT_Z["Zaak"]
<<extern>> EXT_Z
class EXT_PR["Product"]
<<extern>> EXT_PR
class EXT_D["Document"]
<<extern>> EXT_D
OT_B --> OT_BT : typering
OT_B --> "1" EXT_P : geadresseerde
OT_B --> EXT_Z : Zaakcontext
OT_B --> EXT_PR : Productcontext
OT_B --> EXT_D : bijbehorend document
OT_B --> OT_V : informeert over Verzoek
OT_B --> OT_T : informeert over Taak
OT_B --> OT_B : corrigeert of vult aan
```
