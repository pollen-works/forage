# forage

Open source upstream tracking and license policy for Pollen projects

Forage is Pollen's upstream tracking methodology — like a forager bee, we
visit open source projects, check what's safe to bring back to the hive,
and record why.

This repository holds the license policy, the registry of tracked
upstreams, and the history of decisions made about them. It does **not**
monitor upstreams automatically, open issues in product repositories, or
run any AI-assisted analysis — see [LICENSE_POLICY.md](LICENSE_POLICY.md)
§8 for why: an AI may propose, but a human decides.

## Structure

```
LICENSE_POLICY.md            The license policy: tiers, rules, principles.
schemas/upstream.schema.json JSON Schema for one registry entry.
upstreams.yaml                The registry of tracked upstream projects.
decisions/                    One Markdown file per decision made on an
                               upstream, plus _template.md to start a new one.
scripts/validate_upstreams.py Validates upstreams.yaml against the schema
                               and every policy rule.
tests/                        pytest suite for the validator.
.github/workflows/validate.yml  Runs the validator and tests on push/PR.
```

## Registering a new upstream

1. Add an entry to `upstreams.yaml` following
   `schemas/upstream.schema.json`.
2. Determine `kind` (`reference`, `dependency`, or `code-source`) per
   [LICENSE_POLICY.md](LICENSE_POLICY.md) §2.
3. Check the upstream's actual `LICENSE` file yourself — do not copy the
   `declared` value into `verified` without reading it. If you can't
   verify it, leave `license.verified: null`, `tier: unknown`,
   `status: pending`.
4. Look up the verified (or, if unverified, declared) license in the
   tables in §4 of the policy to set `tier`.
5. Leave `status: pending` until a human reviewer approves the entry.
6. Run the validator (below) before committing.

## Recording a decision

When you review a new version of a tracked upstream, copy
`decisions/_template.md` to `decisions/<upstream-slug>.md` (or append to
the existing file for that upstream) and fill it in: what changed, your
decision (`adopt`/`adapt`/`ignore`/`investigate`), why, and which Pollen
repositories are affected.

## Running validation locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python scripts/validate_upstreams.py   # validates upstreams.yaml
pytest                                  # runs the validator's test suite
```

CI runs both automatically on every push and pull request.
