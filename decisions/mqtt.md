# Decision: MQTT (OASIS Standard)

- **Date**: 2026-10-21
- **Upstream**: MQTT (OASIS Standard), versions 3.1.1 and 5.0
- **Version reviewed**: Version 3.1.1 (OASIS Standard, 29 October 2014)
  and Version 5.0 (OASIS Standard, 07 March 2019)
- **Decided by**: Gabriel Henrique da Silva (2026-10-21) — the
  `LicenseRef-OASIS-MQTT`/`allowed` classification and the kind/targets
  below are approved.

## What changed

Initial review of the OASIS MQTT specification (both versions still
relevant: 3.1.1 is still widely deployed on existing brokers/devices,
5.0 is the current standard) as the transport basis for `protocol` step
3. The specification's own copyright/license notice was read directly
from both version's published text — not assumed from a GitHub
repository, package metadata, or a license detector, since OASIS
specifications are not software repositories.

## Decision

adopt as `kind: reference`, `targets: [protocol]`. `tier` is `allowed`,
under the new `LicenseRef-OASIS-MQTT` entry added to
`LICENSE_POLICY.md` §4.2 and to the validator's `DOC_LICENSE_TIERS`
(see Facts §1 for the analysis this classification rests on — notably,
the grant is explicitly **perpetual and irrevocable**, a materially
different, less restrictive term than MTConnect's revocable grant that
justified `careful` there). `clean_room` is `not_required`: no
specification text is copied or adapted; only the mechanisms in
Facts §3 are studied, to be described in `protocol`'s own words.
`status` is `approved` (Gabriel Henrique da Silva, 2026-10-21).

## Justification

- The specification's permission-to-copy/distribute notice (Facts §1)
  is broader than a typical "read-only" document license: it allows
  copying, furnishing to others, and derivative works that comment on,
  explain, or **assist in implementing** the spec, "without restriction
  of any kind" (subject to keeping the notice intact and not modifying
  the document itself). This is exactly the `kind: reference` use
  Pollen is making of it.
- The grant is **perpetual and will not be revoked** by OASIS — unlike
  MTConnect's revocable grant (`decisions/mtconnect.md` Facts §1), which
  is the main reason this record proposes `allowed` rather than
  `careful` once a human reviewer adds the `LicenseRef-` entry.
- The MQTT Technical Committee operates under OASIS's **Non-Assertion
  Mode** IPR policy (Facts §2): participants who contributed to the
  spec have committed not to assert certain patent claims against
  implementers. This reduces, but — per OASIS's own disclaimers — does
  not eliminate, patent risk from parties outside the TC. **This
  residual third-party patent risk is consciously accepted, not
  overlooked**: MQTT is one of the most widely implemented IoT
  protocols in the world (dozens of independent broker and client
  implementations, including this very decision's own choice of
  Eclipse Mosquitto as a broker — `decisions/mosquitto.md`), under the
  same Non-Assertion Mode terms every other implementer relies on. Pollen
  accepts the same level of risk the rest of the MQTT ecosystem already
  operates under, rather than treating "not legally zero-risk" as a
  reason to avoid implementing a de facto industry standard.
- No specification text, diagrams, or tables are copied into Pollen
  repositories by this decision; only the protocol mechanisms are
  studied and will be described in `protocol`'s own words (Facts §3).

## Affected repositories

- protocol

## Clean room

See `LICENSE_POLICY.md` §8.

- **Applicable**: no — `tier: allowed` (approved above) gives Pollen an
  actual license to copy or adapt if it ever wanted to; this review
  only studies mechanisms for a reference-only use, so no separation of
  study/implementation is required. Recorded even though not required,
  for continuity with the MTConnect/UMH decision records.
- **Upstream consulted**: MQTT Version 3.1.1 and Version 5.0 (OASIS
  Standard specification documents)
- **Idea, in our own words**: the specific protocol mechanisms Pollen
  intends to reuse as the transport basis for `protocol` step 3 — QoS
  levels, retained messages, Last Will and Testament, sessions, and
  session expiry — described in Facts §3 below in prose, with no
  specification text, packet diagrams, or tables copied in.
- **Date**: 2026-10-21
- **Who studied**: Claude (AI assistant), this session, on behalf of
  Gabriel Henrique da Silva
- **Who implemented**: not applicable — no `protocol` code was touched
  or even opened in this task
- **Process followed**: not applicable — clean room is not required
  here. **Requirement for whoever implements `protocol` step 3's
  transport layer**: `protocol`'s own `SPEC.md` MUST describe the MQTT
  mechanisms being reused (QoS, retained messages, LWT, sessions,
  session expiry) in `protocol`'s own words, citing the specific MQTT
  section numbers being adapted (e.g. "§3.3.1.3 (QoS)" style references
  are fine) — it MUST NOT copy specification text, packet diagrams, or
  tables verbatim into `SPEC.md`, consistent with `kind: reference`
  (§2) and with how this decision record itself cites sections rather
  than reproducing them (Facts §1, §3).

