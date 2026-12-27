# VTB — Hergebruik onderzoeken

Status: activiteit 3 in uitvoering. Behoeftebasis: [behoeften.md](behoeften.md).

## Bevestigde architecturale hergebruikkeuzes
OpenKlant is aangewezen voor partijen (ook vertegenwoordigers en samenwerkingspartners), contactgegevens, vertegenwoordigingsrelaties en contactmomenten. VTB registreert de interactiespecifieke betrokkenheid. Verdere uitwerking van partijidentificatie en vertegenwoordiging is geparkeerd op aanwijzing van de architect. Geschiktheid van concrete specificaties is nog niet getoetst.

## Dienstverleningscontext
Zaken en individueel geleverde Producten zijn de aangewezen contextregistraties. Een Taak staat altijd in relatie tot een Zaak of Product, ook binnen planmatige dienstverlening. Een Plan is geen zelfstandige taakcontext. Een Verzoek en een Bericht kunnen zonder Zaak of Product bestaan. Voor informatiebeheer geldt het eerder bevestigde contextafhankelijke principe, met een afzonderlijke regel bij ontbreken van passende context. Cardinaliteiten en concrete verwijzingen zijn nog niet vastgesteld. De product- en dienstencatalogus is vooralsnog een kandidaat voor typering, niet voor individuele context.

## Documenten
DRC (Documentenregistratiecomponent) is de aangewezen authentieke registratie voor documenten bij VTB. VTB registreert de betekenisvolle betrokkenheid. Authentieke bron van gestructureerde aanvraaginhoud blijft open.

## Betalingen
‘Betalingenregistratie’ is een niet-gevalideerde hergebruikkandidaat. Authentieke bron van betalingsgegevens onbekend; geen eigen betalingsregistratie in VTB aangenomen. VTB stelt betaling niet zelf vast.

## Typering
VTB beheert de eigen VerzoekTypen, TaakTypen en BerichtTypen. Betekenis, eventuele externe typeringsrelaties en uitvoeringsmechanismen volgen bij conceptueel ontwerp.

## Juridische grondslag
De juridische grondslag wordt vastgelegd bij het overkoepelende dienstverleningsproces en is geen registratiegegeven van VTB. De eerder bevestigde behoefte aan inzicht in aard, toepasselijke rechtsgevolgen en termijn blijft gelden; authentieke vastlegging van concrete rechtsgevolgen nog te bepalen.

## Informatiebeheer
Een generieke archiveringsvoorziening coördineert archivering over registraties heen op basis van relaties tussen Verzoeken, Taken, Berichten en de Zaak. Dit is een generiek platformpatroon. Bij Verzoeken en Berichten zonder Zaak kent de archiveringsvoorziening de toepasselijke termijnen. Geen eigen termijncatalogus in VTB verondersteld. Uitwerking van productcontext zonder zaak, meerdere contexten en technische uitvoering blijft open.

## MijnServices
Bevestigd: VTB-onderzoek, informatiemodel en API vormen input voor MijnServices, niet andersom. MijnTaken en MijnBerichten zijn bronnen van ontwerpkennis en vergelijkingsmateriaal, geen bindend kader voor het interne VTB-model. Geconstateerde verschillen kunnen aanleiding geven tot voorstellen voor MijnServices.

## OpenVTB
Naast AD-VTB-01 zijn geen aanvullende verplicht te behouden bestaande ontwerpkeuzes opgegeven. Bestaande definities, attributen, relaties, regels en implementatie zijn hergebruikkandidaten; behoud bij geschiktheid voor geaccepteerde behoeften, gericht herontwerp bij afwijking. Eerder in de ontwerpdialoog bevestigde uitgangspunten blijven gelden. Concrete geschiktheidstoetsen zijn nog niet volledig uitgevoerd.
