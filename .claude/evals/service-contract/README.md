# Service Contract Eval Harness

This harness benchmarks the `service-contract` skill in Codex.

It runs each eval prompt twice:

1. `with_skill`: Codex receives the service-contract skill bundle inline
2. `baseline`: Codex receives only the task and input documents

The runner captures:

- raw Codex JSONL output
- final answer text
- elapsed duration
- token counts
- programmatic grading results
- aggregate benchmark JSON and Markdown

The current evals are designed to test whether the skill produces:

- a project-ready `service-contract.yaml` draft for focused single-service review
- a companion `service-contract-report.md` recommendation
- stronger confidence, unknowns, and artifact discipline than the baseline

## Run

```powershell
python .claude/evals/service-contract/run_codex_benchmark.py
```

Outputs are written under:

```text
.claude/evals/service-contract/results/<timestamp>/
```

The latest benchmark summary is also copied to:

- `.claude/evals/service-contract/results/latest-benchmark.json`
- `.claude/evals/service-contract/results/latest-benchmark.md`

## Important Note

This is a real Codex runtime eval, but it is not a Claude auto-trigger benchmark.

Because Codex does not natively load `.claude/skills` the same way Claude Code does, the skill bundle is injected into the prompt for the `with_skill` run.
