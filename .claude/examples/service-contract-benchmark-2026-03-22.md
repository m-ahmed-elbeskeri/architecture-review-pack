# Service Contract Benchmark

## Scope

- Date: 2026-03-22
- Skill under evaluation: `service-contract`
- Baseline: historical split workflow using `assess-service-ownership` plus `sla`
- Comparison basis:
  - `.claude/examples/smoke-test-round-2-2026-03-22.md`
  - `.claude/examples/service-contract-smoke-test-2026-03-22.md`
  - `.claude/guides/architect-quality-bar.md`

This is a qualitative benchmark using the package's own architect-quality rubric. It is not a token/time benchmark and it is not based on independent runtime executions.

## Scoring Model

Scale:
- 1 = weak
- 3 = adequate
- 5 = strong

Criteria are based on the architect-quality bar:
- decision usefulness
- evidence and uncertainty handling
- business and operational realism
- prioritization and sequencing
- tradeoff clarity
- artifact discipline and cohesion

## Benchmark Table

| Criterion | Split baseline: ownership + SLA | Merged `service-contract` | Delta | Why the merged skill scored differently |
| --- | ---: | ---: | ---: | --- |
| Decision usefulness | 3.5 | 4.5 | +1.0 | The merged skill produces one contract conversation instead of forcing the architect to combine two adjacent outputs mentally. |
| Evidence and uncertainty handling | 3.0 | 4.0 | +1.0 | The merged skill makes assumptions and contract gaps easier to surface in one place, though there is still room to make evidence/inference separation even more explicit. |
| Business and operational realism | 4.0 | 5.0 | +1.0 | Ownership, consumers, support, escalation, and commitments are treated as one operating model rather than separate topics. |
| Prioritization and sequencing | 4.0 | 4.5 | +0.5 | Both models sequence actions, but the merged skill ties those actions directly to contract repair. |
| Tradeoff clarity | 3.0 | 4.5 | +1.5 | The merged skill is better at showing why a small commitment set is preferable to a broad decorative catalog and why ambiguous support models weaken trust. |
| Artifact discipline and cohesion | 2.5 | 5.0 | +2.5 | One primary service-contract artifact model is more useful than splitting the primary output across ownership and SLA artifacts. |

## Aggregate View

- Split baseline average: 3.3 / 5
- Merged `service-contract` average: 4.6 / 5
- Net improvement: +1.3 / 5

## Expected-Finding Coverage

The merged skill preserved coverage of the important themes from the sample system:

- split ownership in `catalog-api`
- blurred accountability in `order-management`
- shared-team help masking incomplete ownership
- preference for a small commitment set around identity, pricing, checkout latency, and order creation
- warning that monitoring maturity is too weak for a broad commitment catalog

Coverage was not reduced by the merge. The quality of synthesis improved.

## Main Benchmark Conclusion

`service-contract` is a better top-level skill than the previous split because it matches how experienced architects usually reason:

- one accountable owner
- explicit consumers
- clear criticality assumptions
- a small set of meaningful commitments
- a support and escalation model that makes those commitments believable

The split baseline could still be useful for deep supporting analysis, but it was weaker as the primary interface.

## Remaining Weakness

The benchmark also shows one remaining improvement opportunity:

- the merged skill should become even more explicit about separating direct evidence from inference when the input repository is incomplete

That is now the clearest next quality upgrade if the suite keeps evolving.
