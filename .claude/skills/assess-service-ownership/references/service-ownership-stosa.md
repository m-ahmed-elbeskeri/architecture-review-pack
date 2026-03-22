# Service Ownership - STOSA

## Contents

- What STOSA is
- What owning a service means
- Core teams versus owning teams
- Practical review questions
- Key judgment

## What STOSA Is

Single Team Owned Service Architecture means each service in a service-based system has one clear owning team, and that team is accountable for the service end to end.

Core properties:

- Every service has an owner
- No service has more than one owner
- Teams may own multiple services
- APIs and boundaries are documented
- Data is owned by the service
- Internal SLAs exist between services

## What Owning A Service Means

Ownership is not just writing code.

The owning team is responsible for:

- API design and versioning
- Service development and testing
- Data schema and lifecycle
- Deployments and rollback
- Deployment windows and blackout rules
- Production infrastructure changes needed by the service
- Production, staging, and preproduction environments
- SLA definition and monitoring
- Monitoring setup and review
- Incident response and on-call
- Reporting to consumers and management

If the service fails, the owning team is accountable even if a support team contributed to the failure.

## Core Teams Versus Owning Teams

Shared teams may provide:

- Infrastructure
- Databases
- Tooling
- Platform services

But the service team still owns the outcome.

Support teams help deliver capabilities. They do not remove accountability from the service owner.

## Practical Review Questions

For a service:

- Who owns it?
- Who is on call for it?
- Who owns its API?
- Who owns its data and schema?
- Who decides when and how it deploys?
- Who monitors its SLAs?
- Who responds when it breaks?

For an organization:

- Is there a service-to-team registry?
- Are there services with zero or multiple owners?
- Are teams responsible for operating what they build?
- Are support-team dependencies explicit rather than ambiguous?

## Key Judgment

If ownership is unclear, scalability is limited even if the code architecture looks modern.

Modern services require modern organizational accountability. Clear service ownership is part of the architecture, not separate from it.