## Facts documented (with sources)

### 1. License of the specification text

Both versions carry the identical OASIS Notices section (word-for-word
compared; only the copyright year differs), read directly from the
published HTML:

> "Copyright © OASIS Open 2014. All Rights Reserved." (3.1.1) /
> "Copyright © OASIS Open 2019. All Rights Reserved." (5.0)
>
> "This document and translations of it may be copied and furnished to
> others, and derivative works that comment on or otherwise explain it
> or assist in its implementation may be prepared, copied, published,
> and distributed, in whole or in part, without restriction of any
> kind, provided that the above copyright notice and this section are
> included on all such copies and derivative works. However, this
> document itself may not be modified in any way, including by removing
> the copyright notice or references to OASIS, except as needed for the
> purpose of developing any document or deliverable produced by an
> OASIS Technical Committee [...] or as required to translate it into
> languages other than English. **The limited permissions granted above
> are perpetual and will not be revoked by OASIS or its successors or
> assigns.**"

Sources (fetched and read directly):
<https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html>
<https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html>

What this permits/forbids, read plainly:
- Permits: copying, distributing, and preparing derivative works that
  comment on, explain, or **assist in implementing** the specification,
  without restriction of any kind, as long as the copyright notice and
  this Notices section travel with every copy.
- Forbids: modifying the document itself (removing the copyright notice
  or OASIS references), except inside an OASIS Technical Committee's own
  process, or for translation.
- Perpetual, non-revocable — explicitly stated, unlike MTConnect's grant
  (`decisions/mtconnect.md` Facts §1), which is revocable. This is the
  single biggest difference between the two specifications' terms.
- Not CC-licensed, not public domain, not a cataloged software license —
  a custom OASIS document notice, hence identified with the SPDX
  `LicenseRef-` convention and added as its own explicit entry
  (`LicenseRef-OASIS-MQTT`) to `LICENSE_POLICY.md` §4.2, rather than
  shoehorned into an existing CC-license row.
- This notice governs the specification **document**; it says nothing
  about patent rights by itself — those are covered separately by the
  OASIS IPR Policy and the specific TC's declared IPR Mode (Facts §2).

### 2. Patent / IPR policy

The MQTT Technical Committee's declared IPR Mode, per OASIS's own TC
page, is **Non-Assertion Mode**: "All participants in this TC have
agreed to the terms of the Non-Assertion Mode of the OASIS IPR Policy."
<https://www.oasis-open.org/committees/mqtt/ipr.php>

The specification's own Notices section additionally asks any party
believing it holds patent claims that would necessarily be infringed by
implementations to notify the OASIS TC Administrator and indicate
willingness to license under the TC's IPR Mode, but **disclaims taking
any position on the validity or scope of such claims** — i.e. Non-
Assertion Mode reduces risk from the TC's own participants, but OASIS
does not warrant the specification is free of third-party patent claims
generally. This is a standard-setting-body disclaimer, not specific to
MQTT.

### 3. Mechanisms Pollen intends to reuse for protocol step 3

Studied for `protocol` step 3 (the transport layer), to be described in
`protocol`'s own words, not copied from the spec text:

- **QoS (Quality of Service) levels** — the three delivery guarantees
  (at most once, at least once, exactly once) that let `protocol` choose
  a per-message-type delivery guarantee instead of inventing its own.
- **Retained messages** — a broker feature that lets a new subscriber
  immediately receive the last known value of a topic without waiting
  for the next publish, relevant to `protocol`'s device/collector
  "last known state" use case.
- **Last Will and Testament (LWT)** — a message the broker publishes on
  a client's behalf if that client disconnects uncleanly, relevant to
  `protocol`'s collector online/offline status design (already
  referenced as a candidate mechanism in `decisions/mtconnect.md`'s
  step-2 design notes).
- **Sessions** — the broker-side state (subscriptions, undelivered QoS
  1/2 messages) associated with a client identifier across connections.
- **Session expiry** (MQTT 5.0) — an explicit, negotiated lifetime for
  session state after a client disconnects, letting `protocol` reason
  about how long a disconnected collector's session survives before the
  broker discards it; 3.1.1 has a cruder clean/persistent session
  distinction without this finer control.

## Notes

No specification text, packet diagrams, or tables from the MQTT
standard are reproduced in this file beyond the Notices-section
paragraph directly quoted in Facts §1, quoted for the same reason a
license's own text is normally quoted verbatim in this registry (as
already done for MTConnect) — it is not specification *content* being
reused.
