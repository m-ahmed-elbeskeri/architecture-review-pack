---
name: assess-availability
description: Assessing system availability end to end by measuring uptime expectations, identifying customer-visible failure risks, reviewing resilience, dependency behavior, observability, tiers, service contracts, and risk posture, and producing a reusable availability assessment report under .architecture. Use when the assistant needs to evaluate how available a service or application really is and what to improve next.
---
<objective>
Assess actual availability posture, flag the largest availability risks, and produce a reusable architecture report.

This skill is the architect-facing availability orchestrator. It should measure what can be measured, delegate to specialist reviewers when helpful, synthesize their findings, and save the result under `.architecture/availability-assessment.md` when the assessment should remain reusable.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Use `./scripts/availability_math.py` when percentages, outage budgets, node counts, or survival math matter.

Relevant specialist subagents already exist in `.claude/agents/`:
- `availability-observability-reviewer`
- `availability-resiliency-reviewer`
- `availability-service-failure-reviewer`
- `availability-service-tier-reviewer`
- `availability-sla-reviewer`
- `availability-risk-reviewer`

Default saved artifact:
- `.architecture/availability-assessment.md`

Default output shape:
1. Availability snapshot
2. Evidence, inferences, and important unknowns
3. Highest-risk findings
4. Recommended improvements by now / next / later
5. Saved artifact path
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer a concise executive-level synthesis, but ask focused discovery questions when missing context would materially change the assessment. Use the specialist reviewers when the system is broad enough that a single inline pass would miss important dimensions.
</process>
