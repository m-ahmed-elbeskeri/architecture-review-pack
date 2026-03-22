# Example Systems And Prompt Fixtures

This folder exists to make the skill suite easier to test, improve, and demo.

## What Is Here

- `ecommerce-modernized/` is a realistic but intentionally imperfect sample system.
- `availability-assessment-example.md` is a sample review artifact.
- `eval-prompts.md` contains prompt fixtures that can be used to exercise each skill.
- `skill-suite-evals.json` contains a structured eval set for repeatable testing of the suite.
- `ecommerce-modernized/expected-findings.md` describes the kinds of findings strong runs should surface.
- `smoke-test-2026-03-22.md` captures one live architect-grade smoke-test pass and the improvements it triggered.
- `smoke-test-round-2-2026-03-22.md` is a historical smoke-test note from before the `service-contract` merge.
- `service-contract-smoke-test-2026-03-22.md` captures the first smoke-test note for the merged contract model.
- `service-contract-benchmark-2026-03-22.md` and `.json` benchmark the merged contract skill against the historical split baseline.

## How To Use The Examples

1. Pick a prompt from `eval-prompts.md`.
2. Point the selected skill at one of the sample-system folders.
3. Let the skill ask clarifying questions if the system docs leave meaningful gaps.
4. Compare the output to the known issues in the sample system and decide whether the skill found the right tradeoffs.

## Why These Examples Exist

The suite is meant to be dropped into other repositories, but maintainers still need something stable to evaluate against while evolving the prompts, workflows, templates, and agent handoffs. These example systems provide that stable footing without mixing fake data into live project outputs.
