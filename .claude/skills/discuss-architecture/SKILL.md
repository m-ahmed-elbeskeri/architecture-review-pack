---
name: discuss-architecture
description: Discussing monolith-versus-services tradeoffs, service boundaries, data ownership, stateless versus stateful design, and partitioning choices. Use when the assistant needs to decide whether an application should split into services, where boundaries should go, who should own data, or whether a proposed service or datastore split is real or premature.
---
<objective>
Assess whether architecture boundaries improve scaling, ownership, and operability or just add more complexity.

Use this skill for monolith-versus-services decisions, service-boundary review, and service-owned data design.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load deeper references only when needed:
- `./references/using-services.md`
- `./references/services-and-data.md`

Default output shape:
1. Current architecture fit
2. Strongest options and rejected alternatives
3. Boundary and data ownership concerns
4. Recommended next architecture step with prerequisites and confidence

Do not recommend services by default.
Do not treat shared database access as a valid service boundary.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer clear ownership, API boundaries, and localized data over fashionable splitting, and ask targeted questions when team, data, or migration context is still unclear.
</process>
