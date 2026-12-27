# VTB — Afwijkingen en voorstellen

Dit log maakt verschillen met bestaande ontwerpkennis zichtbaar en volgt voorstellen voor verdere ontwikkeling van MijnServices. Het is geen tweede gezaghebbend informatiemodel. Geaccepteerde VTB-definities staan in [conceptueel-ontwerp.md](conceptueel-ontwerp.md). Acceptatie voor VTB betekent niet acceptatie door MijnServices.

| ID | Onderwerp | Status VTB | Status MijnServices |
| --- | --- | --- | --- |
| AV-01 | Definitie Bericht | Geaccepteerd | Voorstel, nog niet ingediend |
| AV-02 | Definitie Taakstatus | Geaccepteerd | Te beoordelen |
| AV-03 | Partijbetrokkenheid en procesmatige herkomst Verzoek | Geaccepteerd | Te beoordelen |
| AV-04 | Onveranderlijkheid oorspronkelijke opgave | Geaccepteerd | Te beoordelen |
| AV-05 | Zelfstandig VerzoekType | Geaccepteerd | Te beoordelen |
| AV-06 | Verzoekverwerking en ontstane Zaken | Geaccepteerd | Te beoordelen |
| AV-07 | Idempotentie Verzoek | Geaccepteerd | Te beoordelen |
| AV-08 | Aard Taak versus uitvoeringswijze | Geaccepteerd | Te beoordelen |
| AV-09 | Individuele voorwaarden | Geaccepteerd | Te beoordelen |
| AV-10 | Procesverwerking | Geaccepteerd | Te beoordelen |
| AV-11 | Uitvoeringsinhoud | Geaccepteerd | Te beoordelen |
| AV-12 | Atomiciteit | Geaccepteerd | Te beoordelen |
| AV-13 | Openstelling | Geaccepteerd | Te beoordelen |
| AV-14 | Termijnoverschrijding | Geaccepteerd | Te beoordelen |
| AV-15 | Identiteit | Geaccepteerd | Te beoordelen |
| AV-16 | Bericht bij wijziging | Geaccepteerd | Te beoordelen |
| AV-17 | Consistente overgang | Geaccepteerd | Te beoordelen |
| AV-18 | Levenscyclus en uitvoeringsvaststelling | Geaccepteerd | Te beoordelen |
| AV-19 | Geadresseerde en ontvanger | Geaccepteerd | Te beoordelen |
| AV-20 | Onveranderlijkheid Bericht | Geaccepteerd | Te beoordelen |
| AV-21 | Handelingsperspectief en Taak | Geaccepteerd | Te beoordelen |
| AV-22 | Communicatievoorwaarden | Geaccepteerd | Te beoordelen |
| AV-23 | ‘Kanaaloverstijgende leesstatus’ | Voorlopig | Te beoordelen |
| AV-24 | Levenscyclus Bericht | Geaccepteerd | Te beoordelen |
| AV-25 | Eén geadresseerde | Geaccepteerd | Te beoordelen |
| AV-26 | Bulkmailing buiten scope | Geaccepteerd | Te beoordelen |

## AV-01 — Bericht kanaalonafhankelijk definiëren

**Bron:** Bedrijfsobjecten en definities MijnServices – CONCEPT, p. 1 en 7 (aangeleverd DOCX).

**Bestaande definitie:** Digitale post dat een overheidsorganisatie naar een burger, bedrijf of instelling stuurt, waarin informatie en/of documenten worden aangeboden die de burger, het bedrijf of de instelling in de persoonlijke digitale postbus ontvangt.

