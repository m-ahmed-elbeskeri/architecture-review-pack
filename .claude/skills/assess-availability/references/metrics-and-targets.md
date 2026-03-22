# Metrics And Targets

## Contents

- Core formula
- Worked examples
- Interpreting the nines
- Target-setting guidance

## Core Formula

Use availability as the percent of time the system is accessible for use during a defined period:

`availability = (total_time - downtime) / total_time`

Apply the same unit to both values.

Rules:

- Count planned outages unless the contract explicitly excludes them.
- Report the observation window.
- Report both percent and absolute downtime.
- Prefer customer-visible availability over internal host uptime when the user does not specify.

## Worked Examples

Example: 30-day month with 37 minutes down and 15 minutes down.

- Total downtime: 52 minutes = 3,120 seconds
- Total time: 30 x 86,400 = 2,592,000 seconds
- Availability: `(2,592,000 - 3,120) / 2,592,000 = 0.998795`
- Percent: `99.8795%`

Example: Weekly planned maintenance of 2 hours with no unplanned failures.

- Total time per week: 168 hours
- Downtime: 2 hours
- Availability: `(168 - 2) / 168 = 0.988095...`
- Percent: about `98.8%`

## Interpreting The Nines

Typical monthly outage budgets for a 30-day month:

- 99%: about 432 minutes
- 99.9%: about 43 minutes
- 99.99%: about 4 minutes
- 99.999%: about 26 seconds
- 99.9999%: about 2.6 seconds

Use these as rough budgeting tools, not universal business requirements.

## Target-Setting Guidance

Choose targets by combining:

- Customer tolerance for downtime
- Business cost of outages
- Contractual promises
- Recovery maturity
- Operational cost of reaching the next tier

Frame targets explicitly:

- Current observed availability
- Target availability
- Allowed downtime for the chosen period
- Gap to close
- Highest-confidence changes that can close that gap
