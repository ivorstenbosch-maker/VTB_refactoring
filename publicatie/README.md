# VTB — publicatie en toepassing van ontwerpservices

VTB wordt ontsloten door dezelfde generieke AGM 2.0-services als Sociaal Domein; de [visuele doelarchitectuur](https://github.com/ivorstenbosch-maker/AGM2.0/blob/main/activiteiten/Subtooling/DOELARCHITECTUUR.md) staat bij de generieke tooling. De methoderepository is op dit moment privé; de link is bereikbaar voor gebruikers met toegang daartoe. De VTB-bronrepository zelf is openbaar.

## Scope van de eerste publicatie

- **Home / Raadplegen:** methode, scope, registratiearchitectuur en herleidbare beschikbare resultaten van activiteiten 1–5. De actuele ontwerpscope is externe dienstverlening. De drie kernconcepten Verzoek, Taak en Bericht vormen één VTB-registratie met drie logisch onderscheiden onderdelen; geen drie zelfstandig ontworpen registraties.
- **Gekoppelde registraties:** OpenKlant (partijen, vertegenwoordiging, contactmomenten), Zaak en individueel Product als dienstverleningscontext, DRC (Documentenregistratiecomponent). Toon bestaande bronverantwoordelijkheden en open hergebruiksvragen volgens [registratiearchitectuur](../registratiearchitectuur.md) en [hergebruik](../hergebruik.md); geen fictieve live GET of vastgestelde technische koppelingen.
- **Itereren:** generieke feedbackmodus met JSON-export; broncontext en projectidentiteit VTB, methode, scope, bronversie en recordidentiteit blijven herleidbaar. Niet automatisch verwerken in bronbestanden.
- **Integreren:** aansluiting op expliciet geselecteerde andere ontwerpbronnen indien een concrete architectuursamenhang is vastgelegd. Geen veronderstelde koppeling met Sociaal Domein vanwege alleen een gedeelde dienstverleningscontext.

## Status en vervolgstap

De bronbestanden bevatten de geaccepteerde kern van het conceptueel ontwerp, voorlopige uitwerkingen en open vragen. Activiteiten 6–8 zijn nog niet uitgevoerd. De compacte 0.45-viewergenerator vraagt vandaag nog structurele bronrollen die VTB niet allemaal levert. De generieke service ondersteunt gedeeltelijke ontwerpen nu via de expliciete Markdown-leesindex. De leesindex structureert de raadpleegbare passages, maar migreert de ontwerpkennis niet naar een tweede gezaghebbende bron. Leg geen lege of verzonnen logische ontwerpresultaten vast om te kunnen genereren.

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

Actualiseer bij inhoudelijke iteratie eerst de Markdown-bronnen en controleer de bronselecties. Commit die bronnen en leesindex, wijs de configuratie naar de nieuwe broncommit, gebruik `--lock`, genereer en publiceer daarna opnieuw. De viewer neemt geen privébronbestanden op. Activiteiten 6–8 blijven nog uit te voeren; dit is geen formele 0.45-migratie of volledige bronvalidatie.
