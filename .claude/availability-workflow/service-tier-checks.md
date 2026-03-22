# Service Tier Checks

Use this file when the task is about service criticality, tier assignment, dependency criticality, response urgency, or deciding which services require graceful degradation versus simple failure.

## What To Assess

Ask:

1. How critical is this service to customer experience or business outcomes?
2. What happens if it fails for a short period?
3. What tier should it be assigned?
4. Are its dependencies higher tier or lower tier than it is?
5. Does it handle lower-tier dependency failures appropriately?

## Tier Guide

### Tier 1

Mission critical. Failure causes major customer or revenue impact.

Typical examples:

- Login
- Checkout
- Permissions
- Order acceptance

### Tier 2

Important and customer-visible, but failure does not fully block use of the product.

Typical examples:

- Search
- Order fulfillment

### Tier 3

Minor or hard-to-notice impact. Failure may reduce quality but usually does not block core journeys.

Typical examples:

- Avatars
- Recommendations
- Message-of-the-day

### Tier 4

Little or no short-term customer impact.

Typical examples:

- Weekly reports
- Marketing email generation

## Dependency Criticality

Compare the service tier of a service with the tier of each dependency.

- If your service is higher tier than the dependency, that dependency is critical to handle carefully.
- If your service is lower tier than the dependency, the dependency is usually noncritical from your side.

Implication:

- Higher-tier services should gracefully handle lower-tier dependency failures.
- Lower-tier services can often simply fail when a higher-tier dependency is down, because the higher-tier outage will already be treated urgently.

## Response Urgency

Response importance depends on:

- Service tier
- Incident severity

Use lower tier numbers and higher severities to justify faster notification, escalation, and resolution expectations.

## Review Questions

- Is the assigned tier consistent with actual customer impact?
- Are any low-tier dependencies allowed to take down high-tier services?
- Which dependencies require graceful degradation?
- Which services need 24x7 response expectations versus business-hours handling?
- Are service tiers documented and visible to consumers and operators?

## Recommended Saved Outputs

- `.architecture/service-tiers.md`
- `.architecture/service-tier-matrix.md`
- `.architecture/dependency-criticality-review.md`
