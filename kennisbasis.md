# Kennisbasis VTB — eerste bronbeoordeling

Status: activiteit 1; voorlopige bronbeoordeling, met bindend bevestigd bestaand architectuurbesluit. Bronidentificaties verwijzen naar [bronnen.md](bronnen.md).

## Architectuur en patronen (B01, B06)

De patronen beschrijven functionele samenwerking tussen zelfstandige services, niet alleen technische communicatie. Gemeenschappelijk is het zelfstandig registreren van betekenisvolle informatie vóór verdere verwerking door andere componenten. Dit ondersteunt ontkoppeling van kanalen, processen en registraties. 
### AD-VTB-01 — Bindend architectuurbesluit

Verzoeken, Taken en Berichten worden ondergebracht in één zelfstandige, ontkoppelde registratiecomponent, zodat deze als (micro)service onafhankelijk kan worden doorontwikkeld. Binnen de component blijven de drie logisch onderscheiden.

**Motivering:** iedere extra registratie betekent een extra component en extra beheerlast. De afweging tussen ontkoppeling en beheerlast heeft geleid tot één component voor de drie logisch onderscheiden onderdelen.

**Herkomst en status:** mondelinge toelichting door de gebruiker, bevestigd als bindend op 22 december 2026. Dit is een geaccepteerde reconstructie, niet de oorspronkelijke besluittekst.

**Reikwijdte:** één registratiecomponent en logisch onderscheid zijn bindend; een gemeenschappelijk conceptueel supertype, gedeelde regels, relaties, API-indeling en interne technische structuur volgen niet uit dit besluit en blijven ontwerpvragen.

**Methodische bevinding (voorlopig):** logische onderscheiding vereist niet automatisch afzonderlijke registraties; operationele beheerlast kan mede de registratiegrens bepalen. Nog geen wijziging van de AGM-methode.

| Patroon | Expliciete bronkennis | Afgeleide kandidaatbehoefte (nog te beoordelen) |
| --- | --- | --- |
| Verzoek | Kanaal registreert aanvraag vóór proces/zaak; procescomponent bepaalt vervolg na notificatie. | Een ontvangen verzoek onafhankelijk van de latere procesafhandeling kunnen kennen en behandelen. |
| Taak | Procescomponent registreert taak, koppelt hoofdobject en beheert levenscyclus; portaal toont en verwerkt gebruikersacties. | Een uit te voeren handeling onafhankelijk van procescomponent en gebruikersinterface beschikbaar kunnen stellen en opvolgen. |
| Bericht | Procescomponent bepaalt inhoud en registreert vóór verzending; OMC/Notify bepaalt kanaal en verzorgt verzending. | Een mededeling onafhankelijk van kanaal en verzending kunnen vastleggen en beschikbaar stellen. |
| Platformnotificatie | Informatie-arme gebeurtenisverwijzing; ontvanger haalt gegevens op en voorziet in herstel bij gemiste events. | Wijzigingen kunnen signaleren zonder directe afhankelijkheid van afnemers. |

Bronlocaties: B06, hoofdstuk 11, Inleiding en paragrafen Notificatiepatroon, Verzoekenpatroon, Takenpatroon en Berichtenpatroon; overeenkomstige paragrafen B01. B06 overlapt inhoudelijk met B01 en geldt niet als onafhankelijke bevestiging.

## Eerste samenhang en spanningen

