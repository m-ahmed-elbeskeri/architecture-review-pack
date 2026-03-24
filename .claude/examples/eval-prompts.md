# Eval Prompts

These prompts are intended for developing and regression-testing the skill suite against the bundled sample system.

## `assess-availability`

Use `assess-availability` from `.claude/skills/assess-availability/` on the docs in `.claude/examples/ecommerce-modernized/`. Assess the real availability posture of the storefront and checkout path, ask only the missing questions that materially change the answer, and produce a reusable report path under `.architecture/availability-assessment.md`.

## `architect`

Use `architect` from `.claude/skills/architect/`. Inspect the current `.architecture/` state, tell the user what is missing or stale, and recommend the single best next architecture skill or command to run. If a fresh context window would help, say so explicitly.

## `discuss-architecture`

Use `discuss-architecture` from `.claude/skills/discuss-architecture/` on `.claude/examples/ecommerce-modernized/`. Assess whether the current service boundaries make sense, which boundaries are real versus premature, and whether the shared data flows are making the architecture harder to operate.

## `assess-services`

Use `assess-services` from `.claude/skills/assess-services/` on `.claude/examples/ecommerce-modernized/`. Focus on the product-detail and checkout hot paths, identify the highest-risk cascades, and recommend graceful degradation behavior instead of page-wide failure.

## `service-contract`

Use `service-contract` from `.claude/skills/service-contract/` on `.claude/examples/ecommerce-modernized/`. Define the operating contract for the most important services and return it in a professional project shape: `service-contract.yaml` for the machine-readable contract plus `service-contract-report.md` for the narrative review, confidence, and action plan.

## `assess-service-tiers`

Use `assess-service-tiers` from `.claude/skills/assess-service-tiers/` on `.claude/examples/ecommerce-modernized/`. Assign service tiers, identify critical versus noncritical dependencies, and explain where higher-tier services need to keep operating through lower-tier failures.

## `risk-management`

Use `risk-management` from `.claude/skills/risk-management/` on `.claude/examples/ecommerce-modernized/`. Build a practical risk matrix, identify the worst offenders by likelihood and severity, and recommend both a mitigation plan and one Game Day exercise worth running next.
