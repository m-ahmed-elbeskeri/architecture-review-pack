# Skill Suite

This folder contains the active Claude skill entrypoints for the availability and service-architecture review pack.

## Skills

### `assess-availability`
Use for end-to-end availability reviews that need to synthesize resilience, dependency behavior, tiers, SLAs, and risk posture into one assessment.

### `service-architecture`
Use for monolith-versus-services decisions, service boundaries, data ownership boundaries, and partitioning choices.

### `assess-services`
Use for dependency DAGs, cascading failures, circuit breakers, retries, graceful degradation, and fail-fast behavior.

### `assess-service-ownership`
Use for STOSA and ownership-accountability reviews: who owns code, deploys, data, monitoring, incidents, and support outcomes.

### `assess-service-tiers`
Use for assigning Tier 1/2/3/4 labels, checking dependency criticality, and deciding where graceful degradation is mandatory.

### `sla`
Use for internal service-level commitments, percentile targets, dependency trust assumptions, and dashboard-oriented SLA notes.

### `risk-management`
Use for risk matrices, mitigation plans, recovery planning, disaster recovery posture, Game Days, and reduced-risk design reviews.

## Development Notes

- Shared templates live in `../templates/`.
- Shared specialist agents live in `../agents/`.
- Shared workflow contracts live in `../availability-workflow/`.
- Development fixtures and prompt examples live in `../examples/`.

When improving the suite, start with a representative prompt from `../examples/eval-prompts.md` and a sample system under `../examples/`.
