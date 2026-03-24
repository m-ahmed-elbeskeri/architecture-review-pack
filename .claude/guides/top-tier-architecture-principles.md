# Top-Tier Architecture Principles

Use this guide to keep the skill suite aligned with the way high-maturity platform, SRE, and architecture organizations evaluate systems.

This is not a style guide. It is a set of review lenses that consistently show up in strong architecture organizations.

## 1. Start With User-Visible Reliability

Measure reliability in terms that matter to end users, not only server health.

Practical implications:
- define the critical user journeys first
- express reliability in user-visible latency, errors, and completion rate
- treat backend uptime as supporting evidence, not the headline

Source direction:
- Google SRE: user-oriented SLOs and error budgets

## 2. Fail Sanely

When inputs, config, or dependencies are implausible, prefer preserving function over eagerly accepting bad state.

Practical implications:
- validate config and control inputs before rollout
- keep the last known good state when new state looks wrong
- degrade predictably instead of spreading nonsense through the system

Source direction:
- Google SRE best practices: fail sanely, validate inputs

## 3. Control Cascading Failure And Overload

Local failure should not become fleet-wide failure.

Practical implications:
- set deadlines and timeouts deliberately
- fail fast when a request is doomed
- shed load before resource collapse
- treat naive retries as possible risk amplifiers
- keep queueing bounded and purposeful

Source direction:
- Google SRE: cascading failures and load management

## 4. Treat Load Management As One System

Autoscaling, load balancing, throttling, and load shedding interact. Review them together.

Practical implications:
- look for feedback loops between scaling, balancing, and retries
- keep spare failover capacity in real failure domains
- instrument the intersection points, not just each component in isolation

Source direction:
- Google SRE Workbook: managing load

## 5. Design For Failure Domains, Not Just Redundancy Counts

Redundancy only helps when components are actually independent.

Practical implications:
- look for shared hidden dependencies
- isolate blast radius with bulkheads, cells, stamps, or equivalent boundaries
- distinguish active-active confidence from same-control-plane illusions

Source direction:
- AWS Well-Architected REL11 and bulkhead guidance
- Azure redundancy and self-preservation guidance

## 6. Prefer Static Stability And Automated Healing

Recovery should rely on the simplest trustworthy path available during failure.

Practical implications:
- automate healing on all important layers
- rely on stable data-plane paths during recovery where possible
- avoid recovery paths that depend on stressed control-plane operations
- build self-healing and self-preservation into critical flows

Source direction:
- AWS Well-Architected REL11
- Azure self-healing and self-preservation guidance

## 7. Make Graceful Degradation Deliberate

A degraded mode should be an explicit business decision, not an accident.

Practical implications:
- define which features can fail soft
- keep core journeys working when optional features are impaired
- tell users what changed when degraded behavior is customer-visible
- rehearse degraded paths so they do not rot

Source direction:
- Google SRE overload and graceful degradation guidance
- Azure graceful degradation guidance

## 8. Treat Observability As Architecture

Top-tier systems do not stop at "is it up?" They preserve enough context to answer "why is this path slow or broken?"

Practical implications:
- centralize actionable signals, not just raw metrics
- reduce alert storms with grouping and prioritization
- route important events to the right owners with context
- preserve incident history for learning and faster diagnosis

Source direction:
- Uber engineering on moving from monitoring to observability

## 9. Tie Reliability To Change Discipline

Availability is strongly shaped by rollout quality, rollback posture, and release gating.

Practical implications:
- use progressive rollouts
- monitor rollouts explicitly
- roll back first when behavior goes bad, then diagnose
- use error budgets to force reliability work when stability has been overspent

Source direction:
- Google SRE best practices
- Google SRE workbook error budget policy

## 10. Keep Ownership, Contracts, And Escalation Explicit

Architecture quality degrades quickly when ownership is implied instead of declared.

Practical implications:
- one accountable owner per service or critical path
- explicit major consumers
- measurable commitments
- known escalation and on-call path

Strong architectures reduce not only runtime ambiguity, but also coordination ambiguity.

## 11. Rehearse Recovery

A documented recovery plan is weaker evidence than a rehearsed one.

Practical implications:
- review recovery plans after incidents
- run Game Days or controlled rehearsal for major risks
- lower confidence in plans that exist only on paper

## 12. Favor Simplicity When It Preserves Outcomes

Top-tier architecture is not maximal complexity. It is disciplined tradeoff management.

Practical implications:
- reject service splits that increase coordination cost without meaningful autonomy
- reject resilience machinery that introduces more risk than it removes
- price operational overhead as part of the design

## How To Use This Guide In The Skill Suite

When improving a skill, check whether it:
- starts from customer-visible flows
- separates evidence from inference
- reasons about overload and cascades
- checks failure-domain realism
- treats observability and ownership as architecture concerns
- compares options instead of dumping best practices
- sequences the next actions by leverage

## Reference Links

- Google SRE, Cascading Failures: https://sre.google/sre-book/addressing-cascading-failures/
- Google SRE, Production Services Best Practices: https://sre.google/sre-book/service-best-practices/
- Google SRE Workbook, Error Budget Policy: https://sre.google/workbook/error-budget-policy/
- Google SRE Workbook, Managing Load: https://sre.google/workbook/managing-load/
- AWS Well-Architected REL11: https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-11.html
- Azure, Architecture strategies for self-healing and self-preservation: https://learn.microsoft.com/en-us/azure/well-architected/reliability/self-preservation
- Azure, Design for self-healing: https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/self-healing
- Uber Engineering, From Monitoring to Observability: https://www.uber.com/en-US/blog/from-monitoring-to-observability-cloud-native/
