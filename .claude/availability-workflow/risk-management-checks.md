# Risk Management Checks

Use this file when the task is about identifying risks, building or reviewing a risk matrix, choosing mitigations, or deciding whether a risk should be fixed, mitigated, or accepted.

This file also applies when the team needs to judge:

- whether recovery or disaster plans are actually trustworthy
- whether Game Days should be added to validate mitigations
- whether the architecture is proactively reducing risk instead of only documenting it

## What To Assess

Ask:

1. What known risks exist in this system, service, or team scope?
2. What is the likelihood of each risk occurring?
3. What is the severity if it does occur?
4. Which risks should be fixed, and which should be mitigated?
5. What recovery or triggered plans already exist?
6. Have important plans actually been exercised?
7. Which design choices are reducing risk proactively, and which are only adding complexity?

## Core Process

1. Identify risks
2. Prioritize by likelihood and severity
3. Remove or plan to remove the worst offenders
4. Add mitigations for important risks that cannot be removed yet
5. Review and refresh the matrix regularly
6. Rehearse important recovery and disaster paths
7. Improve the architecture's risk posture, not just the spreadsheet

## Risk Matrix Rules

Each entry should include at least:

- Stable risk ID
- System or scope
- Owner
- Risk description
- Date identified
- Likelihood
- Severity
- Mitigation plan
- Status
- ETA if known
- Monitoring note
- Triggered plan

Optional but useful:

- Tracking ID
- History
- Comments

## Likelihood Versus Severity

Keep these concepts separate:

- Severity: how bad it is if the risk happens
- Likelihood: how likely it is to happen

Review all combinations:

- Low/Low: usually safe to ignore
- Low/High: easy to miss, but often worth mitigation
- High/Low: noisy and annoying; often reduce likelihood
- High/High: top priority

## Mitigation Guidance

Mitigation is not the same as removing the risk.

Use mitigations to reduce:

- Likelihood
- Severity
- Or both

Good mitigations are often:

- Cheap relative to impact
- Targeted
- Easy to monitor
- Useful even if the root cause remains

## Recovery Plans

For important risks, capture:

- Trigger conditions
- Actors involved
- Step-by-step actions
- Escalation and notifications
- Follow-up and postmortem requirements

Recovery plans reduce severity, not usually likelihood.

Do not overstate them if they have not been exercised.

Useful confidence labels:

- documented only
- rehearsed in staging
- exercised in production

If the plan is only documented, recommend a Game Day when the risk matters enough.

## Game Days

Use Game Days to validate whether mitigation and recovery plans really work.

Check:

- whether the team runs them at all
- whether they use staging, production, or both appropriately
- whether the scenario matches a real high-risk item
- whether the exercise leads to updates in plans, automation, or architecture

Useful scenarios:

- node loss
- dependency timeout or corruption
- network partition
- data-center or zone loss
- bounded random fault injection

## Proactive Risk Reduction

Review whether the system is reducing risk by design through:

- redundancy
- real independence rather than shared hidden failure domains
- security-minded architecture
- simplicity
- self-repair
- standardized operational processes

Look especially for:

- false independence
- overly complex resilience mechanisms
- manual privileged production actions that should be automated
- non-idempotent or hard-to-retry interfaces where simpler contracts would reduce risk

## Review Guidance

Risk matrices should be reviewed:

- Regularly
- After incidents
- During planning

Reviewers should change over time so the matrix does not become stale.

## Recommended Saved Outputs

- `.architecture/risk-matrix.md`
- `.architecture/risk-mitigation-plan.md`
- `.architecture/recovery-plan.md`
- `.architecture/disaster-recovery-plan.md`
- `.architecture/game-day-plan.md`
- `.architecture/game-day-report.md`
- `.architecture/reduced-risk-review.md`
