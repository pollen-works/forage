# Decision: CloudEvents

- **Date**: 2026-10-15
- **Upstream**: CloudEvents
- **Version reviewed**: v1.0.2
- **Decided by**: Gabriel Henrique da Silva

## What changed

Initial review. CloudEvents defines a vendor-neutral envelope for
describing event data (required/optional context attributes, encoding
rules, and protocol bindings including one for MQTT).

## Decision

adopt

## Justification

- Adopted as the base of the `pollen-protocol` v0.1 event envelope:
  Pollen reuses CloudEvents' context attributes and envelope structure
  instead of inventing a bespoke one.
- The CloudEvents MQTT protocol binding is used only as a reference. It
  is Work In Progress (WIP) in the upstream spec, so pollen-protocol does
  NOT declare conformance to it — only the envelope/attribute model is
  adopted, not a conformance claim to the binding.
- Pollen defines its own extension attribute `seq` (a monotonically
  increasing integer that never resets) instead of using CloudEvents'
  own `sequence` extension. CloudEvents' `sequence` extension is a
  string intended to be compared lexicographically, which does not give
  gateways and collectors a cheap, unambiguous "did I miss a message"
  check the way a plain increasing integer does. `seq` is simpler to
  reason about across restarts of a collector (as long as it never
  resets) and avoids relying on lexicographic string ordering rules.
- License: Apache-2.0, tier `allowed`, kind `reference` — no CloudEvents
  code is copied; only the envelope design is reused.

## Affected repositories

- pollen-protocol

## Notes

Revisit this decision if/when the CloudEvents MQTT binding leaves WIP
status — at that point pollen-protocol should re-evaluate whether to
declare conformance to it instead of only taking it as a reference.
