# Skill Suite Codex Benchmark

This harness runs real `codex exec` comparisons across the full architecture review suite.

It compares:
- `with_skill`: Codex with the local skill bundle injected inline
- `baseline`: Codex with only the task prompt and sample-system documents

The harness is intentionally simple:
- one or more evals per skill
- deterministic substring-based checks
- elapsed time and token capture from Codex JSON output

Primary files:
- `evals.json` - benchmark prompts and checks
- `run_codex_benchmark.py` - benchmark runner
- `results/` - timestamped run outputs plus `latest-benchmark.*`

Run:

```powershell
python .claude\evals\skill-suite\run_codex_benchmark.py
```

Optional model override:

```powershell
python .claude\evals\skill-suite\run_codex_benchmark.py --model gpt-5.4
```
