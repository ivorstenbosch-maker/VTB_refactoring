# VTB — Behoefte bepalen

Status: activiteit 2 voorlopig afgerond; geconsolideerde behoeften geaccepteerd op 22 december 2026. Zie [kennisbasis](kennisbasis.md) voor bronbeoordeling en AD-VTB-01.

## Bevestigde scope (22 december 2026)
De architecturale visie omvat betekenisvolle interacties tussen zelfstandig opererende deelnemers aan dienstverlening. De actuele ontwerpscope is beperkt tot externe dienstverlening aan inwoners en ondernemingen. Gemachtigden en bewindvoerders zijn inbegrepen. Taken kunnen ook gericht zijn aan samenwerkingspartners in de stad. Verzoeken kunnen vanuit een bestaand proces andere dienstverlening initiëren, bijvoorbeeld werkdienstverlening vanuit een uitkeringsaanvraag. Generieke technische componentinteracties, interne medewerkerstaken en interne dienstverlening vallen buiten de actuele scope. De bredere visie is geen aanvullende ontwerpeis.

## Kandidaatbehoeften
**B-VTB-01 — Initiatie dienstverlening:** Een behoefte aan dienstverlening moet zelfstandig kenbaar gemaakt en vastgelegd kunnen worden, ongeacht of deze rechtstreeks vanuit de afnemer of vanuit bestaande dienstverlening ontstaat, en onafhankelijk van de wijze waarop deze vervolgens wordt afgehandeld.

Status: akkoord op richting in ontwerpdialoog; verdere behoefteanalyse loopt. Initiator en afnemer kunnen verschillen; nog geen modelbesluit.

## Open vraag
Welke informatie over uitvoering en terugmelding van taken aan samenwerkingspartners is nodig voor de samenhangende dienstverlening? De taakuitvoering zelf en de registratie van uitvoeringsfeiten onderscheiden. Nog geen keuze over levenscyclus of bronverantwoordelijkheid.

## Bevestigde uitgangspunten Taken
Taken aan inwoners, ondernemingen, vertegenwoordigers en samenwerkingspartners kennen geen principieel functioneel onderscheid vanwege het soort geadresseerde. Ook vrijwillige handelingen vallen binnen de scope; een verplichtend karakter is geen noodzakelijk kenmerk. Dit wijkt af van de beperktere taakafbakening in MijnTaken.

**B-VTB-02 — Gevraagde handelingen (kandidaat):** Binnen de externe dienstverlening moet zelfstandig kenbaar gemaakt en vastgelegd kunnen worden welke handeling van een geadresseerde wordt verwacht, onder welke voorwaarden deze moet worden uitgevoerd en in hoeverre hieraan gevolg is gegeven, onafhankelijk van de wijze waarop de handeling wordt uitgevoerd.

Nog te bepalen: behoefte aan onderscheid tussen uitvoering, beoordeling en inhoudelijk resultaat. Geen keuze over attributen, statussen of registratieverantwoordelijkheid.

### Bevestigde afbakening taakuitvoering
Een taak is gericht op het uitvoeren van een gevraagde handeling, niet op het bereiken van een inhoudelijk geaccepteerd resultaat. Beoordeling van het resultaat en eventuele vervolgacties behoren tot de verdere dienstverlening; een onvoldoende resultaat leidt tot een nieuwe flow, eventueel met een nieuwe taak. VTB registreert dat uitvoering is vastgesteld of gemeld, maar stelt de uitvoering niet zelf vast. De precieze levenscyclus, bewijsinformatie, herkomst van de melding en bronverantwoordelijkheid voor inhoudelijke resultaten blijven ontwerpvragen.

### Bevestigde verantwoordings- en informatiebehoeften
De verantwoording over het vragen van een handeling behoort uitsluitend tot het achterliggende dienstverleningsproces. Vanuit de taak moet de geadresseerde wel inzicht kunnen krijgen in aanleiding, betekenis, toepasselijke rechtsgevolgen en termijn. Dit impliceert geen dubbele authentieke vastlegging. Juridische eisen aan kennisgevingen afzonderlijk valideren.

### Bevestigd ontwerpprincipe — iedere taak heeft een bericht
Iedere taak gaat gepaard met een bericht. Motivering: bij het uitzetten van een taak moet de organisatie zich inspannen om de geadresseerde daarvan op de hoogte te stellen. Dit is soms wettelijk verplicht en altijd wenselijk. Het principe geldt ook voor vrijwillige taken; de precieze toepassing op vertegenwoordiging en samenwerkingspartners, cardinaliteit in omgekeerde richting, moment van beschikbaarstelling en bewijs van kennisgeving zijn nog niet uitgewerkt. Een bericht is niet hetzelfde als een kennisgeving of bewijs van ontvangst.

### Bevestigde samenhang Taken en Berichten
Alle vier situaties zijn functioneel wenselijk: één taak met één bericht, één taak met meerdere berichten (bijvoorbeeld herinneringen), meerdere taken met één samenhangend bericht en een bericht zonder taak. Het berichtprincipe geldt voor alle geadresseerden. Dit is een functionele behoefte, nog geen formele cardinaliteitsregel. Afwijking van de eerder onderzochte MijnTaken-beperking tot maximaal één taak per bericht moet bij ontsluiting worden onderzocht. Moment van beschikbaarstelling en bewijs van kennisgeving blijven open.

