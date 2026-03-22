---
name: assess-services
description: Assessing service interactions, dependency DAGs, cascading failures, circuit breakers, retries, graceful degradation, graceful backoff, fail-fast behavior, and service limits. Use when the assistant needs to review how a service or set of services should behave under failure, or when a system needs a saved dependency or failure artifact under .architecture/.
---
<objective>
Assess dependency failure behavior and keep failures local instead of letting them cascade through the system.

Use this skill for service DAG review, graceful handling design, circuit-breaker reasoning, and fail-fast checks across one service or many.
</objective>

<execution_context>
@references/workflow.xml
</execution_context>

<context>
Load `./references/dealing-with-service-failures.md` for deeper guidance.

When the graph is nontrivial, save reusable notes under `.architecture/`.

Default output shape:
1. Critical path and dependency DAG summary
2. Highest-risk cascading paths
3. Best graceful-handling options
4. Saved artifact recommendation

Preserve your own API contract even when a dependency misbehaves.
</context>

<process>
Execute the workflow in `@references/workflow.xml`.
Prefer graceful degradation, graceful backoff, circuit breakers, explicit limits, and fail-fast checks over retry storms and garbage responses, and ask focused questions when the hot path or desired degraded behavior is still unclear.
</process>
