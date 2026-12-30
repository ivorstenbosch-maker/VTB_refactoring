# VTB — scenariobeproeving

**Status:** analytische ontwerpbeproeving, ter beoordeling; geen praktijkvalidatie, uitvoerende test of nieuwe acceptatie.

**Basis:** [behoeften](../behoeften.md), [registratiearchitectuur](../registratiearchitectuur.md), [conceptueel ontwerp](../conceptueel-ontwerp.md), [hergebruik](../hergebruik.md) en [besluiten](../afwijkingen-en-voorstellen.md). AD-VTB-01 en de geaccepteerde besluiten blijven ongewijzigd. De scenario's zijn fictief en bevatten geen persoonsgegevens. De walkthrough toetst het beoogde ontwerp, niet de werking van OpenVTB of MijnServices. De bevindingen geven gerichte input aan [activiteit 6](../ontwerp/logisch-ontwerp.yaml).

## Scenario's

### SC-VTB-01 — Een aanvraag van een inwoner
Een inwoner dient een aanvraag voor een voorziening in. Het kanaal biedt dezelfde interactie na een verbindingsonderbreking opnieuw aan. De behandeling bepaalt of nul, één of meerdere Zaken ontstaan. Later wordt aanvullende informatie gevraagd.
**Toets:** B-VTB-01, B-VTB-04, B-VTB-06; AP-VTB-02, AP-VTB-04, AP-VTB-05; BR-V-01 t/m BR-V-05; AV-03 t/m AV-07.
**Bevinding:** De oorspronkelijke opgave blijft kenbaar, ook als geen Zaak ontstaat. Een heraanbieding is geen zelfstandige nieuwe aanvraag, terwijl een tweede zelfstandige aanvraag met dezelfde inhoud wel een ander Verzoek kan zijn. Een verzoek om aanvulling in het behandelend proces is een Taak en wijzigt het oorspronkelijke Verzoek niet.
**Gevolg:** Het onderscheid tussen interactie-identiteit, inhoud, verwerking en ontstane Zaken is toereikend op conceptueel niveau. De verwerking moet nul ontstane Zaken kunnen onderscheiden van nog niet verwerkt. Herleidbare interactie-identiteit, gestructureerde opgave, intrekking en aanvullingsrelatie vragen uitwerking (Q-VTB-01, Q-VTB-02). Geen Zaak verplicht stellen bij registratie.

### SC-VTB-02 — Initiatie vanuit bestaande dienstverlening
Tijdens de afhandeling van een aanvraag wordt voor dezelfde afnemer andere dienstverlening geïnitieerd, bijvoorbeeld werkdienstverlening. De bestaande dienstverleningscontext en de afnemer blijven herkenbaar zonder een procescomponent als Partij te registreren.
**Toets:** B-VTB-01, B-VTB-04, B-VTB-06; AP-VTB-04 t/m AP-VTB-06; AV-03, AV-06, AV-07.
**Bevinding:** Een zelfstandig Verzoek past bij de bestaande procesgrenzen. De context waaruit het Verzoek voortkomt is niet hetzelfde als de Zaak die als direct gevolg van verwerking ontstaat. VTB stuurt het nieuwe proces niet aan.
**Gevolg:** Houd procesmatige herkomst en directe ontstane Zaken betekenisvol onderscheiden. Vorm, bron en kardinaliteit van procesmatige herkomst zijn nog niet voldoende bepaald (Q-VTB-03). Hergebruik van contextregistraties blijft leidend.

### SC-VTB-03 — Een taak met een termijn en gewijzigde voorwaarden
Een behandelend proces vraagt aanvullingen. Een bijbehorend Bericht wordt beschikbaar gesteld; de Taak wordt open. De termijn verstrijkt zonder gemelde uitvoering. Het proces besluit de termijn te verlengen en informeert de geadresseerde. Daarna meldt een bevoegde bron uitvoering; het proces kan het resultaat nog onvoldoende achten.
**Toets:** B-VTB-02, B-VTB-03, B-VTB-04, B-VTB-05, B-VTB-06; AP-VTB-03 t/m AP-VTB-05; AV-09 t/m AV-18.
**Bevinding:** Overschrijding op zichzelf leidt niet tot afsluiting. De gewijzigde voorwaarden worden pas effectief met beschikbaarstelling van het wijzigingsbericht. Uitvoering en latere verwerking of beoordeling blijven gescheiden. Een nieuwe, inhoudelijk andere gevraagde handeling of andere geadresseerde vergt intrekking en een nieuwe Taak, geen overschrijving.
**Gevolg:** De functionele levenscyclus is bruikbaar. De precieze betekenis van termijnoverschrijding, historie van voorwaarden en bron van gemelde uitvoering blijven uit te werken (Q-VTB-04, Q-VTB-05). Het logische model wordt getoetst aan één taak met meerdere berichten en meerdere taken die één bericht delen (Q-VTB-06).

