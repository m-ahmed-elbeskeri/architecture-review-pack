# Smoke Test Review Round 2

Historical note: this smoke-test pass predates the merge of `assess-service-ownership` and `sla` into `service-contract`.

## Scope

- Date: 2026-03-22
- Goal: extend the architect-grade smoke-test pass to the remaining focused skills
- Skills exercised:
  - `assess-service-ownership`
  - `assess-service-tiers`
  - `sla`
  - `risk-management`

This was a design-oriented smoke test against the bundled sample docs, not a runtime benchmark.

## Test 3: `assess-service-ownership`

### Simulated output summary

#### STOSA snapshot

- Ownership quality is mixed.
- Some services appear clearly owned at the code level, but several important services are only partially owned end to end.

#### Ownership-state classification and assumptions

- Clear:
  - `storefront-web`
  - `pricing-shipping-service`
  - `recommendations-api`
- Partial:
  - `image-service`
- Structurally split:
  - `catalog-api`
  - `order-management`
- Assumptions:
  - Data Platform is performing meaningful operational duties rather than only platform maintenance
  - SRE is acting as first responder for some incidents because service ownership is blurred, not merely because SRE provides incident coordination tooling

#### Ownership gaps and accountability risks

- `catalog-api` has split ownership between application behavior and storage operations.
- `order-management` shows blurred accountability across Commerce Core, Data Platform, and SRE.
- Shared-team help appears to be masking incomplete end-to-end service ownership in some customer-critical areas.

#### Recommended fixes

- Now:
  - create a service-ownership matrix for customer-critical services
  - assign one accountable owner for `catalog-api` and `order-management`
- Next:
  - make incident, deploy, rollback, and schema-accountability expectations explicit
- Track:
  - whether platform/SRE participation is support capability or hidden ownership substitution

### Comparison to expected findings

Matched well:
- split ownership in `catalog-api`
- blurred accountability in `order-management`
- shared-team help masking incomplete ownership

Quality notes:
- This skill is strongest when it classifies ownership state instead of only saying "ownership unclear."
- The entrypoint needed better sequencing and assumptions in its default shape, so that was improved.

## Test 4: `assess-service-tiers`

### Simulated output summary

#### Tier snapshot with rationale

- Tier 1:
  - `storefront-web`
  - `checkout-api`
  - `identity-service`
  - `permission-service`
  - `order-management`
- Tier 2:
  - `pricing-shipping-service`
  - `catalog-api`
  - `image-service`
  - `warehouse-fulfillment`
- Tier 3:
  - `recommendations-api`
- Tier 4:
  - `weekly-reporting`

Rationale:
- checkout and order acceptance are the most business-critical customer-visible paths
- identity and permissions materially affect Tier 1 journeys
- recommendations is helpful but should not block primary customer journeys

#### Highest-risk critical dependencies and tier mismatches

- `storefront-web` is a Tier 1 path that is still too exposed to Tier 2 pricing and image failures and Tier 3 recommendations behavior.
- `checkout-api` is a Tier 1 path that depends heavily on Tier 1 identity/permissions and Tier 2 pricing behavior without useful graceful handling.

#### Graceful-degradation and response-urgency priorities

- Recommendations should degrade silently or be removed from the page render path.
- Pricing failures on product-detail pages need last-known-good or clearly degraded behavior.
- Image delivery needs stronger resilience because a nominally lower-tier dependency still has meaningful conversion impact.
- Tier 1 incidents should trigger immediate response; Tier 3 and Tier 4 issues rarely justify the same urgency.

### Comparison to expected findings

Matched well:
- checkout and order acceptance treated as top-critical
- identity/permission recognized as material to Tier 1 journeys
- recommendations not treated as equally critical
- lower-tier dependencies not allowed to take down higher-tier journeys without deliberate handling

Quality notes:
- The useful step here is connecting labels to response urgency and graceful handling, not merely assigning numbers.
- The entrypoint now reflects that more explicitly.

## Test 5: `sla`

### Simulated output summary

#### SLA snapshot

