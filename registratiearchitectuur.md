# VTB — Registratiearchitectuur

Status: activiteit 4 voorlopig afgerond; consolidatie geaccepteerd. Zie [kennisbasis](kennisbasis.md) voor bindend AD-VTB-01, [behoeften](behoeften.md) en [hergebruik](hergebruik.md).

## Bevestigde functionele autonomie
VTB bewaakt de bedrijfsregels die inherent zijn aan betekenis, samenhang en functionele levenscyclus van de eigen informatieobjecten; waar vereist controleert het de aanwezigheid van de door het proces bepaalde rechtsgevolgen en communicatievoorwaarden, niet de inhoudelijke juistheid (AV-33). Dienstverleningsinhoudelijke beslissingen, uitvoering en beoordeling van resultaten behoren tot het dienstverleningsproces. VTB registreert vastgestelde of gemelde taakuitvoering.

## Bevestigd choreografieprincipe
VTB maakt betekenisvolle veranderingen in zijn informatieobjecten kenbaar. Afnemende componenten bepalen zelfstandig of en hoe zij reageren. VTB is geen centrale procesregisseur. Eventcatalogus en technische aflevermechanismen nog niet ontworpen.

## Bevestigde beschikbaarstelling en adressering
VTB is verantwoordelijk voor functionele beschikbaarstelling van eigen objecten. Authenticatie behoort tot de interactieservice, bijvoorbeeld het Portaal (AV-30). Adressering en kanalen behoren tot OpenKlant; VTB bevat uitsluitend verwijzingen naar de relevante informatie. Interactiecomponenten presenteren beschikbare informatie; toegangs- en vertegenwoordigingsvoorzieningen bepalen bevoegdheid. Verzending en attendering behoren tot communicatievoorzieningen, contactmomenten tot OpenKlant. Geen concrete verwijzingsstructuur, kanaalkeuze of technische autorisatie ontworpen.

## Interactie-inhoud
VTB is authentieke bron voor oorspronkelijke interactie-inhoud, niet voor onderliggende domeinfeiten. Opgave en vastgesteld feit, mededeling en beslissing, gevraagde en gerealiseerde betaling zijn onderscheiden feiten. Documenten blijven bij DRC.

## Geaccepteerde consolidatie
| ID | Architectuurprincipe |
| --- | --- |
| AP-VTB-01 | Eén ontkoppelde registratie met drie logisch onderscheiden onderdelen. |
| AP-VTB-02 | Authentieke registratie van interactieobjecten en oorspronkelijke interactie-inhoud. |
| AP-VTB-03 | Zelfstandige bewaking van objectgebonden bedrijfsregels en levenscycli. |
| AP-VTB-04 | Geen verantwoordelijkheid voor dienstverleningsinhoudelijke besluitvorming. |
| AP-VTB-05 | Choreografie door het kenbaar maken van betekenisvolle gebeurtenissen. |
| AP-VTB-06 | Hergebruik van authentieke informatie uit andere registraties. |
| AP-VTB-07 | Kanaalonafhankelijke registratie en functionele beschikbaarstelling. |
| AP-VTB-08 | Contextafhankelijk, registratieoverstijgend informatiebeheer. |

Binnen VTB: Verzoeken, Taken, Berichten, oorspronkelijke interactie-inhoud, interactiespecifieke betrokkenheid, VTB-typen, functionele levenscycli en beschikbaarstelling, betekenisvolle gebeurtenissen, objectgebonden regels en relaties met dienstverleningscontext. Buiten VTB: dienstverleningsprocessen, onderliggende domeinfeiten, partijgegevens, vertegenwoordiging, adresserings- en kanaalgegevens, contactmomenten, documentregistratie, verzending en attendering, juridische grondslagen en coördinatie van archivering. Openstaande hergebruiksvragen blijven gericht heropenbaar.

## Scopeverduidelijking bulkmailing
Bulkmailing is een afzonderlijke capability buiten VTB; deze scopekeuze is geaccepteerd en bevestigd op 30-12-2026 (AV-26). Motivatie: collectieve communicatie en schaalvraagstukken mogen het kernmodel niet onnodig compliceren. Positionering en eventuele samenhang blijven open; geen besluit over een aparte component.
