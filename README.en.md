# Smart Gulvvarme for Home Assistant

[Dansk](README.md)

Unofficial read-only integration for Smart Gulvvarme. Requires Home Assistant 2026.4 or newer, internet access and a read-only API key. The integration uses GET requests only. It cannot change heating settings.

## Installation

1. Create a read-only API key in the Smart Gulvvarme app under Settings → API keys. Save it immediately.
2. In HACS select **⋮ → Custom repositories**. Add `https://github.com/gertkjerslev/ha-smart-gulvvarme` as **Integration** and download Smart Gulvvarme.
3. Restart Home Assistant. Go to **Settings → Devices & services → Add integration → Smart Gulvvarme**.
4. Enter the key and select a building. Repeat for additional buildings.

For manual installation, download the source archive from [Releases](https://github.com/gertkjerslev/ha-smart-gulvvarme/releases). Copy the smart_gulvvarme folder from custom_components into /config/custom_components/ and continue with step 3.

## Sensors and privacy

Each room provides temperature, relative humidity, battery, signal strength, last reading, target temperature, heating status and valve duty cycle. A 35% duty cycle means the valve is open for 35% of the interval. Room data refreshes every minute and gateway status every five minutes. Check the last reading for stale data. Missing measurements appear as unknown. Room sensor labels and heating states are in Danish. Setup is available in Danish and English. Dashboard cards are configured separately.

Keep the API key and Home Assistant backups private. If access fails, verify the key permissions and building selection. Remove identifying details, keys and API responses before [reporting issues](https://github.com/gertkjerslev/ha-smart-gulvvarme/issues).

Independent community project. [API documentation](https://www.smart-gulvvarme.dk/api-docs/api-home-assistant) · [MIT license](LICENSE)
