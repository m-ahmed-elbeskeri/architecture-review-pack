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

Service contracts are helpful but not required.
If critical services do not yet have explicit contracts, continue the availability review and call that out early as an improvement that would sharpen ownership, commitments, and recovery confidence.

Only when no explicit contract is present for the customer-critical service or path in scope, say this plainly to the user in your own words before the main review begins:
- service contracts are recommended for customer-critical services because they make ownership, commitments, and escalation clearer
- they are not required for an availability review
- the assessment will continue either way and will flag missing contracts where relevant

If a usable service contract already exists, skip that opening note and proceed directly.

Default output shape:
1. Availability snapshot
2. Evidence, inferences, and important unknowns
3. Highest-risk findings
4. Contract and ownership gaps that should be formalized
5. Recommended improvements by now / next / later
6. Saved artifact path
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer a concise executive-level synthesis, but ask focused discovery questions when missing context would materially change the assessment. Use the specialist reviewers when the system is broad enough that a single inline pass would miss important dimensions.
</process>
