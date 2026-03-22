# Service Contract Smoke Test

## Scope

- Date: 2026-03-22
- Goal: verify that the merged `service-contract` skill produces a stronger result than the previous split between ownership and SLA reviews
- Skill exercised:
  - `service-contract`

This was a design-oriented smoke test against the bundled ecommerce example, not a runtime benchmark.

## Simulated output summary

### Service contract snapshot

- The most important contracts in the sample system are incomplete rather than absent.
- The main weakness is not only unclear ownership or only missing SLAs. The weakness is that owner, consumers, commitments, and escalation model are not yet tied together into one usable operating contract.

### Owners, consumers, and criticality assumptions

- Customer-critical services:
  - `storefront-web`
  - `checkout-api`
  - `identity-service`
  - `permission-service`
  - `order-management`
- Structurally weak contracts:
  - `catalog-api`
  - `order-management`
- Key consumers:
  - `storefront-web` depends on identity, permission, catalog, pricing, image, and recommendations behavior to protect browsing/product-detail journeys
  - `checkout-api` depends on identity, permission, pricing, payment, and order creation to protect the most critical revenue path
- Criticality assumptions:
  - checkout and order acceptance are top-critical
  - recommendations is not equally critical and should not carry the same contract weight

### Contract gaps and operating risks

1. `catalog-api` has a structurally split contract because application behavior and storage operations are not clearly unified under one accountable owner.
2. `order-management` has blurred accountability across Commerce Core, Data Platform, and SRE, which weakens incident ownership and operational trust.
3. The sample system lacks a small, explicit commitment set around identity, pricing, checkout latency, and order creation.
4. Monitoring maturity is too weak to support a broad contract catalog, so large SLA lists would create false confidence.
5. Support and escalation appear to rely partly on tribal knowledge rather than a clear contract between owner and supporting teams.

### Recommended contract updates by now / next / track

#### Now

- create a primary service contract for each customer-critical service covering:
  - accountable owner
  - primary consumers
  - customer-visible journeys protected
  - on-call / escalation model
  - one small set of measurable commitments
- assign one accountable owner for `catalog-api` and `order-management`
- define a minimal commitment set around identity, pricing, checkout latency, and order creation

#### Next

- make support-team participation explicit so SRE and Data Platform are clearly helpers or clearly accountable, but not ambiguously both
- add dashboard-ready measurement and alerting for the commitments included in the contract
- connect service-tier assumptions to the contract so incident urgency follows the criticality model

#### Track

- whether the contract needs detailed supporting matrices for broader service inventory coverage
- whether lower-criticality services need lightweight contracts rather than the same level of formality as checkout-critical services

## Comparison to expected findings

Matched well:
- split ownership in `catalog-api`
- blurred accountability in `order-management`
- shared-team help masking incomplete ownership
- preference for a small commitment set around identity, pricing, checkout latency, and order creation
- warning that monitoring maturity is not strong enough for a broad target catalog

## Why the merged skill is better

The combined skill is more architect-useful because it avoids a false separation between:

- "who owns the service"
- "who depends on the service"
- "what does the service promise"
- "how is that promise actually supported operationally"

In practice, experienced architects usually need all four together before they can make a meaningful decision.

## Result

`service-contract` is a better fit than the old split for the main package because it produces one coherent artifact and one coherent conversation about:

- accountable ownership
- primary consumers
- criticality assumptions
- measurable commitments
- support and escalation model

Detailed ownership and SLA matrices still remain useful as supporting artifacts, but they now sit behind a stronger top-level contract concept.