- **Choreografie:** voorlopige interpretatie: VTB levert duurzame informatieobjecten waarop autonome componenten kunnen reageren; het is niet daarmee zelf de procesregisseur. Geen bewijs voor een gemeenschappelijk supertype of uniforme levenscyclus.
- **Verzoek:** het patroon start vóór een zaak; een verplichte zaakrelatie bij registratie zou hiermee op gespannen voet staan. Nog toetsen aan model en scenario's.
- **Taak:** onderscheid tussen uitvoering door geadresseerde en beoordeling/verwerking door organisatie (B07, aanvulling 11-12). Nog geen keuze voor statusattribuut, gegevensgroep of toestandsmodel.
- **Bericht:** onderscheid inhoud, beschikbaarstelling, verzending en eventuele bewijsinformatie. B06 verdeelt verantwoordelijkheden maar bepaalt niet waar alle verzendfeiten authentiek thuishoren.
- **Notificatie:** platformevent (B06) en attendering van inwoner (B07, Taken vs. berichten) hebben verschillende doelen en informatie-inhoud. Niet gelijkstellen.
- **Taak/bericht:** B07 noemt zowel informele taak zonder bericht (situatietabel) als een definitie waarin iedere taak een bericht heeft (Informatieobjecten). Dit is een interne spanning, geen vastgestelde regel.
- **Grondslag en audit:** B05 vraagt grondslagverwijzing en reconstructie voor externe taken; B07 onderscheidt verwerkingsgrondslag, juridische grondslag en rechtsgevolg en stelt platformbrede correlatie voor. Onderliggende verantwoordingsbehoefte onderzoeken vóór toewijzing aan VTB of andere bronnen. Juridische juistheid niet gevalideerd.

## Eerstvolgende beoordeling

Vergelijk bovenstaande kandidaatbehoeften en spanningen met B02–B05. Fixeer de onderzochte softwareversie en onderscheid ontsluitingscontract van authentieke registratie. Beoordeel daarna welke behoeften voldoende onderbouwd zijn voor activiteit 2. Geen modelwijzigingen of nieuwe architectuurbesluiten in deze stap.

## Confrontatie bestaande modellen (22 december 2026)

