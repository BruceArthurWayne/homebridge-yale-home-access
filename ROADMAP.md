# Roadmap

## Phase 0 — Preserve the proof of concept (done)
- Back up the working Homebridge project before edits.
- Keep Apple Home Manage Access wired only to virtual codes.
- Keep the existing installed plugin identifier during this phase.

## Phase 1 — Yale read-only discovery (implemented; live run pending)
- Read Home Assistant lock, door, battery, keypad, and operator entities.
- Read recent state history where Home Assistant exposes it.
- Report operator name and method flags when Yale provides them.
- Mask PIN-like numeric states and omit credential-value fields.
- Do not call Yale credential endpoints or any write API.
- Record which metadata the supported Home Assistant integration does not expose.

## Phase 2 — Offline simulation and data coverage
- Implemented three synthetic doors, 24 read-only sensors, a sample dashboard, and offline prototype checks.
- Added a draft config-entry setup flow and HACS metadata on `phase-2-ui-config-flow`.
- Pending: load in an isolated Home Assistant lab; confirm startup, entity IDs, and dashboard rendering; validate packaging with HACS.
- Guest schedules and keypad outcomes are illustrative only. No enforcement or writes.

### Pending separate live read-only review
- Run the reader against the existing Home Assistant Yale integration.
- Compare entity results with the Yale Home app and the user's existing HA setup.
- Record whether activity identifies keypad, tag/NFC, app/remote, manual, or auto-relock.
- Check history retention and confirm whether denied attempts are available.
- Keep account and activity output local and redact it before sharing.

## Phase 3 — Home Assistant integration design
- Design a separate read-only integration that consumes supported Yale/Home Assistant data.
- Expose lock, door, battery, last operator, last method, and supported event data.
- Keep all credential writes disabled until explicitly approved for a disposable test PIN.

## Phase 4 — Shared access-management model
- Define guest identity, door assignments, schedules, expiry, and audit records.
- Add provider capability checks so unsupported ecosystems are not offered as working features.
- Design revocation, expiry, retries, and failure handling before any write adapters.

## Later phases — Ecosystem adapters
- Apple Home/HomeKit Manage Access and physical Yale keypad, if supported safely.
- Matter Door Lock, Aqara, Google Home/Android, and SmartThings where hardware and APIs permit.
- Yale Dot, ESP32/NFC, Thread, Aliro, or wallet keys only where the specific hardware and standard support them.

No timeline is promised. Real credential creation, modification, deletion, or lock-setting changes remain gated on explicit user approval.
