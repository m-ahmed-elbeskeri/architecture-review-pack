# Architecture Review Pack

This package is a portable skill suite for reviewing system architecture, availability, service boundaries, operating contracts, service criticality, and risk posture.

It is meant for experienced engineers, architects, staff+ engineers, tech leads, SREs, and delivery leads who need reusable architecture outputs rather than one-off advice.

## What This Pack Is Good For

Use this pack when you need to:

- decide whether a system should stay together or split into services
- understand why customer-visible availability is weaker than expected
- identify which dependencies are causing cascading failures
- formalize who owns a service and what it promises
- assign real service criticality instead of calling everything critical
- turn scattered operational concerns into a living risk and recovery posture

## Core Value

The main value is not just "analysis." It is that the skills turn architecture conversations into reusable project artifacts under repo-root `.architecture/`.

That helps teams:

- make decisions with clearer evidence
- expose hidden ownership and dependency problems
- align engineering and operations around the same language
- keep outputs alive after the conversation ends
- build a small architecture knowledge base inside the repo

## Typical Flow

The usual flow is `architect` first, then focused follow-up.

1. `architect`
   Use this first when you want the pack to tell you what to do next. It inspects `.architecture/`, checks what is missing or stale, and recommends the best follow-on skill and command.

2. `discuss-architecture`
   Use this when the main question is about boundaries, decomposition, data ownership, or whether service splitting is actually justified.

3. `assess-availability`
   Use this for the broad system-health review. It pulls together resilience, dependency behavior, observability, criticality, contracts, and risk.

4. Focus on the main weak area:
   - `assess-services` for dependency cascades and graceful degradation
   - `service-contract` for owner / consumer / commitment clarity
   - `assess-service-tiers` for business criticality and dependency importance
   - `risk-management` for mitigation, recovery, Game Days, and ongoing risk tracking

5. Save the outputs under `.architecture/`
   These become the living architecture record for the repo.

## Common Sequences

### New or changing architecture
- `discuss-architecture`
- `assess-availability`
- `service-contract`

### Reliability hardening after incidents
- `assess-availability`
- `assess-services`
- `risk-management`

### Ownership and operations confusion
- `service-contract`
- `assess-service-tiers`
- `risk-management`

### Launch readiness or seasonal event review
- `assess-availability`
- `service-contract`
- `assess-service-tiers`
- `risk-management`

## Skills

### `architect`
Use when you want a strong default starting point or a clear next move.

Value:
- inspects what the repo already knows
- identifies missing and stale architecture artifacts
- recommends the best next skill instead of forcing a blind choice

Typical outputs:
- next-step routing note
- suggested follow-on commands
- `.architecture/architecture-workboard.md`

### `discuss-architecture`
Use when the main question is whether the current architecture shape makes sense.

Value:
- avoids premature service splitting
- surfaces weak boundaries and shared-data traps
- compares real options instead of defaulting to microservices

Typical outputs:
- architecture fit assessment
- recommended next boundary move
- rejected alternatives and prerequisites

### `assess-availability`
Use when you want the broadest architect view of system health.

Value:
- connects availability to customer-visible journeys
- exposes weak recovery confidence, false redundancy, and dependency fragility
- highlights when contracts, tiers, or risks are missing

Typical outputs:
- `.architecture/availability-assessment.md`
- linked follow-on artifacts where needed

### `assess-services`
Use when dependencies, retries, graceful degradation, or cascades are the main issue.

Value:
- makes hot paths and hidden blocking behavior explicit
- identifies where optional dependencies are acting like required ones
- helps define safer fallback behavior

Typical outputs:
- `.architecture/service-failure-review.md`
- `.architecture/service-dependency-dag.mmd`

### `service-contract`
Use when a service needs a real operating contract, not just a vague owner or decorative SLA.

Value:
- clarifies accountable owner, consumers, escalation, and measurable commitments
- separates direct evidence from inference
- produces project-grade artifacts suitable for a real repo

Typical outputs:
- `.architecture/service-contract.yaml`
- `.architecture/service-contract-report.md`
- `.architecture/service-contract-matrix.md` for broader cross-service views

### `assess-service-tiers`
Use when teams need a practical criticality model.

Value:
- stops everything from being treated as equally critical
- clarifies where graceful degradation is mandatory
- makes dependency importance visible

Typical outputs:
- `.architecture/service-tiers.md`
- `.architecture/service-tier-matrix.md`
- `.architecture/dependency-criticality-review.md`

### `risk-management`
Use when the team needs a living risk picture with mitigations and recovery thinking.

Value:
- separates likelihood from severity
- prioritizes what should be fixed, mitigated, rehearsed, or accepted
- ties architecture issues to recoverability and operational readiness

Typical outputs:
- `.architecture/risk-matrix.md`
- `.architecture/risk-mitigation-plan.md`
- `.architecture/recovery-plan.md`
- `.architecture/disaster-recovery-plan.md`
- `.architecture/game-day-plan.md`
- `.architecture/game-day-report.md`

## How To Get Good Results

- Start with the real system question, not the skill name.
- Give the skill the repo context, system docs, and recent incident context when possible.
- Let the broad skill identify the weak areas before jumping straight to detailed artifacts.
- Save outputs into `.architecture/` so later reviews build on the previous ones.
- Treat missing contracts, tiers, and risk artifacts as findings, not blockers.

## What "Good" Looks Like

Good outputs from this pack should:

- prioritize the real risks
- separate evidence from inference
- connect findings to customer or business impact
- compare options when the right path is not obvious
- recommend a short, sequenced next-step list
- leave behind artifacts another engineer can use later

## Related Docs

- [Skill List](C:/Users/A/Documents/Skill%20Development/.claude/skills/README.md)
- [Template Map](C:/Users/A/Documents/Skill%20Development/.claude/templates/README.md)
- [Examples](C:/Users/A/Documents/Skill%20Development/.claude/examples/README.md)
- [Quality Bar](C:/Users/A/Documents/Skill%20Development/.claude/guides/architect-quality-bar.md)
