# Availability Assessment

## Scope

- System or service: Availability review workflow repository, including local skill entrypoints, canonical skill definitions, shared workflow guidance, and specialist agent definitions
- Review date: 2026-03-21
- Reviewer: Codex
- Observation window: Repository contents as inspected on 2026-03-21; no runtime telemetry, incident history, or uptime window is stored in-repo

## Customer-Visible Path

The intended user journey is:

1. A runtime invokes a project-local entrypoint in `.claude/skills/` or `.claude/skills/`.
2. That entrypoint loads the canonical `assess-availability` skill and shared workflow XML.
3. The workflow directs the reviewer to shared references and specialist agent definitions under `.claude/`.
4. The review produces a reusable artifact under `.architecture/`.

## Evidence Base

- Positive evidence: the repository has a clear orchestrator, specialist routing, reusable templates, and duplicated runtime entrypoints for Claude-style and agent-style runtimes
- Missing evidence: no measured SLIs, SLOs, synthetic checks, alerts, dashboards, incident records, recovery drill reports, service tier artifacts, SLA artifacts, or live risk matrix entries were present outside templates
- Key inference: this repository is operationally well-structured as a review framework, but its own customer-visible availability is unmeasured and therefore unproven

## Availability Snapshot

- Reported or observed availability: Unknown for customer-visible use; there is no observation window or telemetry that would support a real uptime claim
- Target or expectation: Implicit expectation of high availability for an internal architecture-review workflow, but no explicit target is defined
- Downtime budget: Not defined
- Key assumptions:
  - Local relative paths continue to resolve correctly across the canonical `.claude/skills/` tree, `.claude/agents/`, and `.claude/availability-workflow/`
  - The runtime can read Markdown and XML assets without compatibility drift
  - Users will discover broken entrypoints or missing assets manually because the repository shows no automated health signal

## Highest-Risk Findings

1. The workflow has no observable customer-visible health signal. The repository contains guidance for measuring availability, but no actual SLI/SLO, synthetic invocation, alerting hook, dashboard note, or uptime record for the workflow itself. That means the first indication of failure is likely a user hitting a broken review path.
2. The duplicated runtime entrypoints are not independent. Both `.claude/skills/assess-availability/SKILL.md` and `.claude/skills/assess-availability/SKILL.md` point back to the same canonical skill and workflow files. This is helpful for consistency, but it is false independence from a resilience perspective because one path or asset break can disable both entrypoints.
3. Trust and response posture are undocumented in operational form. The repository ships templates for service tiers, internal SLAs, risk matrices, recovery plans, and Game Days, but no live artifacts. That leaves no explicit statement of workflow criticality, no commitment for response time or success rate, and no ranked risk register for maintaining the system.

## Review Dimensions

| Dimension | Status | Key note |
| --- | --- | --- |
| Observability | Weak | No measured customer-visible signal, alert, synthetic check, or observation window for the workflow itself |
| Resilience | Partial | Dual entrypoints exist, but both rely on the same canonical files and shared repository structure |
| Service failure handling | Partial | The documentation strongly describes graceful degradation and dependency review, but the workflow itself has no saved dependency DAG, smoke test, or compatibility validation for broken references |
| Service tiers | Missing | No tier assignment exists for the workflow or its dependencies outside templates |
| Internal SLAs | Missing | No explicit latency, success-rate, or availability commitment is defined or monitored |
| Risk posture | Weak | Risk-management guidance is present, but no live risk matrix, recovery plan, or rehearsal evidence exists |

## Recommended Improvements

1. Define the minimum operational contract for this workflow. Assign a service tier, choose one small SLO set for successful invocation and artifact production, and record where those measures will come from.
2. Add a customer-visible smoke test for each entrypoint. The highest-leverage check is a lightweight validation that both runtime entrypoints can resolve the canonical skill, shared workflow XML, specialist agent directory, and report output path.
3. Convert templates into live operations artifacts. Start with `.architecture/risk-matrix.md`, `.architecture/internal-slas.md`, and `.architecture/game-day-plan.md`, then run a simple failure exercise around broken relative paths or missing shared assets.

## Supporting Artifacts

- Baseline assessment: `.architecture/availability-assessment.md`
- No other live availability artifacts were present at review time; only templates exist under `.claude/templates/`
