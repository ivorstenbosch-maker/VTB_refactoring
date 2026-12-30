# VTB — Conceptueel ontwerp

Status: activiteit 5 in uitvoering. Behoeften en architectuur: [behoeften.md](behoeften.md), [registratiearchitectuur.md](registratiearchitectuur.md). Definitiesbron: Bedrijfsobjecten en definities MijnServices – CONCEPT (aangeleverd DOCX, p. 1–2). Afwijkingen: [log](afwijkingen-en-voorstellen.md).

## Geaccepteerd kernmodel
Drie zelfstandige informatiegehelen (kandidaat-aggregates): Verzoek, Taak en Bericht. Geen gemeenschappelijk supertype vooralsnog; gedeelde betekenis wordt als dimensies onderzocht. Definitieve aggregate-grenzen en formele kardinaliteiten volgen later.

### Verzoek
Een tot een overheidsorganisatie gerichte vraag of aanspraak om een bepaalde beslissing, handeling of reactie te verkrijgen.

### Taak
Een welomschreven en afgebakende hoeveelheid werk dat iemand doet of moet doen, horende bij een ZAAK of betrekking hebbende op een PRODUCT.

### Bericht
Een zelfstandig vastgelegde mededeling van een overheidsorganisatie aan een burger, bedrijf of instelling, waarin informatie en/of documenten worden aangeboden.

Bronafwijking AV-01, geaccepteerd voor VTB. Externe begrippen worden niet opnieuw gedefinieerd.

## Kernweergave
```mermaid
classDiagram
 class Verzoek
 class Taak
 class Bericht
 class Zaak
 class Product
 class Partij
 class Document
 Verzoek --> Zaak : kan leiden tot
 Verzoek --> Partij : betrokkenheid
 Verzoek --> Document : bijbehorend
 Taak --> Zaak : context
 Taak --> Product : context
 Taak --> Partij : gericht aan
 Taak --> Document : bijbehorend
 Bericht --> Taak : informeert over
 Bericht --> Verzoek : informeert over
 Bericht --> Zaak : context
 Bericht --> Product : context
 Bericht --> Partij : gericht aan
 Bericht --> Document : bijbehorend
```

Zaak, Product, Partij en Document zijn extern. Het diagram is niet uitputtend. Gemeenschappelijke dimensies: identiteit, typering, partijbetrokkenheid, interactie-inhoud, dienstverleningscontext, functionele levenscyclus, informatiebeheer en choreografie. Verdieping volgt.

## Verzoek — conceptuele verdieping
Bevestigd: onderscheid tussen afnemer (voor wie dienstverlening wordt gevraagd), indiener (wie het verzoek kenbaar maakt) en procesmatige herkomst (vanuit welke bestaande dienstverlening het verzoek is geïnitieerd). Een procescomponent wordt niet kunstmatig als Partij geregistreerd. Vertegenwoordigingsrelaties blijven bij OpenKlant. Zie AV-03.

Bevestigd: de oorspronkelijke opgave is na indiening inhoudelijk onveranderlijk. Correcties en aanvullingen vinden plaats binnen verdere dienstverlening; intrekking verandert de levenscyclus, niet de oorspronkelijke opgave. Relaties, verwerkingsfeiten en levenscyclusgegevens kunnen zich ontwikkelen. Zie AV-04. Concrete correctiemechanismen, statussen en opslagvormen nog niet vastgesteld.

### VerzoekType
Zelfstandig referentieconcept binnen VTB: specificatie van de aard van een Verzoek en de vast te leggen informatie. Versiebeheer ondersteunt reconstructie van de toepasselijke specificatie. Eventuele relaties met ProductType en ZaakType zijn niet identiteitsbepalend. Zie AV-05.

### Functionele levenscyclus Verzoek
Geregistreerd: initiatie nog niet afgehandeld. Verwerkt: initiatie afgehandeld, onafhankelijk van de verdere dienstverlening. Het afhandelende proces bepaalt of Zaken ontstaan; VTB registreert dit resultaat. Zie AV-06.

```mermaid
stateDiagram-v2
    [*] --> Geregistreerd
    Geregistreerd --> Verwerkt
```