### SC-VTB-04 — Vertegenwoordiging en een samenwerkingspartner
Een gemachtigde dient namens een inwoner een aanvraag in. Later wordt een geadresseerde gevraagd om informatie te verstrekken. Een samenwerkingspartner kan eveneens een zelfstandige taak uitvoeren. De toegang tot interacties wordt via de aangewezen voorzieningen bepaald.
**Toets:** B-VTB-01, B-VTB-02, B-VTB-05, B-VTB-06; AP-VTB-06, AP-VTB-07; AV-03, AV-12, AV-15, AV-19, AV-25.
**Bevinding:** Afnemer, indiener, geadresseerde en feitelijke ontvanger hebben verschillende betekenissen. De eigen betrokkenheidsrelaties horen bij VTB; identiteit, vertegenwoordigingsrelaties, contactmomenten en bevoegdheid worden niet opnieuw authentiek geregistreerd door VTB.
**Gevolg:** Betrokkenheidsrollen moeten onderscheiden blijven. Exacte identificatie, bevoegdheids- en bewijsinformatie en kardinaliteiten worden niet ingevuld vóór de gericht benodigde bronafstemming (Q-VTB-05, Q-VTB-07).

### SC-VTB-05 — Een formele mededeling via verschillende kanalen
Een organisatie stelt een mededeling met een document beschikbaar aan één inhoudelijke geadresseerde. De communicatievoorziening biedt de mededeling via een gekozen kanaal aan; een bevoegde vertegenwoordiger kan ontvanger zijn. Na een mislukte verzending wordt dezelfde mededeling opnieuw aangeboden.
**Toets:** B-VTB-03 t/m B-VTB-06; AP-VTB-02, AP-VTB-05 t/m AP-VTB-07; AV-19 t/m AV-25.
**Bevinding:** Beschikbaarstelling, verzending, contactmoment en eventuele juridische kennisgeving zijn verschillende feiten. Herhaalde verzending creëert geen tweede Bericht. Documentauthenticiteit blijft bij DRC. Een zelfstandige mededeling hoeft geen Taak te betreffen.
**Gevolg:** Het model kan kanaalonafhankelijk blijven. De ontwerpbeproeving valideert geen juridische kennisgevingsvereisten. Geen leesstatus, juridische kennisneming of verzendstatus afleiden uit beschikbaarstelling. AV-23 blijft voorlopig en buiten de eerste logische uitwerking (Q-VTB-08).

### SC-VTB-06 — Correctie, aanvulling en afsluiting
Na beschikbaarstelling blijkt een mededeling onjuist. De organisatie stelt een correctiebericht beschikbaar. Een oorspronkelijke aanvraag bevat een onjuist gegeven en de behandeling registreert een aanvulling of correctie elders. De betrokken Zaken of Producten worden later beëindigd; een andere aanvraag heeft geen Zaak opgeleverd.
**Toets:** B-VTB-03, B-VTB-06; AP-VTB-02, AP-VTB-04, AP-VTB-06, AP-VTB-08; AV-04, AV-15, AV-20, AV-24.
**Bevinding:** De oorspronkelijke interactie blijft reconstrueerbaar. Een correctie op een beschikbaar Bericht is een nieuw Bericht en overschrijft het eerdere Bericht niet. Het einde van de dienstverleningscontext is niet automatisch het einde van de functionele VTB-toestand of een verwijdermoment.
**Gevolg:** De betekenis van correcties en de bron van gestructureerde aanvulling moeten worden onderscheiden van VTB's authentieke oorspronkelijke opgave. Regels voor ontbreken van context en meerdere bewaartermijnankers zijn nog niet uitgewerkt (Q-VTB-01, Q-VTB-02, Q-VTB-09).

## Beslisvragen voor de architect

Alle vragen zijn open, ook wanneer een voorlopige werkhypothese is opgenomen. De prioriteit betreft de huidige logische uitwerking, niet de urgentie van implementatie.

