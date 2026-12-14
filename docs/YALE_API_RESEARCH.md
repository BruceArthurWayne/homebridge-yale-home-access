# Yale API and authentication research

Checked 14 December 2026. This project does not authenticate to Yale during this phase.

## Findings

- The current Home Assistant Yale Home integration uses the same sign-in credentials as the Yale Home app and handles the vendor authentication flow inside Home Assistant. Its supported entities include lock state, battery, door state where supported, and a lock-operation sensor.
- Home Assistant's current Yale operator sensor uses the activity's operator name and exposes flags for remote, keypad, manual, tag, and auto-relock. The method is inferred by Home Assistant from those flags; if Yale does not supply a flag, the exact method is not established.
- The current `Yale-Libs/yalexs` project says the old public embedded API key is no longer accepted for either backend. Its `Brand.YALE_HOME` configuration was removed after its key stopped working; Yale Home accounts use `Brand.YALE_GLOBAL` and OAuth via Home Assistant. The library is unofficial and its example still requires a working vendor-issued key.
- The installed JavaScript `august-yale` package uses an older August-style authentication path. It is not used by this reader and is not treated as a valid way to authenticate current Yale Home accounts.
- The supported Home Assistant entity interface does not expose a list of Yale access codes or PIN values. This stage therefore reads no credential catalogue. Whether other supported Yale account APIs expose safe credential metadata requires separate current research and must not be probed with write-capable calls.

## Project decision

Use the user's already-configured Home Assistant Yale integration as the source for the first read-only discovery stage. Query Home Assistant's REST state and history endpoints with GET only. Do not create another Yale login session, reuse old August authentication, or modify the user's existing Yale/Home Assistant integration.

## Sources

- Home Assistant Yale Home integration documentation: <https://www.home-assistant.io/integrations/yale/>
- Home Assistant Yale sensor implementation: <https://github.com/home-assistant/core/blob/dev/homeassistant/components/yale/sensor.py>
- Home Assistant Yale integration source: <https://github.com/home-assistant/core/tree/dev/homeassistant/components/yale>
- Yale-Libs/yalexs current README and API status: <https://github.com/Yale-Libs/yalexs>
- Yale Home integration migration support page: <https://www.yalehome.com/it/en/support/product-support/apps-integrations/yale-access-app/yale-access-to-yale-home/yale-access-to-yale-home-integrations-support>

These sources describe the current public integration surface; they do not establish that every Yale device, account region, or lock exposes every activity field.