### Bedrijfsregels Verzoek
| ID | Regel |
| --- | --- |
| BR-V-01 | De oorspronkelijke opgave blijft na indiening ongewijzigd. |
| BR-V-02 | Herhaalde aanbieding van dezelfde interactie leidt niet tot een tweede Verzoek; inhoudelijke gelijkheid alleen bepaalt de identiteit niet. |
| BR-V-03 | Bij verwerking wordt vastgesteld of het Verzoek tot Zaken heeft geleid. |
| BR-V-04 | Alle rechtstreeks uit het Verzoek ontstane Zaken worden gerelateerd; nul, één of meerdere zijn toegestaan. Indirecte vervolgzaken vallen buiten deze relatie. |
| BR-V-05 | Verzoekverwerking staat los van de verdere levenscyclus van ontstane Zaken. |

Idempotentie (AV-07/27): OpenFormulieren pusht het Verzoek naar VTB. Heraanbieding van dezelfde interactie mag geen tweede Verzoek creëren; een zelfstandige aanvraag met dezelfde inhoud wel. Het technische identiteit- en aflevercontract (inclusief retries en conflicten) blijft te toetsen. Geen afzonderlijke classificatie van verwerkingsuitkomsten vastgesteld.

## Taak — conceptuele verdieping
### TaakType en uitvoeringswijze
Geaccepteerd (AV-08/28): TaakType betreft de inhoudelijke aard van de handeling. Uitvoeringswijze is een zelfstandig concept/object, onderscheiden van TaakType, bijvoorbeeld een formulier- of betaalwijze. De ontwerpvergelijking met MijnTaken ReSpec staat in de kennisbasis. Identiteit, referentie en concrete vormen worden logisch verder uitgewerkt.

## Geaccepteerde conceptuele beslissingen Taak
### AV-02 — Taakstatus
Een aanduiding van de stand van zaken van een TAAK met betrekking tot de uitvoering van de gevraagde handeling.

**Motivatie:** Uitvoering onderscheiden van beoordeling en verwerking.

### AV-09 — Individuele voorwaarden
Verplicht karakter, concrete termijn en toepasselijke rechtsgevolgen betreffen de individuele Taak; het proces bepaalt deze, VTB maakt ze kenbaar.

**Motivatie:** Voorwaarden hangen af van dienstverleningscontext.

### AV-10 — Procesverwerking
Uitgevoerd blijft taakstatus; afzonderlijk verwerkingsfeit wordt door het proces teruggemeld na verwerking. Event Taak uitgevoerd maakt uitvoering kenbaar; terugmelding is geen technische ontvangstbevestiging.

**Motivatie:** Reconstrueerbare choreografie zonder procesverantwoordelijkheid over te nemen.

### AV-11 — Uitvoeringsinhoud
VTB bewaart oorspronkelijke uitvoeringsopgave; externe authentieke gegevens via referenties, onder meer OpenKlant en DRC. Betaalsysteemkeuze valt buiten de registratiearchitectuur (AV-34).

**Motivatie:** Reconstructie zonder duplicatie.

### AV-12 — Atomiciteit
Een Taak heeft één betekenisvol uitvoeringsresultaat; onafhankelijk uitvoerbare handelingen zijn afzonderlijke Taken; geen deelstatus.

**Motivatie:** Eenvoudige zelfstandige levenscyclus.

### AV-13 — Openstelling
Beschikbaarstelling en openstelling vallen samen; geen afzonderlijk aanvangsmoment zonder behoefte.

**Motivatie:** Noodzakelijkheidsprincipe.

### AV-14 — Termijnoverschrijding
VTB stelt termijnoverschrijding vast en maakt deze kenbaar; proces bepaalt gevolgen; geen automatische sluiting.

**Motivatie:** Feit onderscheiden van dienstverleningsbesluit.

### AV-15 — Identiteit
Wezenlijk andere handeling of geadresseerde vereist intrekking en nieuwe Taak; voorwaarden en uitvoeringswijze kunnen wijzigen met versiehistorie van de Taak; wijziging wordt effectief bij beschikbaarstelling van het betrokken Bericht (AV-29).

**Motivatie:** Continuïteit en reconstructie.

### AV-16 — Bericht bij wijziging
Iedere voor geadresseerde betekenisvolle wijziging gaat gepaard met Bericht; proces bepaalt inhoud, VTB bewaakt samenhang.

**Motivatie:** Actieve informatie over gewijzigde voorwaarden.

### AV-17 — Consistente overgang
Betekenisvolle wijziging wordt effectief met beschikbaarstelling bijbehorend Bericht; succesvolle verzending of kennisneming is geen voorwaarde.

**Motivatie:** Voorkom tegenstrijdige actuele informatie.