Bronfixatie: B02 [OpenVTB main snapshot](https://github.com/maykinmedia/open-vtb/tree/2aca532aaae817e60391a7c8129c63bc05e4c1c1), modelbestanden onder src/openvtb/components/{verzoeken,taken,berichten}/models.py en constants.py van verzoeken en taken. B03 SIM-MijnTaken.respec.html blob 10c53f52ce0548eb7d13b0dbe428d3940fed923f (model 0.7.0, 8 december 2026); B04 SIM-MijnBerichten.respec.html blob 4c9a9ec6c54d3ffca0ef77fe03b5c9e350645b20. Beide rechtstreeks uit VNG-Realisatie GitHub gelezen; gepubliceerde ReSpec-pagina's niet leesbaar. B05 peildatum begin april 2026, dus geen actuele conformiteitstoets.

| Onderwerp | Waarneming | Beoordeling / open vraag |
| --- | --- | --- |
| Verzoek | VerzoekType met versies en JSON-schema; aanvraaggegevens, bronkenmerk, initiator/mede-initiator, document, bijlagen, betaling; gerelateerd object optioneel op modelniveau; geregistreerd/verwerkt. | Zelfstandigheid vóór zaak ondersteund op modelniveau. Betekenis verwerkt, ontvangstmoment, vertegenwoordiging, typebeheer en betaling nader bepalen. |
| Taak | ExterneTaak met URN geadresseerde, optionele gerelateerde objecten, verplichte einddatum, status open/uitgevoerd/niet uitgevoerd/afgebroken/verwerkt; betaal-, URL- en formuliertaak. | OWC-identificatiekritiek niet zonder meer actueel: URN aanwezig; filtergedrag niet getoetst. Uitvoering en verwerking zijn al onderscheiden als statuswaarden; overgangsregels en beoordeling niet vastgesteld. |
| Taak ReSpec | TAAK verplichtend, toegewezen aan één partij, precies één zaak of product/dienst, minimaal één bericht; type en optionele meervoudige rechtsgevolgen; ontstaan buiten scope. | Verschil met optionele relaties in code en informele taken in B07. Type naar aard van handeling onderscheiden van uitvoeringsmechanisme. |
| Bericht | BerichtType met kanaalgeschiktheid en handelingsperspectief; Bericht met ontvanger, publicatiedatum, gepubliceerd, lokaal openingsmoment, termijn, tekst en bijlagen; standaardbijlage verwijst naar concreet informatieobject. | Kanaal- en portaalgebonden gegevens in registratie: toetsen aan patroon. Publicatie/opening niet gelijk aan verzending of rechtsgeldige bekendmaking. |
| Bericht ReSpec | BERICHT aan één partij, type, optionele referenties naar taak/zaak/product/plan; BIJLAGETYPE verwijst naar informatieobjecttype. | Verschil tussen bijlagetype en standaardbijlage in code; behoefte aan beide onderzoeken. Inleiding gebruikt actor en partij inconsistent; formele relatie wijst naar partij. |
| Taak-bericht | MijnTaken verlangt minimaal één bericht per taak en maximaal één taak per bericht; MijnBerichten laat meerdere referenties toe; code heeft geen expliciete taak-berichtrelatie in de gelezen modellen. | Cardinaliteiten en betekenis van relatie integraal beoordelen; niet automatisch gelijkstellen. |
| Grondslag | Geen expliciet grondslag- of rechtsgevolgveld in ExterneTaak; MijnTaken heeft wel rechtsgevolg. | OWC en B07 leveren verantwoordingsvraag; juridische basis en rechtsgevolg onderscheiden, bronverantwoordelijkheid open. |

Beperking: statische modelinspectie, geen volledige serializers, events, filters, tests of runtime onderzocht; geen juridische validatie. Geen modelwijziging. De VNG-modellen zijn ontsluitingsgerichte bronnen, niet automatisch norm voor de interne registratie. AD-VTB-01 blijft bindend.
 
## Gerichte actualiteitsvergelijking MijnTaken ReSpec — 30-12-2026

De actuele Git-bron [MijnTaken ReSpec](https://github.com/VNG-Realisatie/MijnTaken-Respec/blob/d2235e852a8286af0ef681745abb5c1bda3ec09c/SIM-MijnTaken.respec.html) (commit 9 december 2026, SIM 0.7.0 van 8 december) is opnieuw beoordeeld. Dit is een ontsluitingsmodel, niet automatisch normatief voor de interne VTB-registratie.

| Onderwerp | Waarneming ReSpec | Gevolg voor VTB |
| --- | --- | --- |
| Aard en uitvoeringswijze | Taaktype omvat o.a. aanvullen, afspraak maken, betalen, informatie aanleveren en zienswijze. Het model heeft afzonderlijke specialisaties voor variabel formulier, standaardformulier (externe URL) en betaaltaak (o.a. bedrag/transactiekenmerk). | AV-08/28: zelfstandig Uitvoeringswijze-object in VTB, naast TaakType. De specialisaties leveren vergelijkingsmateriaal; de ReSpec definieert niet letterlijk dit generieke object. Exacte data en mappings nog te beoordelen. |
| Levenscyclus | ReSpec start met Open; na Uitgevoerd volgt Verwerkt; niet uitgevoerd kan automatisch worden vastgesteld. | VTB onderscheidt registratie/openstelling (AV-18), uitvoering en afzonderlijk verwerkingsfeit (AV-10). Termijnoverschrijding is niet automatisch afsluiting (AV-14). Geen ongemotiveerde kopie van ReSpec-status. |
| Historie | ReSpec-attributen bij Status taak en genoemde uitvoeringsspecialisaties geven geen materiële/formele historie aan. | VTB heeft expliciete reconstructiebehoefte bij veranderde voorwaarden en uitvoeringswijze (AV-29; IM20/21). Interne versionering blijft nodig, ook als het ontsluitingsmodel alleen actuele gegevens toont. |
| Taak–Bericht en context | ReSpec onderscheidt Bericht, Zaak en Product/Dienst als objecten, met eigen taakrelaties. | AV-16/17 en Q-VTB-06 bepalen betekenisvolle bindingsrol; meerdere taken per Bericht blijft als beproevingsscenario, concrete kardinaliteit nog open. |

Geen nieuwe implementatie- of conformiteitstoets; de bronvergelijking is gericht op deze feedbackpunten. 