| ID | Vraag | Voorstel voor bespreking | Gevolg of afhankelijkheid | Prioriteit |
| --- | --- | --- | --- | --- |
| Q-VTB-01 | Hoe wordt de oorspronkelijke gestructureerde opgave authentiek onderscheiden van onderliggende domeinfeiten, bijlagen en latere aanvullingen? | Beschouw de oorspronkelijke opgave als onveranderlijk interactiegegeven; leg pas na brononderzoek de representatie, versie van de documentspecificatie en relatie naar aanvullingen of correcties vast. | Verzoekmodel, inhoud, reconstructie, DRC. | Hoog |
| Q-VTB-02 | Is intrekking van een Verzoek een apart functioneel feit, een overgang of beide; kan dit voor en na verwerking? | Onderscheid intrekking als eigen betekenis van afhandeling van initiatie. Kies geen extra status voordat het procesgedrag is afgestemd. | Verzoeklevenscyclus, intrekkingshandeling en correctiemechanisme. | Hoog |
| Q-VTB-03 | Hoeveel contexten kan een Taak hebben, en welke authentieke referentie geeft procesmatige herkomst van een Verzoek weer? | Behoud voorlopig de regel dat een Taak een Zaak of Product als context heeft. Laat de afzonderlijke kardinaliteiten, exclusiviteit en herkomstreferentie open. | Relaties, informatiebeheer en herkomst. | Hoog |
| Q-VTB-04 | Hoe is vastgelegd welke termijn, voorwaarden en uitvoeringswijze op welk moment gelden? | Bewaar oorspronkelijke en gewijzigde voorwaarden; maak de wijziging effectief bij beschikbaarstelling van het relevante Bericht. Stem de temporele representatie en de betekenis van overschrijding bij verlenging af. | Taakstatus, historie en wijzigingsoperatie. | Hoog |
| Q-VTB-05 | Welk betekenisvol uitvoerings- en verwerkingsfeit kan bevoegd worden gemeld, en welke bronverwijzing is minimaal vereist? | Modelleer uitvoering los van verwerking en behoud alleen voor reconstructie noodzakelijke informatie; VTB beoordeelt het dienstverleningsresultaat niet. | Taakgedrag, idempotentie van meldingen, registratiebron en choreografie. | Hoog |
| Q-VTB-06 | Hoe wordt bepaald welk Bericht een Taak opent of gewijzigde voorwaarden effectief maakt, ook bij meerdere Taken per Bericht? | Hergebruik een betekenisvolle expliciete Taak–Berichtrelatie; laat de precieze rol, minimumkardinaliteit vóór openstelling en wijzigingsbinding ter beoordeling. | Taak- en Berichtlevenscyclus, consistentie en kardinaliteit. | Hoog |
| Q-VTB-07 | Welke partijbetrokkenheden, identificatiemiddelen en minimale herkomst zijn noodzakelijk per interactie? | Verwijs naar gezaghebbende Partij-informatie; onderzoek werkelijk passende OpenKlant-specificaties zonder authenticiteit of bevoegdheidsstatus te dupliceren. | Externe referenties, rollen en eventuele persoonsgegevens. | Gericht brononderzoek |
| Q-VTB-08 | Is kanaaloverstijgende leesstatus werkelijk nodig en wat is de betekenis per partij? | Parkeer AV-23 tot de behoefte, partijbetekenis en bronverantwoordelijkheid zijn aangetoond. | Geen opname in de eerste logische specificatie; geen juridische kennisneming afleiden. | Later |
| Q-VTB-09 | Welke context bepaalt informatiebeheer bij meerdere Zaken of Producten, bij intrekking en wanneer geen context ontstaat? | Houd het contextprincipe en het afzonderlijke beleid bij ontbreken van context aan. Laat conflicterende bewaartermijnankers en concrete verwijderregels open. | Metadata, selectieregels en informatiebeheer. | Gericht brononderzoek |
| Q-VTB-10 | Welke versie van een VTB-type is toepasselijk en hoe worden uitvoeringswijze, typeversie en oorspronkelijke inhoud logisch gerepresenteerd? | Houd de typen zelfstandig en de toepasselijke VerzoekType-specificatie reconstrueerbaar; stem typeversie-identiteit en vorm van uitvoeringswijze af voordat attributen worden vastgelegd. | Typering, herhaalbaarheid en datatypes. | Hoog |
| Q-VTB-11 | Welke concrete rechtsgevolgen en communicatievoorwaarden zijn eigen interactiegegevens en welke worden vanuit het dienstverleningsproces ontsloten? | VTB maakt de concrete voorwaarden kenbaar zonder het juridische of dienstverleningsbesluit over te nemen. Valideer de bronverantwoordelijkheid en juridische toepasselijkheid afzonderlijk. | Taakvoorwaarden, Bericht en bronverwijzingen. | Gericht brononderzoek |

## Conclusie

De zes scenario's zijn op de bestaande ontwerpbronnen doorgelopen. Geen nieuw architectuurbesluit is nodig om de bekende betekenissen voorlopig logisch te structureren. De beslisvragen beperken bewust de volledigheid van activiteit 6. Er is geen formele eindacceptatie van activiteit 5 of integrale uitvoeringsacceptatie; een praktijkcasus van een domeindeskundige en toetsing tegen werkelijke broncontracten en bestaande implementatie volgen gericht. Voer de scenario's opnieuw uit na relevante beslissingen.
