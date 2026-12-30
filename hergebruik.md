# VTB — Hergebruik onderzoeken

Status: activiteit 3 in uitvoering. Behoeftebasis: [behoeften.md](behoeften.md).

## Bevestigde architecturale hergebruikkeuzes
OpenKlant is aangewezen voor partijen (ook vertegenwoordigers en samenwerkingspartners), contactgegevens, vertegenwoordigingsrelaties en contactmomenten. VTB registreert de interactiespecifieke betrokkenheid. Authenticatie berust bij de interactieservice, bijvoorbeeld het Portaal (AV-30); VTB vertrouwt op een verifieerbare geauthenticeerde context en bewaakt zijn eigen toegangsregels. Exacte partijreferenties en vertegenwoordiging blijven te toetsen. Geschiktheid van concrete specificaties is nog niet getoetst.

## Dienstverleningscontext
Zaken en individueel geleverde Producten zijn de aangewezen contextregistraties. Een Taak staat altijd in relatie tot een Zaak of Product, ook binnen planmatige dienstverlening. Een Plan is geen zelfstandige taakcontext. Een Verzoek en een Bericht kunnen zonder Zaak of Product bestaan. Voor informatiebeheer geldt het eerder bevestigde contextafhankelijke principe, met een afzonderlijke regel bij ontbreken van passende context. Cardinaliteiten en concrete verwijzingen zijn nog niet vastgesteld. De product- en dienstencatalogus is vooralsnog een kandidaat voor typering, niet voor individuele context.

## Documenten
DRC (Documentenregistratiecomponent) is de aangewezen authentieke registratie voor documenten bij VTB. VTB registreert de betekenisvolle betrokkenheid. VTB is de authentieke bron van het Verzoek inclusief de oorspronkelijke gestructureerde opgave (AV-27). Onderliggende domeinfeiten en documenten blijven bij hun eigen bron.

## Betalingen
De feitelijke betaalvoorziening wordt door de dienstverleningsoplossing gekoppeld; keuze en registratie van het betaalsysteem vallen buiten deze registratiearchitectuur (AV-34). VTB stelt betaling niet zelf vast.

## Typering
VTB beheert de eigen VerzoekTypen, TaakTypen en BerichtTypen. Betekenis, eventuele externe typeringsrelaties en uitvoeringsmechanismen volgen bij conceptueel ontwerp.

## Juridische grondslag
De juridische grondslag wordt vastgelegd bij het overkoepelende dienstverleningsproces en is geen registratiegegeven van VTB. De eerder bevestigde behoefte aan inzicht in aard, toepasselijke rechtsgevolgen en termijn blijft gelden; het dienstverleningsproces bepaalt de inhoud van rechtsgevolgen en communicatievoorwaarden; VTB controleert aanwezigheid waar vereist en bewaakt eigen objectgebonden regels, niet inhoudelijke juistheid (AV-33).

## Informatiebeheer
Een generieke archiveringsvoorziening coördineert informatiebeheer registratieoverstijgend. Voor een VTB-object is de meest recente relevante Zaak of het meest recente relevante Product de leidende context; historische contextrelaties blijven herleidbaar. Geïsoleerde Verzoeken en Berichten krijgen een eigen selectielijstclassificatie; Taken hebben altijd een Zaak/Product. Dit bepaalt de context, niet automatisch de bewaartermijn of een nieuw startmoment (AV-32). Selectielijstklassen, recency-criterium, overgang en uitvoeringsregels blijven te toetsen.

## MijnServices
Bevestigd: VTB-onderzoek, informatiemodel en API vormen input voor MijnServices, niet andersom. MijnTaken en MijnBerichten zijn bronnen van ontwerpkennis en vergelijkingsmateriaal, geen bindend kader voor het interne VTB-model. Geconstateerde verschillen kunnen aanleiding geven tot voorstellen voor MijnServices.

## OpenVTB
Naast AD-VTB-01 zijn geen aanvullende verplicht te behouden bestaande ontwerpkeuzes opgegeven. Bestaande definities, attributen, relaties, regels en implementatie zijn hergebruikkandidaten; behoud bij geschiktheid voor geaccepteerde behoeften, gericht herontwerp bij afwijking. Eerder in de ontwerpdialoog bevestigde uitgangspunten blijven gelden. Concrete geschiktheidstoetsen zijn nog niet volledig uitgevoerd.
