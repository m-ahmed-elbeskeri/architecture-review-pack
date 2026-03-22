# Eval Prompts

These prompts are intended for developing and regression-testing the skill suite against the bundled sample system.

## `assess-availability`

Use `assess-availability` from `.claude/skills/assess-availability/` on the docs in `.claude/examples/ecommerce-modernized/`. Assess the real availability posture of the storefront and checkout path, ask only the missing questions that materially change the answer, and produce a reusable report path under `.architecture/availability-assessment.md`.

## `service-architecture`

Use `service-architecture` from `.claude/skills/service-architecture/` on `.claude/examples/ecommerce-modernized/`. Assess whether the current service boundaries make sense, which boundaries are real versus premature, and whether the shared data flows are making the architecture harder to operate.

## `assess-services`

Use `assess-services` from `.claude/skills/assess-services/` on `.claude/examples/ecommerce-modernized/`. Focus on the product-detail and checkout hot paths, identify the highest-risk cascades, and recommend graceful degradation behavior instead of page-wide failure.

## `assess-service-ownership`

Use `assess-service-ownership` from `.claude/skills/assess-service-ownership/` on `.claude/examples/ecommerce-modernized/`. Review ownership clarity using STOSA, flag where responsibility is split across teams in unhealthy ways, and recommend the smallest ownership changes that improve accountability.

## `assess-service-tiers`

Use `assess-service-tiers` from `.claude/skills/assess-service-tiers/` on `.claude/examples/ecommerce-modernized/`. Assign service tiers, identify critical versus noncritical dependencies, and explain where higher-tier services need to keep operating through lower-tier failures.

## `sla`

Use `sla` from `.claude/skills/sla/` on `.claude/examples/ecommerce-modernized/`. Propose a small, realistic set of internal SLAs for the customer-visible hot paths, explain any missing monitoring assumptions, and save reusable SLA artifacts only if they would genuinely help teams coordinate.

## `risk-management`

Use `risk-management` from `.claude/skills/risk-management/` on `.claude/examples/ecommerce-modernized/`. Build a practical risk matrix, identify the worst offenders by likelihood and severity, and recommend both a mitigation plan and one Game Day exercise worth running next.
