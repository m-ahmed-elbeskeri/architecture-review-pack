# Service-Level Agreements

## Contents

- What SLAs are
- Internal versus external SLAs
- Useful SLA types
- Percentile and conditional SLAs
- Practical review questions

## What SLAs Are

SLAs express expected performance and reliability. In this pack, they are mainly used for service-to-service commitments and team-to-team trust.

Use them to answer:

- How fast should this service respond?
- How available should it be?
- How many errors are acceptable?
- Under what traffic conditions do those commitments hold?

## Internal Versus External

External SLAs describe commitments to customers.

Internal SLAs describe commitments between teams and services.

The key operational idea is the same: explicit, measurable expectations.

## Useful SLA Types

- Latency
- Traffic volume
- Uptime
- Error rate
- Operational limits

Choose only the smallest set that covers the critical expectations.

## Percentile SLAs

Percentile SLAs are useful when individual measurements vary a lot, especially latency.

Examples:

- TP90 < 35 ms
- TP99 < 150 ms

Review:

- Whether the chosen percentile matches customer or consumer pain
- Whether tail behavior still matters
- Whether the percentile is monitored continuously

## Conditional SLAs

Some commitments depend on traffic conditions.

Example:

- Latency TP90 < 25 ms when traffic volume < 250k req/sec

Use conditional SLAs only when:

- The condition is explicit
- The condition is measurable
- The condition is visible to both teams

## Practical Review Questions

For a service:

- Which commitments matter most to consumers?
- Can the service actually monitor and alert on them?
- Are dependency SLAs strong enough to support its promises?
- Are there too many SLAs to keep them meaningful?

For a system:

- Do teams use SLAs as a shared language for trust and diagnosis?
- Are dashboards visible to both owners and consumers?
- Are SLA violations treated as early indicators of problems?

## Key Judgment

Perfect SLA coverage is not the goal.

Clear, useful, monitored commitments are the goal.

Any meaningful shared number is better than none, as long as it helps teams understand trust, diagnose issues, and set realistic expectations.
