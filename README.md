# homebridge-yale-home-access

**Development branch** · [View the simulated dashboard and compatibility notes](docs/SIMULATION.md). This is an experimental project, not a release.

Unofficial work toward one access-management layer for Yale Home locks and multiple smart-home ecosystems. This project is not affiliated with, endorsed by, or supported by Yale or ASSA ABLOY.

## Current status

**Proven:** Homebridge 2.5.1 hosts a proof-of-concept accessory built with HAP-NodeJS `AccessCodeManagement`. Apple Home recognises it as a lock and presents Manage Access. Adding a code in Apple Home reaches the plugin. The lock and codes are virtual: no Yale device or credential is changed.

**Experimental simulation:** The `phase-2-ui-config-flow` branch adds a Home Assistant config-entry flow and 24 fixed synthetic sensors, plus a sample dashboard. It has no network client, Yale API calls, lock platform, or credential-write path. It has not yet been loaded or rendered in an isolated Home Assistant lab; see [validation steps](docs/SIMULATION.md).

**Added, not yet run against a live Home Assistant account:** `scripts/yale_readonly.mjs` reads existing Home Assistant entities and recent state history using Home Assistant's REST API. It sends GET requests only. It does not log in to Yale, call Yale credential endpoints, or send lock commands. It masks numeric 4–8 digit states and returns only an allowlist of activity attributes.

The standard Home Assistant Yale integration does not expose a list of access-code metadata or PINs through its entities. The reader reports that limitation and makes no credential API calls. Activity information depends on the Yale integration and the entities/history available in your Home Assistant instance.

The existing Homebridge accessory identifier is still `homebridge-yale-access-test` so this research stage does not rename or disrupt the installed proof of concept. The suggested public project name is `homebridge-yale-home-access`; changing the installed plugin identity is a later migration.

## Read-only discovery

Requirements: Node.js 20 or later and an existing Home Assistant Yale integration. No Yale username, password, OAuth token, or August API key is used.

Provide an existing Home Assistant access token only in the process environment. This script never saves it to a file or prints it. Home Assistant tokens grant account-level API access, so protect the token and do not paste it into chat, documentation, or GitHub.

```sh
export HA_URL='http://homeassistant.local:8123'
read -rsp 'Home Assistant token: ' HA_TOKEN; echo
export HA_TOKEN
npm run yale:readonly
unset HA_TOKEN
```

Optionally set `HA_HISTORY_DAYS` to an integer from 1 to 30 (default 7). Output is JSON to the terminal. Review it locally before saving or sharing; names and activity timestamps are personal information.

The reader discovers lock entities plus related door, keypad, battery, and operator entities by entity ID/name. It reads the latest lock-operator state and, where available, Home Assistant history. The method flags may include keypad, tag, manual, remote, and auto-relock. Yale/Home Assistant may not provide every method or denied-entry events.

## Safety boundaries

- No real Yale PIN, guest, credential, lock, or account setting is created, changed, renamed, or deleted.
- No factory reset, pairing, or re-pairing is performed.
- The Homebridge proof of concept remains virtual-only.
- `august-yale` is not used for authentication. Current Yale Home authentication has changed; see [Yale API research](docs/YALE_API_RESEARCH.md).
- Do not put `config.json`, tokens, passwords, PINs, HomeKit setup codes, account data, Homebridge storage, or backups in Git.

## Planned architecture

See [Architecture](docs/ARCHITECTURE.md) and [Roadmap](ROADMAP.md). The long-term direction is one access-management model with separate, capability-aware adapters for Yale Home, Home Assistant, Apple Home/HomeKit, Matter, Aqara, Google, and SmartThings. Those adapters are plans, not current capabilities.

A normal Google Wallet pass is not an NFC door key. Yale Dot is not Apple Home Key. Software cannot add Thread or Aliro hardware support to a lock that lacks the required radio and certified hardware.

## Development

The Homebridge POC, read-only discovery script, and synthetic Home Assistant demo remain separate. The demo is not yet runtime-validated in Home Assistant or validated by HACS. Credential writes are outside this phase and require explicit approval and a disposable test PIN before implementation or use.

## License

MIT. See [LICENSE](LICENSE).
