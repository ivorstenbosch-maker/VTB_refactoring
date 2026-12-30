# Bronnenregister — Proof of concept VTB

**Status:** voorlopige registratie van door de gebruiker aangedragen bronnen; geen inhoudelijke acceptatie of volledige bronreview. **Bijgewerkt:** 30 december 2026 (gerichte B03-actualiteitsvergelijking).

| ID | Bron | Versie/datum of peildatum | Rol en status in de proef |
| --- | --- | --- | --- |
| B01 | Enterprise Architectuur Common Ground & Platform Dienstverlening (door gebruiker aangeleverde `Enterprisearchitectuur-GPT.md`) | v2.0, oktober 2026, definitief volgens de bron | Richtinggevend architectuurkader; integraal bronbestand in gesprek aangeleverd; niet gekopieerd. |
| B02 | [Open VTB — Maykin Media](https://github.com/maykinmedia/open-vtb) | Repository noemt release 0.2.0 d.d. 6 oktober 2026; onderzochte commit `2aca532aaae817e60391a7c8129c63bc05e4c1c1` | Bestaande implementatie en API-specificaties; **bron van feitelijk ontwerp**, geen bewijs voor gewenste semantiek of acceptatie. |
| B03 | [VNG MijnTaken ReSpec](https://vng-realisatie.github.io/MijnTaken-Respec/) | Informatiemodel 0.7.0 d.d. 8 december 2026; onderzochte Git-blob `10c53f52ce0548eb7d13b0dbe428d3940fed923f`; op 30-12-2026 opnieuw gelezen via [commit d2235e85](https://github.com/VNG-Realisatie/MijnTaken-Respec/blob/d2235e852a8286af0ef681745abb5c1bda3ec09c/SIM-MijnTaken.respec.html) | Model voor MijnTaken-ontsluiting; reikwijdte en status onderscheiden van VTB-registratiemodel. |
| B04 | [VNG MijnBerichten ReSpec](https://vng-realisatie.github.io/MijnBerichten-Respec/) | Onderzochte Git-blob `4c9a9ec6c54d3ffca0ef77fe03b5c9e350645b20`; versie niet vastgesteld | Door gebruiker aangewezen bron voor MijnBerichten; inhoud via onderliggende Git-bron beoordeeld; versie en publicatiestatus nog controleren. |
| B05 | Eindrapport OWC ‘Beproeving Klanten, Taken en Berichten standaarden’ (aangeleverde PDF) | v1.0, 21 juli 2026, definitief; onderzochte OpenVTB-peildatum begin april 2026 | Kritisch extern onderzoeksrapport met twee eigen toetsingskaders, codebeoordeling en fieldlab; bevindingen onderscheiden van gevalideerde behoeften. Rapport vermeldt uitdrukkelijk dat het geen OWC-standaard en geen juridisch advies is. |
| B06 | ‘11. Toegepaste patronen’ (aangeleverde tekstbijlage) | Datum/versie niet vastgesteld | Platformpatronen voor notificaties, verzoeken, taken, berichten en hun serviceverdeling; herkomst hoofdstuk platformarchitectuur; exacte documentversie nog controleren. |
| B07 | ‘Taken - Wettelijke grondslag en informatiemodellering’ (aangeleverde MD) | Voortschrijdend onderzoek, bevat aanvullingen ‘11-12’; formele versie/status onbekend | Analyse, ontwerpvoorstellen en open vragen over grondslag, taak/bericht, rechtsgevolg, notificatie, audittrail en status; **niet als juridisch gevalideerd of geaccepteerd ontwerp behandelen**. |
| B08 | Bedrijfsobjecten-definities-MijnServices-CONCEPT.docx (aangeleverd) | Concept | Aangewezen definitiesbron; afwijkingen AV-01 en AV-02. Origineel niet gekopieerd. |

VTB-onderzoek, modellering en API zijn input voor MijnServices; ReSpec is ontwerpkennis, niet bindend doelontwerp.

## Belangrijke bronverschillen en eerste onderzoekspunten

- **Geen veronderstelde ontwerpgeschiedenis:** er is geen bewijs dat de AGM-architectuurfunnel eerder volledig is doorlopen. Verwar code, API en modeldocumentatie niet met gevalideerde behoeften of vastgestelde conceptuele architectuur.
- **Tijd en versie:** OWC beoordeelt een OpenVTB-toestand van begin april 2026; de genoemde OpenVTB-release 0.2.0 dateert van oktober 2026. Een negatieve OWC-bevinding kan dus niet zonder herverificatie op de latere software worden geprojecteerd.
- **Reikwijdte:** OWC concentreert zich op de *gemeentelijke externe taak*, terwijl VTB de combinatie van Verzoeken, Taken en Berichten betreft; de VNG ReSpec-publicaties richten zich op MijnOmgeving-ontsluiting. Behoeften en normen kunnen daarom verschillen.
- **Juridische nuances:** het voortschrijdende onderzoek maakt onderscheid tussen verwerkingsgrondslag, rechtsgevolg en een verzoek om een handeling. Neem noch OWC-eisen noch nadere onderzoeksconclusies automatisch als juridisch bindend aan.
- **Potentiële spanning:** de aangeleverde patronen beschrijven onafhankelijke taken en berichten; het voortschrijdend onderzoek doet voorstellen over samenhang, volgorde en notificeren. Beoordeel dit op behoefte- en conceptueel niveau voordat eigenschappen/kardinaliteiten worden gekozen.
- **Nog benodigde primaire onderbouwing:** oorspronkelijke tekst van het architectuurbesluit ‘één VTB-registratie’, eventuele bestaande informatiemodelbron, opdracht/spec aan Maykin en concrete praktijkervaringen. Het ontbreken hiervan blokkeert geen gerichte activiteit-1-beoordeling, maar verhindert acceptatie van sommige architectuurclaims.

## Aanpak bronopname

Bewaar bronidentiteit en oorspronkelijke datum/versie. Houd bronuitspraak, interpretatie, voorlopige hypothese en geaccepteerd ontwerpbesluit afzonderlijk herkenbaar. Voeg originele bestanden alleen toe wanneer herkomst, rechten en nut daarvan duidelijk zijn; externe URL's en bestandsverwijzingen volstaan voor deze eerste registratie.
