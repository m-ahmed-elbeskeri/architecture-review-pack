# Dealing With Service Failures

## Contents

- Cascading failures
- Failure detection
- Response expectations
- Mitigation patterns
- Fail-fast behavior
- Practical review questions

## Cascading Failures

The more services you have, the more chances there are for one service failure to affect many others.

Review every dependency in two directions:

- Downstream: what this service depends on
- Upstream: who depends on this service

The key question is not only "can the dependency fail?" but also "what does that failure do to everyone above it?"

## Failure Detection

Check for these failure types:

- Garbled or unparsable response
- Explicit fatal error response
- Understandable response with invalid results
- Response outside expected bounds
- No response
- Slow response

Do not assume "response received" means "dependency healthy."

## Response Expectations

Even when a dependency fails, the service should still be:

- Predictable
- Understandable
- Reasonable

That means the API contract should still hold. Returning an explicit error is acceptable. Returning garbage is not.

## Mitigation Patterns

### Graceful Degradation

Keep as much value as possible even when one dependency is missing.

Example:

- Product page without images instead of full page failure

### Graceful Backoff

If the original request cannot succeed, return the most useful fallback you can.

Example:

- Popular products page instead of a broken product details page

### Circuit Breaker

Stop calling a dependency when recent failures or slowdowns cross a threshold, then probe for recovery later.

Use circuit breakers to protect upstream latency and avoid repeated expensive timeouts.

### Fail Fast

Reject requests as early as possible when they are invalid or guaranteed to fail.

Benefits:

- Conserves resources
- Improves responsiveness
- Produces clearer errors

### Service Limits

Publish and enforce limits like:

- Maximum page size
- Maximum batch size
- Maximum request complexity

Also distinguish permanent errors from retryable ones so callers do not amplify failures.

## Practical Review Questions

For a service:

- What dependencies can fail, slow down, or return bad data?
- What is the expected response for each failure mode?
- Which responses are retryable and which are permanent?
- Where should a circuit breaker or fallback exist?
- Are there any requests that should be rejected before downstream work starts?

For a system:

- Which dependencies sit on many critical paths?
- Where can one failure cascade into multiple consumers?
- Which retries could create a failure storm?
- What saved artifact would best clarify the risk: DAG, mitigation matrix, breaker plan, or review note?

## Key Judgment

The goal is not to avoid all failures. The goal is to keep failures local, responses sane, and recovery behavior intentional.
