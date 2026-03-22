# STOSA Checks

Use this file when the task is about service ownership, team boundaries, service accountability, support responsibilities, or whether an organization is operating as a Single Team Owned Service Architecture.

## What To Assess

Ask:

1. Does every service have exactly one owning team?
2. Is ownership documented and easy to find?
3. Does any service have multiple owners or no owner?
4. Does the owning team actually own the service end to end?
5. Are service boundaries, APIs, data ownership, SLAs, and incident responsibilities aligned with team ownership?

## STOSA Criteria

To be STOSA:

- The application is service-based
- Multiple development teams are involved
- Every service has one owning team
- No service has more than one owner
- A team may own multiple services
- Teams own architecture, development, testing, deployment, monitoring, and incident response
- Service boundaries and APIs are documented
- Services own their data
- Interservice SLAs are defined and monitored

## Ownership Review

For each service, check:

- Owning team
- Backup contact or escalation path
- API ownership
- Data ownership
- Deployment ownership
- Monitoring ownership
- On-call ownership
- Incident ownership
- SLA ownership

If any of these are ambiguous, ownership is weaker than it appears.

## Anti-Patterns

- A service with no owner
- A service with multiple owning teams
- A team that writes code but does not operate the service
- Shared teams being treated as excuses instead of support dependencies
- Ownership that covers code only, not data, deployment, or incidents
- Missing service-to-team documentation

## Shared Teams

Core teams may support:

- Infrastructure
- Tooling
- Databases
- Platforms

But support does not remove service-team accountability.

The owning team remains responsible for the service outcome.

## Team Size Guidance

Typical owning-team size:

- Around 3 to 8 engineers

If a team is much smaller, it may struggle to operate reliably.
If it is much larger, coordination can become a problem.

## Recommended Saved Outputs

- `.architecture/stosa-assessment.md`
- `.architecture/service-ownership-matrix.md`
- `.architecture/service-team-map.mmd`
