# Availability Agent Guidance

Prefer the custom agents in `.claude/agents/` for availability work.
Prefer the shared workflow files in `.claude/availability-workflow/` over duplicating long process instructions inside each agent.

Default workflow:

1. Use `availability-review-orchestrator` for broad availability questions.
2. Let it use `availability-planner` first when the request is ambiguous or multi-part.
3. Use `availability-plan-checker` before deep analysis when the plan matters.
4. Use specialist reviewers for dependency, observability, change safety, and incident response as needed.
5. Use `availability-resiliency-reviewer` when redundancy, failover, rolling deploy capacity, or failure domains are in scope.
6. Use `availability-service-architecture-reviewer` when the task is about splitting a monolith, defining service boundaries, or evaluating service ownership.
7. Use `availability-data-architecture-reviewer` when the task is about stateless/stateful design, service-owned data, or partitioning.
8. Use `availability-service-failure-reviewer` when the task is about dependency DAGs, cascading failures, circuit breakers, retries, or graceful degradation.
9. Use `availability-ownership-reviewer` when the task is about service ownership, team accountability, support-team boundaries, or STOSA readiness.
10. Use `availability-service-tier-reviewer` when the task is about service criticality, tier assignment, dependency importance, or response urgency.
11. Use `availability-sla-reviewer` when the task is about service-level commitments, latency targets, uptime/error objectives, or monitoring readiness.
12. Use `availability-risk-reviewer` when the task is about risk matrices, mitigations, likelihood/severity tradeoffs, or recovery plans.
13. Use `availability-verifier` to confirm the final result actually addresses the customer-visible goal.

Operating rules:

- Treat planned outages as downtime unless the user explicitly asks for a different contract definition.
- Keep availability separate from reliability.
- Prioritize blast-radius reduction, graceful degradation, rollback safety, and customer-visible monitoring.
- Prefer concise, evidence-driven outputs over generic best-practice lists.
- Use XML templates only as internal scaffolding when the task is complex enough to benefit from stronger structure.
- Apply two-mistakes-high thinking to backup plans, redundancy math, and recovery design.
- Do not recommend services by default; recommend them only when ownership, data, and scaling boundaries are real.
- Do not recommend partitioning by default; recommend it only when simpler data-locality approaches are no longer enough.
- Prefer saving complex dependency and mitigation reviews under `.architecture/` so they can be reused later.
- Prefer saving ownership reviews under `.architecture/` when service accountability is ambiguous.
- Prefer saving tier maps and dependency criticality reviews under `.architecture/` when service criticality needs to be shared.
- Prefer saving internal SLA artifacts under `.architecture/` when commitments need to be shared across teams.
- Prefer saving risk matrices and recovery artifacts under `.architecture/` when risk tracking needs to remain live.
