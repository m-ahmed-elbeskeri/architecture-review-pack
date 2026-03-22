# Expected Findings

This is not an answer key. It is a quality-control guide for evaluating whether the skills are finding the right kinds of issues in the sample system.

Strong outputs should surface most of these themes, though wording and prioritization may vary.

## `assess-availability`

- Customer-visible availability is weakly evidenced because there are incidents and operational concerns but no live SLI/SLO structure.
- The storefront and checkout journeys depend too heavily on synchronous identity and pricing behavior.
- Product images are a meaningful business dependency with weak resilience because they live on a single VM.
- Recovery confidence is limited because plans and Game Days are not part of a live operating rhythm.

## `service-architecture`

- The system already has service boundaries, but not all of them are healthy.
- Further splitting checkout is probably not the next best move; cleanup of existing boundaries and ownership is more valuable first.
- Shared operational control of some data paths weakens the claimed service autonomy.
- Recommendations likely deserves looser coupling and lower operational criticality than pricing.

## `assess-services`

- Product-detail rendering fails too hard when pricing is unavailable.
- Recommendations should not be able to add significant latency or block page usefulness.
- Checkout should not rely on slow identity or permission checks without clear timeout and degradation policy.
- Retry-heavy or synchronous coupling patterns should be treated as cascade risks.

## `assess-service-tiers`

- Checkout and order acceptance should be treated as top-critical paths.
- Identity and permission behavior materially affects Tier 1 journeys.
- Recommendations should not be treated as equally critical to checkout or storefront rendering.
- Lower-tier dependencies should not be able to take down higher-tier journeys without deliberate graceful handling.

## `service-contract`

- `catalog-api` shows split ownership between application behavior and storage operations.
- `order-management` has blurred accountability across Commerce Core, Data Platform, and SRE.
- Shared-team help exists, but some of it is masking incomplete end-to-end service ownership.
- A small commitment set around identity, pricing, checkout latency, and order creation would be more useful than many decorative targets.
- Monitoring maturity is not yet strong enough to support an overly broad commitment catalog.
- Consumer-driven commitments should be preferred over provider-centric vanity metrics.

## `risk-management`

- High-priority risks should include pricing failure on hot paths, image-service single-node fragility, order-data concentration, and identity latency effects on checkout.
- Mitigation and recovery plans should be distinguished clearly from full risk removal.
- At least one Game Day around identity latency or pricing failure should emerge as a strong recommendation.

## Evaluation Warning Signs

Be skeptical of outputs that:
- recommend "more microservices" as the default answer
- label nearly everything Tier 1
- propose large commitment catalogs with no monitoring path
- talk about risk without likelihood and severity
- miss the ownership ambiguity in catalog or order-management
- fail to connect owner, consumers, and commitments into one coherent service contract
- fail to notice that image delivery is more important than a cosmetic asset dependency
