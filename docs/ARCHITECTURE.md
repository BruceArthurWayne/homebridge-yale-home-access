# Architecture

## Current boundaries

```text
Apple Home Manage Access
        | HomeKit AccessCodeManagement events
        v
Homebridge proof of concept (virtual codes and virtual lock only)

Existing Yale Home integration in Home Assistant
        | Home Assistant REST API, GET only
        v
Read-only discovery script -> local JSON output
```

These are separate paths today. HomeKit code changes do not reach Yale. The reader does not change Homebridge or Home Assistant configuration and does not connect directly to Yale.

## Current data path

The reader uses an existing Home Assistant token supplied through `HA_TOKEN` and the configured `HA_URL`. It requests `/api/states` and, when lock/operator entities exist, `/api/history/period`. It has no HTTP methods other than GET. Output contains discovered lock-related entity states, a small allowlist of activity attributes, and recent state transitions. Numeric 4–8 digit states are masked. PIN-like entity IDs and arbitrary entity attributes are excluded.

The current Home Assistant Yale integration can expose a lock-operation sensor whose state is the operator name, with flags for remote, keypad, manual, tag, and auto-relock. Availability and meaning depend on the lock, keypad, Yale account, Home Assistant version, and retained history. Standard Yale entities do not provide a credential/PIN catalogue.

## Target architecture

```text
Guest / policy / schedule
          |
          v
Central access-management model
   |       |       |       |
   v       v       v       v
 Yale   HomeKit  Matter  Other adapters
   |
Physical Yale lock (only through supported vendor APIs)
```

The central model should store guest identity, resource assignment, validity window, recurrence, provider credential reference, revocation state, and audit status. Each adapter must declare its capabilities and report operations that are unsupported or uncertain. The model must not pretend that one ecosystem's credential is portable to another.

## Future Home Assistant integration

A HACS integration should first expose read-only entities and events based on supported APIs. It should not duplicate or reconfigure the user's existing Yale Home or Yale Bluetooth integrations. Credential management is a separate phase requiring a documented supported write API, explicit approval, a disposable test credential, and rollback/revocation behavior.

## Privacy and failure handling

Keep authentication material out of source files, logs, examples, and Git. Keep names and activity history local by default. Treat cloud and device data as incomplete: distinguish unavailable from locked, unknown method from keypad, and missing history from no activity. Never infer a named operator or entry method when Yale did not provide one.

## Future ecosystems

Matter, Aqara, Google Home/Android, SmartThings, Yale Dot, ESP32/NFC, Thread, and Aliro are future adapters or experiments only. Support depends on the exact lock hardware, relevant standards, vendor APIs, and certified radio capability. A software bridge cannot add missing physical Thread/Aliro capability. Google Wallet passes are not automatically door keys, and Yale Dot is not Apple Home Key.
