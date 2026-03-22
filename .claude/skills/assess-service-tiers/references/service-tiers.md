# Service Tiers

## Contents

- What service tiers are
- Tier definitions
- Dependency criticality
- Response implications
- Practical review questions

## What Service Tiers Are

Service tiers are labels that describe how critical a service is to the business and customer experience.

They help answer:

- How bad is it if this service fails?
- How quickly should people respond?
- Which dependency failures must be handled gracefully?

## Tier Definitions

### Tier 1

Failure causes major customer or business impact.

Examples:

- Login
- Checkout
- Payment processing
- Permissions

### Tier 2

Important and noticeable, but the product still works in a degraded way.

Examples:

- Search
- Fulfillment

### Tier 3

Minor or difficult-to-notice impact.

Examples:

- Avatars
- Recommendations
- Banner or message-of-the-day features

### Tier 4

Little or no short-term customer impact.

Examples:

- Weekly report generation
- Marketing email sending

## Dependency Criticality

For a service, each dependency is either:

- Critical: your service is higher tier than the dependency
- Noncritical: your service is lower tier than the dependency

Critical dependency guidance:

- Expect lower availability from lower-tier services
- Handle failures gracefully
- Avoid letting a lower-tier service take down a higher-tier one

Noncritical dependency guidance:

- It is often acceptable for the lower-tier service to simply fail when the higher-tier dependency is down

## Response Implications

Service tiers help drive:

- Alerting urgency
- Resolution expectations
- Escalation paths
- Whether 24x7 response is warranted
- Whether emergency changes are justified

Tiers do not replace severity. They combine with severity to determine response importance.

## Practical Review Questions

- Is the current tier aligned with customer and business impact?
- Which services are mission critical versus merely useful?
- Are high-tier services protected from low-tier dependency failures?
- Are tiers documented, visible, and used operationally?
- Are there services that are treated like Tier 1 in practice but labeled lower?

## Key Judgment

The point of service tiers is to simplify decisions about resilience and response.

Use them to focus attention where failures hurt the business most, and to stop minor services from taking down critical ones.
