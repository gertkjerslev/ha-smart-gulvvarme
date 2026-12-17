<img src="custom_components/smart_gulvvarme/brand/icon.png" width="82" alt="">

# Smart Gulvvarme til Home Assistant

[English installation guide](README.en.md)

Uofficiel integration til danske Smart Gulvvarme-anlæg. Følg indeklimaet rum for rum i Home Assistant. Integrationen bruger kun GET-kald og kan ikke ændre varmen. Den kræver internet og en API-nøgle med læseadgang.

## Installation

1. Opret en læsenøgle i Smart Gulvvarme under **Indstillinger → API-nøgler**. Gem den med det samme.
2. Åbn HACS, vælg **⋮ → Custom repositories**, indsæt `https://github.com/gertkjerslev/ha-smart-gulvvarme` og vælg **Integration**. Hent Smart Gulvvarme.
3. Genstart Home Assistant. Vælg **Indstillinger → Enheder og tjenester → Tilføj integration → Smart Gulvvarme**.
4. Indtast nøglen, vælg bygningen, og åbn et rum for at se målingerne. Gentag for andre bygninger.

**Manuel installation** · Hent kildekoden fra [Releases](https://github.com/gertkjerslev/ha-smart-gulvvarme/releases). Kopiér mappen `custom_components/smart_gulvvarme` til `/config/custom_components/smart_gulvvarme`, så manifest.json ligger direkte i den. Fortsæt fra trin 3. Brug Home Assistant 2026.4 eller nyere.

## Hvad får du?

Hvert rum bliver en enhed med otte sensorer. Du vælger selv hvilke kort, der skal på dit dashboard.

| Sensor | Eksempel |
|---|---|
| Temperatur | 21,4 °C |
| Luftfugtighed | 44 % |
| Batteri | 92 % |
| Signalstyrke | −71 dBm |
| Seneste måling | Dato og klokkeslæt |
| Ønsket temperatur | 22 °C |
| Varmestatus | Varmer, Afventer eller Slukket |
| Ventilens åbningsandel | 35 % af tidsvinduet |

Eksemplerne er fiktive. Ventilens åbningsandel angiver tid og kan ikke bruges som en måling i watt.

## Drift og privatliv

Rum hentes cirka hvert minut fra Smart Gulvvarmes server. Gatewaystatus kontrolleres cirka hvert femte minut. Manglende værdier vises som ukendte. Kontrollér seneste måling ved mistanke om gamle data. Ved forbindelsesfejl kan sensorerne blive utilgængelige.

Home Assistant gemmer nøglen i integrationens konfiguration. Beskyt også dine sikkerhedskopier. Del aldrig nøgler, rå API-svar, adresser eller bygnings-id'er i fejlrapporter. Ved afvist nøgle skal du kontrollere læseadgang og vælge den rigtige bygning. Denne version har ingen særskilt funktion til nøgleskift.

[API-vejledning](https://www.smart-gulvvarme.dk/api-docs/api-home-assistant) · [Rapportér fejl](https://github.com/gertkjerslev/ha-smart-gulvvarme/issues) · [MIT-licens](LICENSE)

Projektet vedligeholdes uafhængigt af Smart Gulvvarme ApS.
