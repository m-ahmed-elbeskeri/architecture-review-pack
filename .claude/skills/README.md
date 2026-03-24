# Skill Suite

For the practical user flow, value, and expected outputs, start with:

- `../README.md`

This folder contains the active Claude skill entrypoints for the availability and architecture review pack.

## Skills

### `architect`
Use as the top-level entrypoint when the user wants to know where to start, what to do next, or which saved architecture artifacts are missing or stale.

### `assess-availability`
Use for end-to-end availability reviews that need to synthesize resilience, dependency behavior, tiers, SLAs, and risk posture into one assessment.

### `discuss-architecture`
Use for monolith-versus-services decisions, service boundaries, data ownership boundaries, and partitioning choices.

### `assess-services`
Use for dependency DAGs, cascading failures, circuit breakers, retries, graceful degradation, and fail-fast behavior.

### `service-contract`
Use for the full operating contract of a service: accountable owner, primary consumers, criticality assumptions, support/on-call model, and the small set of internal commitments that make the service trustworthy. The primary project artifacts are a machine-readable `service-contract.yaml` and a companion `service-contract-report.md`.

### `assess-service-tiers`
Use for assigning Tier 1/2/3/4 labels, checking dependency criticality, and deciding where graceful degradation is mandatory.

### `risk-management`
Use for risk matrices, mitigation plans, recovery planning, disaster recovery posture, Game Days, and reduced-risk design reviews.

## Development Notes

- Shared templates live in `../templates/`.
- Shared specialist agents live in `../agents/`.
- Shared workflow contracts live in `../availability-workflow/`.
- Development fixtures and prompt examples live in `../examples/`.

When improving the suite, start with a representative prompt from `../examples/eval-prompts.md` and a sample system under `../examples/`.
