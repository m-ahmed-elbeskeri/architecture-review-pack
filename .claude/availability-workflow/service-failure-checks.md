# Service Failure Checks

Use this file when the task is about service dependency failures, cascading failures, circuit breakers, retries, graceful degradation, graceful backoff, fail-fast behavior, service limits, or dependency DAG analysis.

## What To Assess

Ask:

1. Which downstream services does this service depend on?
2. Which upstream consumers depend on it?
3. What happens when each dependency is slow, wrong, unavailable, or garbage?
4. Does the failure stay local, or cascade upward?
5. Is the response still predictable, understandable, and reasonable?

## Failure Modes To Check

Ordered from easier to detect to harder:

- Garbled response
- Fatal error response
- Understandable response with wrong results
- Result outside expected bounds
- No response
- Slow response

Do not treat only timeouts as failure detection. Wrong but parseable data is often more dangerous.

## Response Rules

When a dependency fails, the service response must still be:

- Predictable
- Understandable
- Reasonable for the situation

That means:

- Preserve your API contract even when a dependency violates its contract
- Return explicit errors rather than garbage
- Do not propagate invalid or nonsensical values upward

## Mitigation Patterns

Use these patterns when appropriate:

- Graceful degradation
- Graceful backoff
- Circuit breaker
- Fail fast
- Explicit service limits
- Permanent versus retryable error distinction

## Cascading Failure Review

For each dependency:

- What does the service lose if the dependency fails?
- Can the service still return partial value?
- Can the failure be isolated with fallback logic?
- Could retries amplify the outage?
- Could latency propagation break upstream SLAs?

## DAG Review

Build a simple directed graph:

- Consumer -> Service -> Dependency

Then identify:

- Hot-path dependencies
- Single points of failure
- Shared downstream dependencies
- Retry loops
- Places where one failure could fan out to many consumers

## Fail-Fast Review

Check whether invalid or impossible requests are rejected early:

- Bound checks
- Size limits
- Required-field checks
- Permanent error classification

Reject impossible requests before expensive downstream work starts.

## Recommended Saved Outputs

- `.architecture/service-dependency-dag.mmd`
- `.architecture/service-failure-review.md`
- `.architecture/circuit-breaker-plan.md`
- `.architecture/failure-mitigation-matrix.md`
