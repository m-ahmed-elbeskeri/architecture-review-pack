# Availability Review Workflow

Project-local runtime assets now live under:

- `.claude/skills/`
- `.claude/agents/`

Canonical editable skill definitions now live under `.claude/skills/`:

- `.claude/skills/assess-availability/`
- `.claude/skills/service-architecture/`
- `.claude/skills/assess-services/`
- `.claude/skills/assess-service-ownership/`
- `.claude/skills/assess-service-tiers/`
- `.claude/skills/sla/`
- `.claude/skills/risk-management/`

Use the repository's custom agents for availability-oriented work when supported.

Primary entry point:

- `.claude/agents/availability-review-orchestrator.agent.md`

Shared references:

- `.claude/availability-workflow/workflow.md`
- `.claude/availability-workflow/contracts.md`
- `.claude/availability-workflow/xml-templates.md`
- `.claude/availability-workflow/resiliency-checks.md`
- `.claude/availability-workflow/service-architecture-checks.md`
- `.claude/availability-workflow/data-architecture-checks.md`
- `.claude/availability-workflow/service-failure-checks.md`
- `.claude/availability-workflow/stosa-checks.md`
- `.claude/availability-workflow/service-tier-checks.md`
- `.claude/availability-workflow/sla-checks.md`
- `.claude/availability-workflow/risk-management-checks.md`

Template sources for generated artifacts live under:

- `.claude/templates/`

Development fixtures and prompt examples live under:

- `.claude/examples/`
- `.claude/skills/README.md`
- `.claude/templates/README.md`
- `.claude/guides/architect-quality-bar.md`

Generated project artifacts should be written to:

- `.architecture/`

Recommended flow:

1. Plan the review.
2. Check the plan.
3. Run focused specialist reviews.
4. Synthesize the findings.
5. Verify the output against the original goal.

Core principles:

- Measure customer-visible availability, not just host uptime.
- Planned outages still count unless the task explicitly says otherwise.
- Small dependencies can create large outages when they sit on the hot path.
- Prefer graceful degradation, repeatable changes, and clear rollback paths.
- Prefer load-on-demand references over bloated inline prompts.
- Check whether redundancy still works during upgrades, failover, and shared failure-domain events.
- Check whether service splits reduce local complexity without making the whole system harder to operate.
- Check whether data is localized to the service that owns it and whether partitioning is actually necessary.
- Check whether dependency failures stay local or cascade, and save complex DAG reviews under `.architecture/` when useful.
- Check whether each service has one accountable team and save ownership tracking artifacts under `.architecture/` when useful.
- Check whether tier labels reflect real business impact and save tier artifacts under `.architecture/` when useful.
- Check whether internal service commitments are realistic and monitored, and save SLA artifacts under `.architecture/` when useful.
- Check whether top risks are explicitly tracked, prioritized, and paired with mitigations or recovery plans, and save those artifacts under `.architecture/` when useful.
