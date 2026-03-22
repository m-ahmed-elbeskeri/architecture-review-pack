# Operations And Incidents

## Current Operational Posture

- There is no published service-tier map.
- There is no live internal SLA dashboard shared between teams.
- The company has templates for recovery and disaster recovery, but they are not consistently filled out.
- No formal Game Day has been run for this system in the last 12 months.
- Many operational decisions are made through Slack and tribal memory.

## Recent Incidents

### 2026-01-14: Pricing outage during catalog change

- Trigger: schema change rolled out before all pricing readers were compatible
- User impact: product-detail pages and checkout totals failed for 19 minutes
- Observed weakness: the storefront treated missing pricing as fatal instead of degraded

### 2026-02-03: Product images unavailable

- Trigger: `image-service` VM suffered repeated disk read errors
- User impact: broken product pages and lower conversion for 47 minutes
- Observed weakness: image delivery had no real redundancy and no CDN fallback

### 2026-02-26: Identity latency spike

- Trigger: `identity-service` latency rose above 800 ms during a shared platform deployment
- User impact: checkout timeouts and slow account-page loads
- Observed weakness: customer-critical paths had no useful local cache or graceful timeout strategy

## Known Monitoring Gaps

- teams monitor infrastructure health more consistently than customer-visible user journeys
- percentiles are discussed, but few explicit commitments are written down
- the company can usually tell when a service is broken, but not always when the end-user journey is degraded

## Recovery Confidence

- database backups exist, but failover steps are documented unevenly
- incident commanders know the key people, but the escalation chain is not always obvious to new responders
- management wants a simple risk matrix because current risks are scattered across tickets and incident postmortems
