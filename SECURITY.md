# Security policy

This is experimental software for smart-lock research. Do not use it as the sole protection for a door or as a production access-control system. The current Homebridge accessory is virtual-only.

## Current safe-use limits

- The read-only reader sends GET requests to Home Assistant only. It has no Yale credential-write implementation.
- Do not provide Yale passwords, OAuth tokens, PINs, HomeKit setup codes, or Homebridge `config.json` in issues, logs, screenshots, or pull requests.
- Home Assistant access tokens grant broad API access. Supply one only through a protected local process environment, and unset it when finished. Do not commit `.env` or token files.
- Review local JSON output before sharing because it can include user names, entity names, and activity times.
- PIN-like numeric states are masked by default, and code/PIN-like entity IDs are omitted.

## Reporting a vulnerability

Once a public repository is created, use GitHub's private vulnerability reporting or contact the maintainer privately. Do not open a public issue containing an exploitable detail.

## Scope

No real Yale credential writes, lock-setting changes, resets, or re-pairing are part of the current implementation. Any future credential-write work requires explicit owner approval and a disposable test credential.
