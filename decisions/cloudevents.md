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
- `seq` is kept within the signed 32-bit range (`0` to `2147483647`)
  that CloudEvents' core type system defines for its `Integer` type,
  rather than deviating from it to get an unbounded counter. This keeps
  `seq` a conformant CloudEvents `Integer` and representable by
  CloudEvents SDKs that model it as a signed 32-bit integer (e.g. Go's
  `sdk-go`). At a sustained rate of 1 event/s this bound is reached
  after ~68 years, and after ~13.6 years at 5 events/s — both far
  beyond realistic Pollen hardware service life; `pollen-protocol`
  documents this as a known v0.1 limitation rather than specifying a
  wraparound/reset mechanism now.
- Unrecognized CloudEvents extension attributes (i.e. not one of
  `pollenversion`/`seq`/`timesynced`) are accepted by `pollen-protocol`
  as long as their name follows CloudEvents' own naming convention
  (lower-case ASCII letters and digits only), with no length limit
  enforced — CloudEvents only recommends ("SHOULD NOT exceed") staying
  under 20 characters, it does not require it, so `pollen-protocol`
  does not enforce that recommendation on extensions it does not
  define. The 20-character cap is applied only to extensions Pollen
  itself defines, as a stricter, self-imposed policy.
- License: Apache-2.0, tier `allowed`, kind `reference` — no CloudEvents
  code is copied; only the envelope design is reused.

## Affected repositories

- pollen-protocol

## Notes

Revisit this decision if/when the CloudEvents MQTT binding leaves WIP
status — at that point pollen-protocol should re-evaluate whether to
declare conformance to it instead of only taking it as a reference.

**2026-10-17**: during implementation of `pollen-protocol` v0.1.0 (step
1, the envelope), two follow-up decisions were made and are recorded in
the Justification section above: keeping `seq` within CloudEvents'
32-bit `Integer` bound instead of deviating from it, and accepting
unrecognized extensions by valid name without a length limit. See
`pollen-protocol` `SPEC.md` §4.2–4.3 and the `v0.1.0` tag/release for
the full normative text.
