# SLA Checks

Use this file when the task is about service-level agreements, service-level objectives, internal service expectations, latency/error/uptime targets, or trust between service teams.

## What To Assess

Ask:

1. What commitments does this service make to its consumers?
2. Are those commitments meaningful to actual consumers?
3. Can those commitments be measured, monitored, and alerted on?
4. Do dependency SLAs make the service's own commitments realistic?
5. Are the number and type of SLAs small enough to stay understandable?

## Core Concepts

- Use SLA and SLO interchangeably unless the user needs a specific distinction.
- Internal SLAs are about expectations management and trust between teams.
- A commitment that cannot be monitored is not a useful SLA.
- A service should avoid creating separate bespoke SLA sets per consumer unless there is a compelling reason.

## Useful SLA Types

- Call latency
- Traffic volume
- Uptime or availability
- Error rate
- Operational limits

Use percentile-based SLAs for variable latency.
Use hard limits for availability, error rate, and explicit service limits.

## Percentile Guidance

Use top-percentile style commitments for latency-heavy systems, such as:

- TP90 < 20 ms
- TP99 < 150 ms

Check:

- Is the percentile meaningful for the consumer?
- Does it hide bad tail behavior?
- Is it paired with traffic conditions when needed?

## Conditional SLA Guidance

Some commitments are only valid under defined traffic conditions, such as:

- Latency TP90 < X when traffic < Y

Conditionals are acceptable, but they must be:

- Explicit
- Measurable
- Understandable by both teams

## Internal SLA Review

For each SLA, verify:

- Consumer need
- Exact metric definition
- Measurement source
- Alert condition
- Dashboard visibility
- Dependency assumptions

## Anti-Patterns

- Too many SLAs to understand or operate
- SLAs that nobody monitors
- SLAs that consumers do not care about
- Commitments that are impossible given dependency performance
- Dashboard data without agreed thresholds

## Recommended Saved Outputs

- `.architecture/internal-slas.md`
- `.architecture/internal-sla-matrix.md`
- `.architecture/service-sla-dashboard-notes.md`
