# VTB — publicatie en toepassing van ontwerpservices

VTB wordt ontsloten door dezelfde generieke AGM 2.0-services als Sociaal Domein; de [visuele doelarchitectuur](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/activiteiten/Subtooling/DOELARCHITECTUUR.md) staat bij de generieke tooling. De methoderepository is op dit moment privé; de link is bereikbaar voor gebruikers met toegang daartoe. De VTB-bronrepository zelf is openbaar.

## Scope van de eerste publicatie

- **Home / Raadplegen:** methode, scope, registratiearchitectuur en herleidbare beschikbare resultaten van activiteiten 1–5. De actuele ontwerpscope is externe dienstverlening. De drie kernconcepten Verzoek, Taak en Bericht vormen één VTB-registratie met drie logisch onderscheiden onderdelen; geen drie zelfstandig ontworpen registraties.
- **Gekoppelde registraties:** OpenKlant (partijen, vertegenwoordiging, contactmomenten), Zaak en individueel Product als dienstverleningscontext, DRC (Documentenregistratiecomponent). Toon bestaande bronverantwoordelijkheden en open hergebruiksvragen volgens [registratiearchitectuur](../registratiearchitectuur.md) en [hergebruik](../hergebruik.md); geen fictieve live GET of vastgestelde technische koppelingen.
- **Itereren:** generieke feedbackmodus met JSON-export; broncontext en projectidentiteit VTB, methode, scope, bronversie en recordidentiteit blijven herleidbaar. Niet automatisch verwerken in bronbestanden.
- **Integreren:** de [integrale viewer](../integraal.html) toont de expliciete samenhang binnen VTB; aansluiting op andere ontwerpbronnen is mogelijk zodra concrete, expliciete koppelingen zijn vastgelegd. Geen veronderstelde koppeling met Sociaal Domein vanwege alleen een gedeelde dienstverleningscontext.

## Status en vervolgstap

De bronbestanden bevatten de geaccepteerde kern van het conceptueel ontwerp, voorlopige uitwerkingen en open vragen. Activiteit 6 is gestart met een voorlopig logisch ontwerp; activiteiten 7–8 zijn nog niet uitgevoerd. De compacte 0.45-viewergenerator vraagt vandaag nog structurele bronrollen die VTB niet allemaal levert. De generieke service ondersteunt gedeeltelijke ontwerpen nu via de expliciete Markdown-leesindex. De leesindex structureert de raadpleegbare passages, maar migreert de ontwerpkennis niet naar een tweede gezaghebbende bron. Leg geen lege of verzonnen logische ontwerpresultaten vast om te kunnen genereren.

De VTB-publicatieconfiguratie en bronvergrendeling worden hier beheerd; de afgeleide zelfstandige HTML staat als `../index.html` in de openbare projectrepository. Geen extra publicatierepository nodig. GitHub Pages kan vanaf `main` / `/` worden geactiveerd. De bronrepository blijft gezaghebbend.

De publicatie mag alleen openbaar beschikbare VTB-inhoud en toegestane generieke presentatielogica bevatten. Externe private bronnen worden niet ingebed zonder afzonderlijke toestemming.



## Genereren en onderhouden

- [leesindex.json](leesindex.json): expliciete bronselecties (identiteiten, regelbereiken en tabelcellen); uitsluitend publicatie-index, geen ontwerpbron.
- [modelviewer.json](modelviewer.json), [presentatie.json](presentatie.json) en [bronvergrendeling.json](bronvergrendeling.json): generieke configuratie, scope/navigatie en gepinde versie.
- [Gegenereerde viewer](../index.html): raadplegen en itereren, met drie bestaande Mermaid-diagrammen. De Taak-levenscyclus staat als tekst in de bron en wordt als tekst getoond.
- De geaccepteerde VTB-besluiten worden onderscheiden van voorlopige voorstellen en hun status bij MijnServices; alle bronverwijzingen bevatten commit en regelnummer.

Met naastgelegen AGM2.0-checkout (Python, PyYAML, jsonschema en Graphviz):

```sh
python3 ../AGM2.0/activiteiten/Subtooling/modelviewer/genereer-compact.py --config publicatie/modelviewer.json
python3 ../AGM2.0/activiteiten/Subtooling/modelviewer/genereer-compact.py --config publicatie/modelviewer.json --check
```

Actualiseer bij inhoudelijke iteratie eerst de Markdown-bronnen en controleer de bronselecties. Commit die bronnen en leesindex, wijs de configuratie naar de nieuwe broncommit, gebruik `--lock`, genereer en publiceer daarna opnieuw. De viewer neemt geen privébronbestanden op. Activiteit 6 is nog in uitvoering en activiteiten 7–8 blijven nog uit te voeren; dit is geen formele 0.45-migratie of volledige bronvalidatie.

### Presentatieactualisatie 2 januari 2027