### AV-18 — Levenscyclus en uitvoeringsvaststelling
Geregistreerd → Open zodra Bericht beschikbaar is; Geregistreerd kan ook naar Ingetrokken. Open → Uitgevoerd, Niet uitgevoerd of Ingetrokken. Betekenisvolle wijziging kan Open behouden. Uitvoering wordt geregistreerd op basis van bevoegd gemeld uitvoeringsfeit, onafhankelijk van uitvoeringswijze.

**Motivatie:** Generieke ontkoppelde registratie en expliciet onderscheid tussen registratie en openstelling.

Technische invulling en OpenVTB-implementatievergelijking blijven open. MijnTaken ReSpec 0.7.0 is gericht vergeleken in [kennisbasis](kennisbasis.md); het ontsluitingsmodel is geen automatisch intern VTB-model.

## Bericht — conceptuele verdieping
### AV-19 — Geadresseerde en ontvanger
VTB registreert de inhoudelijke geadresseerde; daadwerkelijke ontvangers en contactmomenten worden in OpenKlant vastgelegd. Vertegenwoordiging blijft bij OpenKlant.

**Motivatie:** Eén authentieke mededeling kan aan meerdere bevoegde ontvangers via verschillende kanalen worden verstrekt zonder duplicatie.
**Status:** Geaccepteerd.

### AV-20 — Onveranderlijkheid Bericht
Na beschikbaarstelling blijft de inhoud onveranderd. Correcties en aanvullingen zijn nieuwe Berichten met waar nodig een relatie naar het oorspronkelijke Bericht. Herhaalde verzending gebruikt hetzelfde Bericht en een nieuw Contactmoment.

**Motivatie:** Behoud van authentieke communicatiehistorie.
**Status:** Geaccepteerd.

### AV-21 — Handelingsperspectief en Taak
Bericht kan handelingsperspectief bevatten; zelfstandige registratie en opvolging van concrete gevraagde handelingen vindt uitsluitend via Taak plaats.

**Motivatie:** Voorkomen van overlappende verantwoordelijkheden.
**Status:** Geaccepteerd.

### AV-22 — Communicatievoorwaarden
VTB maakt inhoudelijk noodzakelijke communicatievoorwaarden kenbaar; de communicatievoorziening bepaalt geschikte concrete kanalen. Kanaalvoorkeur en adressering blijven bij OpenKlant.

**Motivatie:** Kanaalonafhankelijkheid zonder verlies van inhoudelijke communicatie-eisen.
**Status:** Geaccepteerd.

### AV-23 — Leesstatus (historisch voorstel; vervangen door AV-31)
Geaccepteerde begrenzing: uitsluitend “Gelezen in Portaal”. Geen kanaaloverstijgende leesstatus, geen bewijs van juridische kennisneming. Betekenis per persoon/vertegenwoordigde partij, bronhouderschap en contract blijven te bepalen (AV-31).

**Motivatie:** Consistente gebruikerservaring; meerwaarde afwegen tegen aanzienlijke complexiteit.
**Status:** Begrenzing geaccepteerd op 30-12-2026; verdere logische uitwerking open.

### AV-24 — Levenscyclus Bericht
Geregistreerd → Beschikbaar. Bericht blijft in beginsel beschikbaar; correctie vervangt het origineel niet. Informatiebeheer en toegangsbeperkingen staan los van functionele status.

**Motivatie:** Communicatiehistorie behouden zonder overbodige levenscyclus.
**Status:** Geaccepteerd.

### AV-25 — Eén geadresseerde
Precies één inhoudelijke geadresseerde per Bericht; meerdere bevoegde ontvangers mogelijk via contactmomenten.

**Motivatie:** Zelfstandige reconstructie en eenvoud van individuele beschikbaarstelling en informatiebeheer.
**Status:** Geaccepteerd.

### AV-26 — Bulkmailing buiten scope
Bulkmailing is een afzonderlijke capability buiten VTB; scopekeuze geaccepteerd (AV-26), bevestigd op 30-12-2026. Positionering en samenhang blijven open; geen besluit over afzonderlijke registratie of component.

**Motivatie:** Collectieve communicatie en schaalvraagstukken compliceren het kernmodel onnodig.
**Status:** Geaccepteerd.

```mermaid
stateDiagram-v2
    [*] --> Geregistreerd
    Geregistreerd --> Beschikbaar
```

BerichtType specificeert aard en vast te leggen informatie. Onderwerp, oorspronkelijke mededeling, documentreferenties en contextrelaties vormen de kandidaatstructuur. De volgende stap is scenario-beproeving binnen activiteit 5; geen formele eindacceptatie.
