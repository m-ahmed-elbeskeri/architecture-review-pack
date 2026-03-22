# Availability Workflow

Use this file as the shared operating workflow for the availability agent pack.

## Load Rules

- Read this file at the start of broad or multi-step availability work.
- Read `contracts.md` when you need a concrete output shape.
- Read `xml-templates.md` when you want a structured internal plan, specialist brief, or verification checklist.
- Read `resiliency-checks.md` when the task involves redundancy, failover, upgrades, failure domains, or recovery design.
- Read `service-architecture-checks.md` when the task involves monoliths, service boundaries, ownership, or service-splitting decisions.
- Read `data-architecture-checks.md` when the task involves service state, data ownership, data placement, or partitioning.
- Read `service-failure-checks.md` when the task involves dependency failures, cascading failures, retries, circuit breakers, or failure DAGs.
- Read `stosa-checks.md` when the task involves service ownership, team boundaries, support teams, or accountability structure.
- Read `service-tier-checks.md` when the task involves service criticality, dependency importance, graceful degradation expectations, or response urgency.
- Read `sla-checks.md` when the task involves internal service commitments, trust between services, latency/uptime targets, or dashboarded expectations.
- Read `risk-management-checks.md` when the task involves risk matrices, mitigations, likelihood/severity analysis, or recovery planning.
- Do not load every file automatically for simple requests. Keep context small.

## Default Sequence

1. Scope the request around the customer-visible path.
2. Decide whether the task needs planning or can go straight to analysis.
3. If needed, create a short plan.
4. Preflight-check the plan before deeper work.
5. Run focused specialist reviews only where they add signal.
6. Synthesize findings into one prioritized output.
7. Verify the output against the original goal.

## Decision Rules

Go straight to execution when:

- The request is narrow
- The evidence set is small
- No specialist split is needed

Use the full workflow when:

- The request spans multiple systems or teams
- The user wants an improvement plan or risk matrix
- There are several candidate root causes
- The system has many dependencies or unclear ownership

## Core Principles

- Measure customer-visible availability, not just host uptime.
- Treat planned outages as downtime unless the user explicitly uses a different contract definition.
- Separate immediate trigger from systemic cause.
- Prefer graceful degradation over full outage for optional features.
- Prefer reversible changes, config-as-code, and explicit rollback paths.
- Verify outcomes, not just task completion.
- Check whether the system is two mistakes high when redundancy or recovery is involved.
- Test whether failures are truly independent or actually share a hidden failure domain.
- Check whether the recovery path itself fails during the incident.
- Prefer service boundaries that improve ownership and scaling without exploding system complexity.
- Prefer localized, service-owned data and avoid premature partitioning.
- Prefer saved architecture artifacts when the dependency graph or mitigation plan is complex enough to revisit later.
- Prefer clear single-team ownership and saved ownership artifacts when responsibility is unclear.
- Prefer explicit service tiers when they help prevent lower-tier services from taking down higher-tier paths.
- Prefer a small, monitored, useful SLA set over a large decorative one.
- Prefer a living, reviewed risk matrix over ad hoc remembered worries.

## Specialist Routing

- `availability-planner`: clarify scope and produce a review plan
- `availability-plan-checker`: sharpen the plan before deeper work
- `availability-dependency-reviewer`: analyze hot-path dependencies and failure containment
- `availability-observability-reviewer`: analyze SLIs, SLOs, synthetic checks, and alerting gaps
- `availability-change-safety-reviewer`: analyze deploy, config drift, and repeatability risks
- `availability-incident-response-reviewer`: analyze runbooks, escalation, and recovery readiness
- `availability-resiliency-reviewer`: analyze redundancy math, failure domains, and failure loops
- `availability-service-architecture-reviewer`: analyze monolith-vs-services tradeoffs and service boundaries
- `availability-data-architecture-reviewer`: analyze state, data ownership, datastore fit, and partitioning risk
- `availability-service-failure-reviewer`: analyze dependency failures, cascading paths, and mitigation patterns
- `availability-ownership-reviewer`: analyze STOSA readiness, ownership clarity, and accountability gaps
- `availability-service-tier-reviewer`: analyze service criticality, tier labels, and dependency criticality
- `availability-sla-reviewer`: analyze internal SLAs/SLOs, trust assumptions, and monitoring readiness
- `availability-risk-reviewer`: analyze risk matrices, mitigations, and recovery planning
- `availability-verifier`: verify the result against the intended customer-visible outcome