De registratieviewer is opnieuw gerenderd met de generieke compacte AGM-UI, zonder nieuwe ontwerp- of compositiestand. De gecomprimeerde bronpayload (inclusief broncommit en feedbackidentiteiten) is byte-identiek gebleven. De CSS en JavaScript-bundel zijn byte-identiek aan de [OpenPlan-referentiepublicatie](https://github.com/ivorstenbosch-maker/Modelviewer-Sociaal-Domein/blob/4e210760b93290c07368bc03b95f7056869c4bd7/openplan.html) op dezelfde peildatum.

- Bronpublicatie: [`index.html`](https://github.com/ivorstenbosch-maker/VTB_refactoring/blob/fbff20133345ebd2c0ab7223ab28e7227f936db5/index.html), SHA-256 `205ae66ba4b378ea7a7b0ef5d82592eab7cea2e56292889d497281aad5af90d7`.
- Centrale presentatielaag: [AGM2.0 `db1f90433a51`](https://github.com/ivorstenbosch-maker/AGM2.0/tree/db1f90433a51983406e9febbef9695dc8a9f334a/activiteiten/Subtooling/modelviewer).
- Nieuwe publicatie: SHA-256 `8f0a8a4d018987714a09e380308a1cb17c8987b5277ffb6260dce73e2c9898e6`.

De herpublicatie volgt het contract van `herpubliceer-presentatie.py` / `render_payload`: de vastgelegde bronpayload wordt in de actuele generieke template met de actuele UI-modules opgenomen. De volledige referentie-HTML is met dezelfde renderer en zijn eigen payload byte-identiek gereproduceerd. De VTB-bronnen, bronvergrendeling en integratieprojectie zijn niet gewijzigd.

## Integreren

- [Integrale viewer](https://ivorstenbosch-maker.github.io/VTB_refactoring/integraal.html): Bronrecords uit de actuele ontwerpselectie en vier expliciete registratierelaties vanuit dezelfde bronselectie als de registratieviewer.
- [integratie-projectie.json](integratie-projectie.json): afgeleide leesprojectie van de gepinde ontwerpbronnen; geen gezaghebbend ontwerpbestand.
- [integratie-config.json](integratie-config.json): selecteert de gepinde projectie, modelnamespace en scope. Geen koppeling met andere domeinmodellen geconfigureerd.
- De [generieke integratieservice](https://github.com/ivorstenbosch-maker/AGM2.0/tree/main/activiteiten/Subtooling/integratie) bezit de implementatie.

Met de naastgelegen AGM-checkout:

```sh
python3 ../AGM2.0/activiteiten/Subtooling/integratie/projectie.py --config publicatie/modelviewer.json --output publicatie/integratie-projectie.json
```

Commit de projectie, actualiseer de commit en blob in de integratieconfiguratie, en genereer:

```sh
node ../AGM2.0/activiteiten/Subtooling/integratie/genereer.mjs --config publicatie/integratie-config.json --output . --repo vtb=.
node ../AGM2.0/activiteiten/Subtooling/integratie/genereer.mjs --config publicatie/integratie-config.json --output . --repo vtb=. --check
```

## Iteratie: scenariobeproeving en logisch ontwerpen

- [Scenariobeproeving](../toetsing/scenariobeproeving.md): zes analytische walkthroughs, elf open besluitvragen. Geen uitgevoerde praktijktest of eindacceptatie.
- [Logische ontwerpbron](../ontwerp/logisch-ontwerp.yaml): machineleesbare voorlopige modelspecificatie. Nieuwe representaties en kwalificaties blijven voorstellen; de geaccepteerde conceptuele bronnen zijn ongewijzigd.
- [Logische leesweergave](logisch-ontwerp-leesweergave.md) en [Mermaid-overzicht](../ontwerp/logisch-ontwerp.mmd): afgeleid uit de logische bron. Detailweergaven Verzoek, Taak en Bericht zijn eveneens gegenereerd. Het bronbestand en de afgeleide leesprojectie worden in dezelfde broncommit vastgelegd.
- Gebruik de bestaande iteratiefunctie van de registratieviewer op de pagina's Scenariobeproeving, Open ontwerp- en besluitvragen en Logisch ontwerp. Feedback heeft een broncontext en stabiele ontwerp-ID; zij wijzigt geen gezaghebbende bron automatisch.

Voorafgaand aan de generieke viewerbouw: 

```sh
python3 publicatie/genereer-ontwerpweergave.py
python3 publicatie/genereer-ontwerpweergave.py --check
```

Dit is projectspecifieke publicatiewiring (geen tweede viewerimplementatie). De bestaande Markdown-adapter leest de afgeleide tekst en de expliciete leesindex; het logische YAML-bestand blijft gezaghebbend. De viewer toont open eigenschappen in details, niet als volledig gevalideerd specificatieprofiel. Genereer de bronvergrendeling, compacte viewer en integratieprojectie opnieuw volgens bovenstaande instructies. Behoud de originele broncommit van eerdere publicaties in Git-historie.

### Iteratieafhandeling
De cumulatieve `feedbackafhandeling.json` bevat uitsluitend bevestigde feedback-ID's en hun oorspronkelijke ontwerpcontext. De generieke AGM-iteratieservice verwijdert deze automatisch uit de lokale feedbackverzameling bij het laden van de nieuwe publicatie. Een export op zichzelf verwijdert niets. Voeg na verificatie van iedere volgende iteratie de afgehandelde ID/contextId-paren toe; publiceer niet de feedbacktekst.
