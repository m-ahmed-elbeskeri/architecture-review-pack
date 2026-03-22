# Architecture Decisions

## Current Decisions

1. The company split pricing, recommendations, and image delivery out of the monolith quickly to improve team autonomy.
2. `catalog-api` and `order-management` still rely on databases operated partly outside the owning application teams.
3. Product images remain on a single VM because the migration to CDN-backed object storage was postponed twice.
4. Order data is stored on a single primary relational database with replicas used mainly for reads and reporting.

## Debt And Open Questions

### Boundary quality

- Some leaders want to split checkout further, but engineers are not convinced the current boundaries are healthy yet.
- Recommendations may not deserve the same operational treatment as pricing, but the code paths are not clearly separated in the storefront rendering flow.

### Data ownership

- Commerce Core owns order-management behavior, but Data Platform administers the underlying database platform and some backup procedures.
- Catalog data changes flow through multiple teams, creating coordination risk during schema changes.

### Risk reduction candidates

- Add cached or last-known-good pricing for product-detail pages
- move product images to CDN-backed object storage
- publish service tiers and service contracts for customer-visible paths
- create one living risk matrix for the team that owns the storefront and checkout journey
- run a Game Day around identity-service latency or pricing-shipping failure