- The system should use a small SLA set, not a broad decorative one.
- The most useful commitments would center on identity, pricing, checkout latency, and order creation.

#### Candidate targets and intentionally omitted commitments

- Candidate targets:
  - identity validation latency and availability for checkout-critical flows
  - pricing lookup latency/availability for customer-visible hot paths
  - checkout end-to-end latency percentile target
  - order creation success/availability target
- Intentionally omitted for now:
  - large recommendation-service SLA sets
  - weekly-reporting commitments
  - highly granular vanity metrics with no clear consumer

#### Unrealistic or missing commitments

- There is no live internal SLA dashboard shared between teams.
- The monitoring posture is not yet strong enough to support a large SLA catalog.
- Any commitment broader than a small core set would likely outpace current measurement confidence.

#### Monitoring, dashboard, and negotiation gaps

- Percentiles are discussed, but few explicit commitments are written down.
- Customer-visible journey degradation is not measured as well as infrastructure health.
- Teams need shared negotiation around which consumers actually rely on which targets.

### Comparison to expected findings

Matched well:
- small SLA set preferred over decorative breadth
- monitoring maturity too weak for an overly broad set
- consumer-driven commitments favored over vanity metrics

Quality notes:
- The skill should explicitly say what it is *not* including; otherwise it still risks bloated SLA output.
- The entrypoint now asks for omitted commitments and negotiation gaps directly.

## Test 6: `risk-management`

### Simulated output summary

#### Risk snapshot

- The system has several meaningful risks already visible in recent incidents.
- The most important risks are concentrated on customer-visible hot paths and on a few high-severity infrastructure/data weaknesses.

#### Highest-priority risks by likelihood and severity

- High likelihood / high severity:
  - pricing failure on product-detail and checkout hot paths
  - identity latency causing checkout degradation
- High likelihood / medium-high severity:
  - image-service single-VM fragility
- Low likelihood / high severity:
  - order-data concentration on one primary relational database
- Medium likelihood / medium-high severity:
  - ownership ambiguity slowing diagnosis and recovery

#### Fix / mitigate / rehearse / accept recommendations

- Fix now:
  - pricing-driven all-or-nothing failure on product-detail and checkout paths
  - image-service single-VM dependence
- Mitigate next:
  - identity latency impact through timeout strategy, local caching, or better graceful handling
  - ownership ambiguity around key services
- Rehearse:
  - run a Game Day around identity latency or pricing-shipping failure
- Accept for now, but track:
  - some lower-severity internal reporting risks

#### Mitigation, rehearsal, and monitoring gaps

- Risk artifacts are not yet live even though the organization has clear signals that it needs them.
- Recovery confidence is more theoretical than exercised.
- Risk review is likely happening informally rather than through a living matrix tied to planning.

### Comparison to expected findings

Matched well:
- pricing, image fragility, identity effects, and order-data concentration surfaced as major risks
- mitigation distinguished from full removal
- a Game Day emerged as a strong recommendation

Quality notes:
- The skill is strongest when it forces a fix-versus-mitigate-versus-rehearse decision instead of stopping at a ranked list.
- The entrypoint now asks for that explicitly.

## Improvements made because of round 2

Updated:
- `.claude/skills/assess-service-ownership/SKILL.md`
- `.claude/skills/assess-service-tiers/SKILL.md`
- `.claude/skills/sla/SKILL.md`
- `.claude/skills/risk-management/SKILL.md`

Changes:
- ownership now asks for ownership-state classification, assumptions, and now/next/track sequencing
- tiers now asks for rationale, tier mismatches, and response urgency
- SLA now asks for omitted commitments and negotiation gaps
- risk now asks for explicit fix / mitigate / rehearse / accept guidance

## Result

Across both smoke-test rounds, the suite now behaves more like a senior-architect review pack than a generic prompt bundle:

- decisions are framed explicitly
- evidence and assumptions are easier to surface
- recommendations are sequenced
- alternatives and omissions are visible
- the outputs are more likely to support real planning conversations
