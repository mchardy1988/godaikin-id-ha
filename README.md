# GO DAIKIN Indonesia - Home Assistant Integration

A native Home Assistant integration for **GO DAIKIN** air conditioners in **Indonesia** (`activeRegion: ID`).  
This is a fork of [doubleukay/godaikin-ha](https://github.com/doubleukay/godaikin-ha) (originally built for Malaysia) adapted to the Indonesian GO DAIKIN cloud endpoints (`universallogin`, `gethomepage`, and `gethomepageshadowstate`).

NOTE: This is an unofficial integration and is not affiliated with Daikin.

## Features
- Auto-discover air conditioners in GO DAIKIN (Indonesia)
- Cool/Dry/Fan modes
- Temperature sensor and setting
- Fan speeds
- Eco/Breeze/Powerful/Sleep preset modes
- Vertical and Horizontal fan swings
- Power and Energy sensors
- Status LED control
- Simulated mold-proof

## Installation

### Home Assistant Marketplace (Recommended, HA 2026.11+)
1. Open **Settings → Marketplace** in Home Assistant
2. Click **Add from link** in the top-right corner
3. Paste `https://github.com/mchardy1988/godaikin-id-ha` and install
4. Restart Home Assistant

### HACS (HA 2026.10 and older)
1. [[https://my.home-assistant.io/badges/hacs_repository.svg]](https://my.home-assistant.io/redirect/hacs_repository/?owner=mchardy1988&repository=godaikin-id-ha)
2. Or add `https://github.com/mchardy1988/godaikin-id-ha` as a custom repository (Category: *Integration*)

### Manual Installation
1. Copy the `custom_components/godaikin` directory to your Home Assistant's `custom_components` directory
2. Restart Home Assistant

## Configuration
1. Go to **Settings → Devices & services**
2. Click **+ Add integration**
3. Search for **GO DAIKIN**
4. Enter your GO DAIKIN username (email) and password
5. Click **Submit**

Your air conditioners will be automatically discovered and added as devices.

## Entities

For each air conditioner, the following entities will be created:

### Climate Entity
- **Control**: HVAC mode (Off, Cool, Dry, Fan Only)
- **Temperature**: Set and view current/target temperatures
- **Fan Mode**: Auto, Low, Medium, High
- **Swing Mode**: Off, Auto, Step 1-5 (vertical and horizontal)
- **Preset Modes**: None, Boost, Comfort, Eco, Sleep (availability depends on unit capabilities)

### Sensors
- **Power**: Current power consumption (W)
- **Indoor Temperature**: Indoor room temperature (°C)
- **Outdoor Temperature**: Outdoor air temperature (°C)
- **Energy**: Total energy consumption (kWh). This counter resets every time HA restarts.
- **Mold-proof remaining**: Remaining time in mold-proof mode

#### Diagnostics (disabled by default)
These expose raw unit readings and are disabled by default; enable them from the device page if needed.
- **Sensors**: Compressor Frequency (Hz), Discharge Temperature, Outdoor Coil Temperature, Indoor Coil Temperature, Expansion Valve Position, DC Bus Voltage, Error Code, Indoor/Outdoor Fan Speed (rpm), Indoor Humidity
- **Binary sensors**: Compressor Running, Error
- **Raw values**: Outdoor Current, Human Detection, Cmode, Cmode C, CpRT, AutoM, Faht, Coil Clean. Entities marked "(raw)" have an unconfirmed meaning and are shown as unprocessed integers.

### Configuration
- **Mold-proof**: After the aircond is turned off, run it on fan mode for an hour to reduce mold and bacteria buildup. This is simulated and does not use Daikin's built-in mold-proof mode.
- **Status LED**: Control the air conditioner's status LED light (if supported)

## Troubleshooting

### Authentication Failed
- Verify your GO DAIKIN username (email) and password are correct
- Ensure your GO DAIKIN account is registered under region **Indonesia** and has active subscriptions

### No Air Conditioners Found
- Check that your air conditioners are properly registered in the GO DAIKIN app
- Ensure your GO DAIKIN subscription is active

### Entities Not Updating
- Check the integration logs in **Settings → System → Logs**
- Verify your internet connection

## Development

This integration uses the Indonesian GO DAIKIN cloud API to control Daikin air conditioners. It authenticates via the `universallogin` endpoint (using the returned `AccessToken` and `userID`), reads devices/states from `gethomepage` and `gethomepageshadowstate`, and sends commands via `publishdevicestate`.

## Credits & Upstream

Based on [doubleukay/godaikin-ha](https://github.com/doubleukay/godaikin-ha) by Woon Wai Keen.

## Support

For issues and feature requests related to the Indonesia fork, please use the [GitHub issue tracker](https://github.com/mchardy1988/godaikin-id-ha/issues).

## License

Copyright 2025-2026 Woon Wai Keen  
Indonesia fork modifications copyright 2026 mchardy1988

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
