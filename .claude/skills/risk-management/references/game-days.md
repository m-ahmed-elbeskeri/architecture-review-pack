# Game Days

## Contents

- Why recovery plans decay
- What a Game Day is
- Staging versus production exercises
- Useful Game Day scenarios
- What good output looks like

## Why Recovery Plans Decay

A recovery plan that is written once and never exercised should be treated as suspicious.

Plans decay because:

- systems change
- ownership changes
- dependencies drift
- tooling changes
- hidden prerequisites appear

If a team has not practiced a recovery or disaster plan, it should not assume the plan will work under pressure.

## What A Game Day Is

A Game Day is a planned exercise where the team injects a known failure mode and observes:

- system behavior
- operator response
- whether mitigations work
- whether recovery or disaster plans are actually executable

Game Days are not only for technology validation. They also test:

- communication paths
- decision-making speed
- escalation quality
- rollback readiness

## Staging Versus Production

Staging is safer, but often less realistic.

Use staging when:

- the scenario is destructive
- the blast radius is hard to bound
- the production controls are immature

Use production carefully when:

- scale realism matters
- customer impact can be bounded
- rollback is fast and rehearsed
- the team is available during business hours

Do not treat a weak staging environment as proof that production recovery is sound.

## Useful Game Day Scenarios

Examples:

- single node failure
- network partition
- data center or zone loss
- dependency timeout or corruption
- partial traffic shaping failure
- random small failures and transient faults

Good Game Days should test both the system and the people operating it.

## Review Questions

- Which recovery plans exist but have never been exercised?
- Which disaster plans are too stale or too idealized to trust?
- Are Game Days run regularly, or only after major incidents?
- Does staging provide meaningful evidence, or only false comfort?
- Are production Game Days bounded, observed, and reversible?
- Does each exercise lead to plan updates, mitigation work, or automation?

## Key Judgment

An untested recovery plan is only a hypothesis.

A professional review should distinguish between:

- documented recovery
- rehearsed recovery
- production-proven recovery
