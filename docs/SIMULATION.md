# Yale Access Lab

**Simulation only** · Fixed examples for three doors and 24 read-only sensors. No credentials are stored; the integration does not connect to Yale, a bridge, or a lock.

| Door | Lock / door | Battery | Guest / sample schedule | Keypad | Last attempt |
|---|---|---|---|---|---|
| Front | Unlocked / open | 84% | Demo visitor · active until 12:00 | Online | Keypad granted |
| Rear | Locked / closed | 12% | Unknown · expired window | Online | Keypad denied |
| Spare | Unknown | Unknown | Unknown | Unknown | Unknown |

Schedules and attempts are separate examples. A denial does not establish who tried to enter or why. Unknown data never implies a secured door. No timers, guest editing, keypad programming, live updates, or lock controls are included.

## Add the demo to an isolated Home Assistant lab

Use a disposable Home Assistant instance with no devices or bridges.

1. Copy [the component](../custom_components/yale_access_demo) into the lab's `custom_components/yale_access_demo` folder.
2. Restart the lab Home Assistant instance.
3. In **Settings → Devices & services**, choose **Add integration**, then select **Yale Access Demo**.
4. Confirm that 24 `sensor.yale_demo_*` entities appear.
5. In a new empty dashboard, open the raw configuration editor and paste [the dashboard](../dashboards/simulation.yaml). JSON syntax is valid YAML.
6. Check entity IDs if the lab already has matching names.

Remove the demo integration, dashboard, and component to retire the simulation. Do not install this branch in the live Home Assistant instance.

## Validation status

The UI setup flow and HACS metadata are drafted on the development branch. Runtime loading, entity IDs, dashboard rendering, and HACS validation still need an isolated Home Assistant lab. Offline checks from the earlier YAML prototype do not prove runtime compatibility for this config-entry version.

## Compatibility research

| Platform | Evidence and open question |
|---|---|
| Apple Home | The existing virtual Homebridge accessory received Manage Access updates. [HomeKit Bridge](https://www.home-assistant.io/integrations/homekit/) supports locks. Native guest management through that bridge remains unverified. |
| Matter | [HA Matter](https://www.home-assistant.io/integrations/matter/) does not export existing HA devices as a Matter bridge. Check actual hardware and optional Door Lock features separately. |
| Aqara | [M3](https://partnerships.aqara.com/products/hub-m3) can import third-party Matter devices. Confirm exact lock and credential support before assuming compatibility. |
| Google Home | [Google device support](https://developers.home.google.com/matter/supported-devices) describes restrictions on remote unlocking and events. Guest synchronization is unproven. |
| SmartThings | [Home API](https://developer.smartthings.com/docs/home-api/home-api-reference) defines LockCodes. Availability depends on the device exposing that capability. |

No adapter is connected. The Homebridge proof of concept has an installation-specific HAP path and accepts 4–8 digits. Preserve its identity. Future six-digit entry excludes the keypad submit key. The separate discovery script can report personal history and operator names. Keep its output private. The simulator never imports either script.
