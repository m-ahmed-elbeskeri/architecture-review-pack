---
name: sla
description: Reviewing internal service-level agreements and objectives for latency, availability, error rate, traffic, and dashboarded trust between teams. Use when the assistant needs to define, critique, or simplify internal SLAs or SLOs, especially for service-to-service expectations.
---
<objective>
Review or define internal service commitments that create useful trust between service teams.

Use this skill for service-to-service expectations, monitored targets, and dashboard-ready internal SLAs or SLOs.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load `./references/service-level-agreements.md` for deeper guidance.

Save commitments or dashboard notes under `.architecture/` when they need to be shared.

Default output shape:
1. SLA snapshot
2. Unrealistic or missing commitments
3. Monitoring and dashboard gaps
4. Best saved SLA artifact

Keep the number of internal SLAs as low as possible.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Do not define commitments that cannot be measured, alerted on, and shown on dashboards, and ask focused questions when consumer needs or monitoring reality are still unclear.
</process>
