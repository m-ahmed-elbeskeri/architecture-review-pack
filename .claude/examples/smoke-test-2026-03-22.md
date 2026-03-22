# Smoke Test Review

## Scope

- Date: 2026-03-22
- Goal: verify that the skill suite produces architect-grade output against the bundled ecommerce example
- Skills exercised:
  - `assess-availability`
  - `service-architecture`

## Test 1: `assess-availability`

### Simulated output summary

#### Availability snapshot

- Checkout is the most business-critical path.
- Customer-visible availability is weakly evidenced because there is no live SLI/SLO structure, no shared SLA dashboard, no published service-tier map, and no live risk matrix.
- Recent incidents show the current architecture is vulnerable to synchronous pricing and identity failures.

#### Evidence, inferences, and unknowns

- Evidence:
  - pricing outage caused product-detail and checkout failures
  - identity latency caused checkout timeouts
  - image-service runs on a single VM and already caused user-visible impact
  - Game Days and recovery artifacts are not part of a live operating rhythm
- Inference:
  - the system is more brittle on customer-visible hot paths than leadership likely believes
  - false confidence is likely higher than true operational confidence because templates exist but live operational artifacts do not
- Unknowns:
  - exact current latency/error percentiles for checkout
  - whether any limited caches or last-known-good fallbacks already exist outside the docs

#### Highest-risk findings

1. Synchronous identity and pricing behavior can directly take down or time out Tier 1 customer paths.
2. Product images are a meaningful conversion dependency with weak resilience because delivery still depends on a single VM.
3. Operational confidence is limited because monitoring, tiering, SLA, risk, and rehearsal practices are mostly template-level rather than live.
4. Order data concentration on a single primary relational database remains a low-likelihood but high-severity risk.

#### Recommended improvements

- Now:
  - add graceful degradation or last-known-good pricing for product-detail pages
  - stop recommendations from adding blocking latency to product-detail rendering
  - move image delivery toward CDN-backed object storage
- Next:
  - define a minimal service-tier map and internal SLA set for storefront, checkout, identity, pricing, and order creation
  - create one live risk matrix for the storefront and checkout owning group
- Later or track:
  - run a Game Day around identity latency or pricing-shipping failure
  - review order-data failover confidence and ownership boundaries

### Comparison to expected findings

Matched well:
- weak customer-visible evidence base
- overreliance on synchronous identity and pricing
- image-service as a meaningful business dependency
- low recovery confidence because plans are not exercised

Quality notes:
- The output was architect-useful because it prioritized hot-path risks and sequenced actions rather than stopping at observations.
- The output improved further once the skill entrypoint itself was tightened to ask for evidence, inference, and now/next/later sequencing explicitly.

## Test 2: `service-architecture`

### Simulated output summary

#### Current architecture fit

- The system already has multiple service boundaries, but several are operationally weak rather than clearly valuable.
- The main problem is not "monolith versus microservices." The main problem is that some existing boundaries are under-hardened and under-owned.

#### Strongest options and rejected alternatives

- Recommended:
  - do prerequisite cleanup first
  - keep checkout mostly intact for now
  - decouple recommendations from the critical storefront render path more aggressively
  - clarify data and operational ownership around `catalog-api` and `order-management`
- Rejected alternative:
  - splitting checkout further now
  - reason: it would increase whole-system complexity before current ownership, dependency, and data-boundary issues are under control

#### Boundary and data ownership concerns

- `catalog-api` is not fully autonomous because storage operations sit partly outside the owning application team.
- `order-management` has blurred service ownership because application behavior, data operations, and first-line incident response are split.
- Recommendations and pricing do not deserve the same operational treatment, but the current storefront flow still couples them too closely.

#### Recommended next architecture step

- Recommendation:
  - do not split checkout further yet
  - harden the existing hot paths first
  - treat recommendations as lower-criticality and loosen their coupling to the storefront render path
  - reduce shared operational control over service-owned data where practical
- Confidence:
  - medium-high based on the sample docs
- Prerequisites:
  - clearer ownership mapping
  - explicit dependency criticality
  - better hot-path degradation policy

### Comparison to expected findings

Matched well:
- current service boundaries are mixed quality
- further checkout splitting is probably not the right immediate move
- shared operational control weakens claimed service autonomy
- recommendations likely deserves looser coupling and lower operational criticality than pricing

Quality notes:
- The strongest useful behavior was explicit rejection of the "split checkout more" instinct.
- The smoke test exposed that the original entrypoint output shape did not clearly ask for option comparison or prerequisites, so that was improved.

## Improvements made because of the smoke test

Updated:
- `.claude/skills/assess-availability/SKILL.md`
- `.claude/skills/service-architecture/SKILL.md`

Changes:
- availability output shape now explicitly asks for evidence, inferences, unknowns, and now/next/later sequencing
- service-architecture output shape now explicitly asks for strongest options, rejected alternatives, and prerequisites/confidence

## Result

The suite is now better aligned with how an experienced software architect evaluates tools:

- it surfaces real tradeoffs
- it distinguishes evidence from inference
- it prioritizes actions
- it avoids defaulting to fashionable architecture moves

This was a smoke test, not a formal benchmark. The next strong step would be to run the remaining focused skills against the same sample system and capture similar notes for ownership, tiers, SLA, and risk-management.
