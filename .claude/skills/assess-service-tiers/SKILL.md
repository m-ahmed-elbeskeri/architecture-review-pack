---
name: assess-service-tiers
description: Assigning service criticality tiers and assessing dependency criticality. Use when the assistant needs to label services by business impact, decide which dependencies are critical versus noncritical, or determine where graceful degradation is required to protect higher-tier services.
---
<objective>
Assign service criticality tiers and use them to reason about dependency importance, graceful degradation, and response urgency.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load `./references/service-tiers.md` for deeper guidance.

Save or update tier artifacts under `.architecture/` when the result should stay reusable.

Default output shape:
1. Tier snapshot with rationale
2. Highest-risk critical dependencies and tier mismatches
3. Graceful-degradation and response-urgency priorities
4. Best saved tier artifact

Tier labels should follow customer and business impact, not internal ego.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Flag any lower-tier service that can directly take down a higher-tier path without graceful handling, and ask focused questions when customer impact or acceptable degradation is still unclear.
</process>