### Bevestigde beschikbaarstelling Taken
Een taak mag pas beschikbaar worden gesteld aan de geadresseerde wanneer een bijbehorend bericht beschikbaar is. Succesvolle attendering is geen voorwaarde voor beschikbaarstelling; wettelijke kennisgevingsverplichtingen blijven afzonderlijk relevant.

## Berichten en reconstructie
Bevestigd: alle inhoudelijke uitgaande mededelingen binnen externe dienstverlening vallen in scope, ook zonder choreografische vervolgactie. Motivering: dienstverlening moet reconstrueerbaar zijn. De gebruiker benoemt ook registratie van contactmomenten vanuit deze behoefte.

**B-VTB-03 — Inhoudelijke mededelingen (kandidaat):** Binnen externe dienstverlening moeten inhoudelijke mededelingen aan geadresseerden zelfstandig vastgelegd en beschikbaar gesteld kunnen worden, onafhankelijk van de wijze waarop deze worden overgebracht.

Open: afbakening tussen Bericht en Contactmoment, samenhang en authentieke bronverantwoordelijkheid. Geen uitbreiding van de bindende VTB-registratiegrens aangenomen.

### Bevestigde afbakening Berichten en Contactmomenten
Een Bericht is een zelfstandig vastgelegde mededeling bedoeld voor beschikbaarstelling aan een geadresseerde. Mondelinge toelichtingen tijdens gesprekken behoren tot Contactmomenten, niet tot afzonderlijke Berichten. Het versturen van een Bericht is altijd een contactmoment. Contactmomenten worden geregistreerd in OpenKlant (door gebruiker bevestigd). Onderzoek naar hergebruik en samenhang met OpenKlant volgt in activiteit 3; geen technische koppeling, cardinaliteit of verdeling van verzendgegevens vastgesteld.

## Bevestigde afbakening Verzoeken
Actuele scope: initiatie van dienstverlening die doorgaans zaakgericht wordt afgehandeld, ook vanuit bestaande dienstverlening. Zaakvorming is een richtinggevend scopecriterium, geen harde bedrijfsregel. Reguliere informatievragen en afspraken vallen vooralsnog buiten scope. Aanvullen van gegevens op verzoek van het behandelend proces is uitvoering van een taak, geen nieuw verzoek.
Een Verzoek is een persistent informatieobject, ook wanneer geen zaak ontstaat. Het valt onder het informatiebeheer van de ontstane zaak, of onder een afzonderlijke informatiebeheerregel wanneer geen zaak volgt. Het dienstverleningsproces beoordeelt het verzoek en bepaalt het vervolg. Concrete bewaartermijnen, selectiegrondslagen, relaties en verwerking bij meerdere zaken zijn nog niet vastgesteld.

### Bevestigd gemeenschappelijk principe informatiebeheer
Voor Verzoeken, Taken en Berichten wordt informatiebeheer in beginsel bepaald door de dienstverleningscontext waarin het object ontstaat, met een afzonderlijke regel waar geen passende context bestaat. Functionele levenscyclus en informatiebeheerlevenscyclus zijn onderscheiden. Geen gemeenschappelijk supertype, concrete bewaartermijnen, selectiegrondslagen of regels voor meerdere contexten vastgesteld.

## Geaccepteerde consolidatie activiteit 2
Binnen externe dienstverlening aan inwoners en ondernemingen bestaat behoefte aan zelfstandig vastleggen, beschikbaar stellen en volgen van betekenisvolle interacties, onafhankelijk van interactiekanalen en procesimplementatie. Doelen: dienstverlening, choreografie en reconstrueerbaarheid.

| ID | Geaccepteerde behoefte |
| --- | --- |
| B-VTB-01 | Initiatie van dienstverlening zelfstandig kunnen vastleggen en beschikbaar stellen. |
| B-VTB-02 | Gevraagde handelingen, toepasselijke voorwaarden en uitvoering daarvan kenbaar kunnen maken en vastleggen. |
| B-VTB-03 | Inhoudelijke mededelingen onafhankelijk van communicatiekanaal kunnen vastleggen en beschikbaar stellen. |
| B-VTB-04 | Zelfstandig opererende componenten in staat stellen te reageren op betekenisvolle interacties en veranderingen daarin. |
| B-VTB-05 | Geadresseerden via verschillende interactiekanalen toegang bieden tot voor hen relevante informatie. |
| B-VTB-06 | Betekenisvolle interacties kunnen reconstrueren en overeenkomstig hun dienstverleningscontext beheren. |

Deze consolidatie vervangt de eerdere kandidaatformuleringen als actuele behoeftebasis; bevestigde scope en uitgangspunten hierboven blijven gelden. Activiteit 2 kan gericht worden heropend bij nieuwe inzichten.

## Scopeverduidelijking bulkmailing
Bulkmailing is een afzonderlijke capability, voorlopig buiten scope van VTB (AV-26). Motivatie: collectieve communicatie en schaalvraagstukken mogen het kernmodel niet onnodig compliceren. Positionering en eventuele samenhang blijven open; geen besluit over een aparte component.
