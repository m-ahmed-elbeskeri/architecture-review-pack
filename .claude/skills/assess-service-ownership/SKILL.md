---
name: assess-service-ownership
description: Assessing service ownership, service-to-team accountability, support-team boundaries, and whether teams truly own services end to end. Use when the assistant needs to review ownership clarity, accountability gaps, service registries, or STOSA readiness.
---
<objective>
Assess whether service ownership is clear, end to end, and consistent with STOSA.

Use this skill when organizational structure, accountability, or support-team boundaries are affecting service health.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load `./references/service-ownership-stosa.md` for deeper guidance.

If ownership is ambiguous, save or update tracking artifacts under `.architecture/`.

Default output shape:
1. STOSA snapshot
2. Ownership gaps
3. Accountability risks
4. Best tracking artifact or fix

Every service should have exactly one owner.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Treat support teams as helpers, not substitutes for service-team accountability, and ask focused questions when the real operating model or team boundaries are still unclear.
</process>
