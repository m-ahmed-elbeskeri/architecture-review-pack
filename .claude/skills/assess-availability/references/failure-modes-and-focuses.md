# Failure Modes And Focuses

## Contents

- Availability vs. reliability
- Common causes of poor availability
- Five focuses for improvement
- Canonical examples

## Availability Vs. Reliability

Keep the distinction sharp:

- Reliability: the system performs intended operations without mistakes.
- Availability: the system is operational when needed and responds in time.

Examples:

- Returning `6` for `2 + 3` is a reliability problem.
- Returning nothing for `2 + 3` is an availability problem.

## Common Causes Of Poor Availability

Look for these classes first:

- Resource exhaustion from more users, more data, or slower dependencies
- Unplanned last-minute changes introduced to handle load
- Too many moving parts and unsafe interactions between teams or services
- Outside dependencies that are treated as always-on
- Technical debt that makes changes and diagnosis harder

## Five Focuses For Improvement

### 1. Build With Failure In Mind

Assume every dependency can fail.

Use patterns such as:

- Timeouts
- Retries with limits
- Circuit breakers
- Error handling close to the failing component
- Graceful degradation for noncritical features

### 2. Always Think About Scaling

Build for tomorrow's traffic, not today's.

Inspect:

- Database growth limits
- Statelessness and horizontal scaling paths
- Routing and session affinity assumptions
- CDN use for static content
- "Dynamic" content that can become static or edge-served

### 3. Mitigate Risk

List known risks, then define what the system should do when each one happens.

Risk management questions:

- What can fail?
- What is the blast radius?
- What will the customer experience?
- What fallback keeps the core journey alive?
- What recovery action shortens the outage?

### 4. Monitor Availability

Measure from both inside and outside the system.

Useful layers:

- Server or host health
- Configuration change tracking
- Application performance monitoring
- Synthetic testing
- Alerting tied to ownership

### 5. Respond In A Predictable And Defined Way

Prepare runbooks before the outage.

Runbooks should include:

- Service owner
- First checks
- Known remedies
- Rollback path
- Escalation contacts
- Follow-up diagnostics

## Canonical Examples

### Minor Dependency, Major Outage

A third-party user-icon service fails. The page assumes the icon will always render, so the whole application fails. The lesson: optional dependencies still need explicit failure handling.

### Search Failure With Fallback Merchandising

An online store loses its search engine. Instead of serving a hard error, it can show an apology, popular products, and an incentive to return. The lesson: graceful degradation can preserve customer value even during partial failure.
