# Assessment Playbook

## Contents

- Intake
- Review workflow
- Risk matrix template
- Deliverable patterns

## Intake

Collect only what is needed to start:

- System or service name
- Customer-visible journeys
- Availability target, if one exists
- Known incidents or symptoms
- Dependency list
- Deployment and change process
- Monitoring and alerting setup

If information is missing, start with a clearly labeled assumption set and say what to confirm next.

## Review Workflow

Use this order:

1. Define the critical customer path.
2. Map dependencies on that path, including third parties and internal services.
3. Identify single points of failure, slow failure detection, and manual change surfaces.
4. Check whether nonessential features can fail soft.
5. Check whether operational visibility can detect customer-impacting issues quickly.
6. Check whether owners have a predictable response path with rollback.
7. Rank mitigations by customer impact reduction versus implementation cost.

## Risk Matrix Template

Use a simple table when the user wants structured output:

| Risk | Trigger | Customer impact | Likelihood | Severity | Existing mitigation | Recommended action |
| --- | --- | --- | --- | --- | --- | --- |

Keep severity business-oriented. Prefer language such as "checkout blocked" over "service returns 500s."

## Deliverable Patterns

### Availability Review

- Current state
- Key observations
- Top 3 to 5 risks
- Recommended mitigations
- Missing evidence

### Availability Improvement Plan

- Objective and target
- Immediate safeguards
- Near-term engineering work
- Monitoring and process upgrades
- Verification and rollback plan

### Incident Follow-Up

- Observed failure
- Systemic cause
- Why existing controls missed it
- Preventive change
- Detection improvement
- Owner and next checkpoint
