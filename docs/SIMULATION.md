# Yale Access Lab

**Simulation only** · Fixed example at 11:00. This table previews the three dashboard cards. No credentials are stored.

| Door | Lock / door | Battery | Guest / sample schedule | Keypad | Last attempt |
|---|---|---|---|---|---|
| Front | Unlocked / open | 84% | Demo visitor · active until 12:00 | Online | Keypad granted |
| Rear | Locked / closed | 12% | Unknown · expired window | Online | Keypad denied |
| Spare | Unknown | Unknown | Unknown | Unknown | Unknown |

The schedule and attempt are separate examples. A denial does not establish who tried to enter or why. Unknown data never implies a secured door. No timers, guest editing, keypad programming, or live updates are included.

## Offline checks

Run `python tests/test_demo.py -v` with Python 3.10+ from the repository root. The tests substitute a minimal sensor interface and verify the example data and dashboard references. They cannot establish Home Assistant compatibility or rendering.

## Optional isolated lab setup

Use a disposable Home Assistant instance with no devices or bridges. Copy [the component](../custom_components/yale_access_demo) into its config directory under custom_components/yale_access_demo. Add this entry under the lab's sensor list, avoiding duplicate keys.

```yaml
sensor:
  - platform: yale_access_demo
```

Check configuration and restart only the lab. Confirm 24 sensor.yale_demo_* entities. In a new empty dashboard's raw configuration editor paste [the dashboard](../dashboards/simulation.yaml) (JSON syntax is valid YAML). Check entity IDs if the registry already contains similar names. Remove the lab dashboard, platform entry and component to retire the simulation. This is an experimental YAML platform, pending runtime and HACS validation.

## Compatibility research

| Platform | Evidence and open question |
|---|---|
| Apple Home | The existing virtual Homebridge accessory received Manage Access updates. [HomeKit Bridge](https://www.home-assistant.io/integrations/homekit/) supports locks. Native guest management through that bridge remains unverified. |
| Matter | [HA Matter](https://www.home-assistant.io/integrations/matter/) does not export existing HA devices as a Matter bridge. Check actual hardware and optional Door Lock features separately. |
| Aqara | [M3](https://partnerships.aqara.com/products/hub-m3) can import third-party Matter devices. Confirm exact lock and credential support before assuming compatibility. |
| Google Home | [Google device support](https://developers.home.google.com/matter/supported-devices) describes restrictions on remote unlocking and events. Guest synchronization is unproven. |
| SmartThings | [Home API](https://developer.smartthings.com/docs/home-api/home-api-reference) defines LockCodes. Availability depends on the device exposing that capability. |

No adapter is connected. The Homebridge proof of concept has an installation-specific HAP path and accepts 4–8 digits. Preserve its identity. Future six-digit entry excludes the keypad submit key. The separate discovery script can report personal history and operator names. Keep its output private. The simulator never imports either script.
