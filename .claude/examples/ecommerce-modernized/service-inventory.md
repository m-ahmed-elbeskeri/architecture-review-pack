# Service Inventory

## Teams

- Commerce Experience: storefront web application and frontend delivery
- Commerce Core: checkout, order management, and pricing logic
- Platform Identity: login, session, and permission services
- Data Platform: catalog storage, reporting jobs, and shared database administration
- SRE: production operations, incident coordination, and parts of observability

## Services

### `storefront-web`

- Purpose: renders category, product-detail, cart, and account pages
- Team: Commerce Experience
- Hot dependencies:
  - `identity-service`
  - `permission-service`
  - `catalog-api`
  - `pricing-shipping-service`
  - `image-service`
  - `recommendations-api`

### `checkout-api`

- Purpose: confirms carts, calculates totals, and submits orders
- Team: Commerce Core
- Hot dependencies:
  - `identity-service`
  - `permission-service`
  - `pricing-shipping-service`
  - `payment-gateway`
  - `order-management`

### `identity-service`

- Purpose: login, token validation, and session lookups
- Team: Platform Identity
- Notes: shared across multiple company products

### `permission-service`

- Purpose: capability checks and role-based feature access
- Team: Platform Identity
- Notes: synchronous checks on storefront account pages and checkout

### `catalog-api`

- Purpose: product descriptions, category membership, and stock metadata
- Team: Commerce Core for API code, Data Platform for storage operations
- Notes: reads from a shared catalog database

### `pricing-shipping-service`

- Purpose: current product price, discount rules, and shipping estimates
- Team: Commerce Core
- Notes: pulls data from `catalog-api` and a shipping-rate table

### `image-service`

- Purpose: product image lookup and delivery
- Team: Commerce Experience
- Notes: currently hosted from a single VM with attached disk; not on a CDN yet

### `recommendations-api`

- Purpose: upsell and related-product recommendations
- Team: Commerce Experience
- Notes: known to be flaky under traffic spikes

### `order-management`

- Purpose: authoritative order record, status, and downstream fulfillment events
- Team: Commerce Core
- Notes: application code owned by Commerce Core, primary database administered by Data Platform, on-call escalation often lands with SRE first

### `warehouse-fulfillment`

- Purpose: pick, pack, and shipment orchestration
- Team: Operations Integrations
- Notes: important to the business but not usually directly customer-visible during a brief outage

### `weekly-reporting`

- Purpose: revenue summaries, finance exports, and internal operational reports
- Team: Data Platform
- Notes: consumes order and catalog data asynchronously

## Hot Paths

### Product-detail page

`storefront-web -> identity-service -> permission-service -> catalog-api -> pricing-shipping-service -> image-service -> recommendations-api`

Current behavior:

- Missing price often causes the whole page request to fail
- Missing recommendations should not block, but currently adds latency to page rendering
- Missing images significantly reduce conversion

### Checkout

`storefront-web -> checkout-api -> identity-service -> permission-service -> pricing-shipping-service -> payment-gateway -> order-management`

Current behavior:

- `checkout-api` waits synchronously for identity, permissions, pricing, payment authorization, and order creation
- there is no degraded checkout mode if `pricing-shipping-service` is unavailable
- a slow `identity-service` frequently causes user-visible checkout timeouts
