---
name: risk-management
description: Identifying architectural and operational risks, building risk matrices, prioritizing likelihood versus severity, proposing mitigations and recovery plans, validating recovery confidence with Game Days, and reviewing proactive reduced-risk design techniques. Use when the assistant needs to create or review a living risk matrix, plan mitigations, define triggered and recovery actions, or assess whether a system is reducing risk by design.
---
<objective>
Identify, prioritize, and track known risks with a living risk matrix, then pair important risks with mitigations and recovery plans.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load these when relevant:
- `./references/using-risk-management.md`
- `./references/game-days.md`
- `./references/building-systems-with-reduced-risk.md`

Save the result under `.architecture/` when the team needs a living matrix or plan.

Default output shape:
1. Risk snapshot
2. Highest-priority risks by likelihood and severity
3. Fix / mitigate / rehearse / accept recommendations
4. Mitigation, rehearsal, and monitoring gaps
5. Best saved risk artifact

Keep likelihood and severity separate.
Treat untested recovery plans as weaker than rehearsed ones.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer a living, used matrix over a perfect stale one, and ask focused questions when recent incidents, team scope, or current recovery posture are still unclear.
</process>