**Geaccepteerd voorstel:** zie [Bericht](conceptueel-ontwerp.md#bericht).

**Motivering:** de persoonlijke digitale postbus is een ontsluitingskanaal, geen wezenlijk kenmerk van het authentieke Bericht. Zie AP-VTB-02 en AP-VTB-07 in [registratiearchitectuur.md](registratiearchitectuur.md). Het onderscheid tussen mededeling, beschikbaarstelling, verzending en contactmoment blijft behouden.

**Gevolg:** kanaalonafhankelijke definitie voor VTB; voorstel voor MijnServices, nog niet extern afgestemd.

## AV-02 — Taakstatus en resultaat

**Bron:** hetzelfde document, p. 5. Bestaande definitie: Een aanduiding van de stand van zaken van een TAAK op basis van betekenisvol behaald resultaat voor de initiator van de TAAK.

**Aandachtspunt:** de geaccepteerde behoefteanalyse onderscheidt uitvoering van de gevraagde handeling van inhoudelijke acceptatie van het resultaat. Bij het ontwerpen van de taaklevenscyclus toetsen of de bestaande definitie daarmee verenigbaar is. Vervangende definitie inmiddels geaccepteerd; zie de geconsolideerde beslissing AV-02 hieronder.

## AV-03 — Partijbetrokkenheid en procesmatige herkomst
**Bron:** OpenVTB alfa, eerder onderzochte verzoekmodellen met initiator en mede-initiator; zie kennisbasis.md. **Voorstel:** onderscheid afnemer, indiener en procesmatige herkomst; zie conceptueel-ontwerp.md. **Motivering:** vertegenwoordiging en procesoverstijgende initiatie zonder procescomponent als Partij. Precieze vergelijking met bestaande rollen nog te verdiepen; geen bewezen implementatietekortkoming.

## AV-04 — Behoud oorspronkelijke opgave
**Bron:** geaccepteerde behoefte aan reconstrueerbaarheid en AP-VTB-02; OpenVTB verzoekmodel als hergebruikkandidaat. **Voorstel:** oorspronkelijke opgave na indiening inhoudelijk onveranderlijk; zie conceptueel-ontwerp.md. **Motivering:** onderscheid tussen oorspronkelijke interactie en latere verwerking. **Gevolg:** correcties, aanvullingen en intrekking overschrijven de oorspronkelijke opgave niet. Of bestaande implementatie dit al afdwingt is nog niet onderzocht; geen bewezen afwijking.

## AV-05 — Zelfstandig VerzoekType
**Bron:** OpenVTB alfa, VerzoekType met versies en schema. **Voorstel:** behoud zelfstandig type en versieerbaarheid; externe ProductType- en ZaakType-relaties zijn niet identiteitsbepalend. **Motivering:** verschillende verzoeken rond hetzelfde product en reconstructie van oorspronkelijke opgave. **Aard:** behoud en verduidelijking; geen bewezen afwijking.

## AV-06 — Verzoekverwerking en ontstane Zaken
**Bron:** OpenVTB alfa, geregistreerd/verwerkt en optionele contextrelatie. **Voorstel:** behoud eenvoudige levenscyclus; verwerking betreft initiatie, niet dienstverlening. Stel bij verwerking vast of Zaken ontstonden en relateer alle rechtstreeks ontstane Zaken (nul, één of meerdere). **Motivering:** reconstructie en ontkoppeling van initiatie en afhandeling. **Gevolg:** expliciete bedrijfsregels; precieze vergelijking met implementatie nog open.

## AV-07 — Idempotentie Verzoek
**Bron:** architectuurprincipes en bevestigde ontwerpkeuze. **Voorstel:** herhaalde aanbieding van dezelfde interactie creëert geen tweede Verzoek; inhoudelijk identieke zelfstandige interacties mogen afzonderlijk bestaan. **Motivering:** betrouwbare ontkoppelde registratie zonder inhoudelijke beoordeling van dubbele aanvragen door VTB. **Gevolg:** technische uitwerking later; bestaande implementatie nog niet getoetst.

## AV-08 — Aard van de Taak versus uitvoeringswijze
**Bron:** OpenVTB alfa, formulier-, betaal- en URL-taken; eerdere vergelijking in kennisbasis.md. **Voorstel:** TaakType primair baseren op de inhoudelijke aard van de gevraagde handeling; uitvoeringswijze afzonderlijk modelleren. **Motivering:** doel en middel onderscheiden en kanaalonafhankelijkheid ondersteunen. **Gevolg:** herbeoordeling van bestaande specialisaties; precieze modellering en vergelijking met implementatie nog open. **Status:** geaccepteerd voor VTB; MijnServices te beoordelen.

## Geconsolideerde geaccepteerde voorstellen Taak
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
VTB bewaart oorspronkelijke uitvoeringsopgave; externe authentieke gegevens via referenties, onder meer OpenKlant en DRC. Betalingenregistratie blijft kandidaat.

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
Wezenlijk andere handeling of geadresseerde vereist intrekking en nieuwe Taak; voorwaarden en uitvoeringswijze kunnen wijzigen met behoud van historie.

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

Technische invulling en precieze vergelijking met bestaande implementatie nog open. Bij iedere beslissing wordt een korte motivatie vastgelegd.

## Voorstellen Bericht en scope
### AV-19 — Geadresseerde en ontvanger
VTB registreert de inhoudelijke geadresseerde; daadwerkelijke ontvangers en contactmomenten worden in OpenKlant vastgelegd. Vertegenwoordiging blijft bij OpenKlant.

**Motivatie:** Eén authentieke mededeling kan aan meerdere bevoegde ontvangers via verschillende kanalen worden verstrekt zonder duplicatie.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-20 — Onveranderlijkheid Bericht
Na beschikbaarstelling blijft de inhoud onveranderd. Correcties en aanvullingen zijn nieuwe Berichten met waar nodig een relatie naar het oorspronkelijke Bericht. Herhaalde verzending gebruikt hetzelfde Bericht en een nieuw Contactmoment.

**Motivatie:** Behoud van authentieke communicatiehistorie.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-21 — Handelingsperspectief en Taak
Bericht kan handelingsperspectief bevatten; zelfstandige registratie en opvolging van concrete gevraagde handelingen vindt uitsluitend via Taak plaats.

**Motivatie:** Voorkomen van overlappende verantwoordelijkheden.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-22 — Communicatievoorwaarden
VTB maakt inhoudelijk noodzakelijke communicatievoorwaarden kenbaar; de communicatievoorziening bepaalt geschikte concrete kanalen. Kanaalvoorkeur en adressering blijven bij OpenKlant.

**Motivatie:** Kanaalonafhankelijkheid zonder verlies van inhoudelijke communicatie-eisen.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-23 — ‘Kanaaloverstijgende leesstatus’
Voorlopige kandidaat: leesstatus per Bericht en Partij in VTB, onafhankelijk van presentatiekanaal. Geen bewijs van kennisneming of juridisch feit. Niet definitief in kernmodel; persoonsgebonden versus vertegenwoordigde partij, autorisatie en synchronisatie nog te onderzoeken.

**Motivatie:** Consistente gebruikerservaring; meerwaarde afwegen tegen aanzienlijke complexiteit.
**Status:** Voorlopig; geen definitieve modelkeuze; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-24 — Levenscyclus Bericht
Geregistreerd → Beschikbaar. Bericht blijft in beginsel beschikbaar; correctie vervangt het origineel niet. Informatiebeheer en toegangsbeperkingen staan los van functionele status.

**Motivatie:** Communicatiehistorie behouden zonder overbodige levenscyclus.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-25 — Eén geadresseerde
Precies één inhoudelijke geadresseerde per Bericht; meerdere bevoegde ontvangers mogelijk via contactmomenten.

**Motivatie:** Zelfstandige reconstructie en eenvoud van individuele beschikbaarstelling en informatiebeheer.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.

### AV-26 — Bulkmailing buiten scope
Bulkmailing is een afzonderlijke capability, voorlopig buiten VTB. Positionering en samenhang blijven open; geen besluit over afzonderlijke registratie of component.

**Motivatie:** Collectieve communicatie en schaalvraagstukken compliceren het kernmodel onnodig.
**Status:** Geaccepteerd voor VTB; MijnServices te beoordelen. Vergelijking met implementatie nog open.
