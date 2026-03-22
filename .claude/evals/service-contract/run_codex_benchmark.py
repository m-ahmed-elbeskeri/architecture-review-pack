from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any


@dataclass
class RunResult:
    output: str
    elapsed_seconds: float
    total_tokens: int | None
    input_tokens: int | None
    output_tokens: int | None
    raw_lines: list[str]


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def build_with_skill_prompt(
    skill_md: str,
    workflow_xml: str,
    ownership_ref: str,
    sla_ref: str,
    yaml_template: str | None,
    report_template: str | None,
    matrix_template: str | None,
    task_prompt: str,
    docs: list[tuple[str, str]],
) -> str:
    parts = [
        "You are being benchmarked in Codex.",
        "Apply the following local skill bundle to the task exactly as instructions, but do not write files and do not read any files outside the materials provided inline.",
        "<SKILL_MD>",
        skill_md,
        "</SKILL_MD>",
        "<WORKFLOW_XML>",
        workflow_xml,
        "</WORKFLOW_XML>",
        "<REFERENCE_SERVICE_OWNERSHIP_STOSA>",
        ownership_ref,
        "</REFERENCE_SERVICE_OWNERSHIP_STOSA>",
        "<REFERENCE_SERVICE_LEVEL_AGREEMENTS>",
        sla_ref,
        "</REFERENCE_SERVICE_LEVEL_AGREEMENTS>",
        "Task:",
        task_prompt,
        "Input documents:",
    ]
    if yaml_template:
        parts.extend(
            [
                "<TEMPLATE_SERVICE_CONTRACT_YAML>",
                yaml_template,
                "</TEMPLATE_SERVICE_CONTRACT_YAML>",
            ]
        )
    if report_template:
        parts.extend(
            [
                "<TEMPLATE_SERVICE_CONTRACT_REPORT>",
                report_template,
                "</TEMPLATE_SERVICE_CONTRACT_REPORT>",
            ]
        )
    if matrix_template:
        parts.extend(
            [
                "<TEMPLATE_SERVICE_CONTRACT_MATRIX>",
                matrix_template,
                "</TEMPLATE_SERVICE_CONTRACT_MATRIX>",
            ]
        )
    for rel_path, content in docs:
        parts.extend([f"### {rel_path}", content])
    parts.extend(
        [
            "Requirements:",
            "- Use only the materials provided inline.",
            "- Do not write files.",
            "- Do not use tools unless absolutely necessary.",
            "- Return only the final review.",
        ]
    )
    return "\n\n".join(parts)


def build_baseline_prompt(task_prompt: str, docs: list[tuple[str, str]]) -> str:
    parts = [
        "You are being benchmarked in Codex.",
        "Solve the task using only the inline materials provided. Do not write files.",
        "Task:",
        task_prompt,
        "Input documents:",
    ]
    for rel_path, content in docs:
        parts.extend([f"### {rel_path}", content])
    parts.extend(
        [
            "Requirements:",
            "- Use only the materials provided inline.",
            "- Do not write files.",
            "- Do not use tools unless absolutely necessary.",
            "- Return only the final review.",
        ]
    )
    return "\n\n".join(parts)


def resolve_codex_command() -> list[str]:
    candidates = [
        shutil.which("codex.cmd"),
        shutil.which("codex.exe"),
        shutil.which("codex"),
    ]
    for candidate in candidates:
        if candidate:
            return [candidate]
    raise RuntimeError("Could not find a runnable Codex executable (expected codex.cmd or codex.exe on PATH).")


def run_codex(prompt: str, repo_root: Path, model: str) -> RunResult:
    cmd = [
        *resolve_codex_command(),
        "exec",
        "--json",
        "-C",
        str(repo_root),
        "-s",
        "read-only",
        "-m",
        model,
        "-c",
        'model_reasoning_effort="high"',
        "-",
    ]
    started = time.perf_counter()
    completed = subprocess.run(
        cmd,
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    elapsed = time.perf_counter() - started
    if completed.returncode != 0:
        raise RuntimeError(f"codex exec failed ({completed.returncode}): {completed.stderr.strip()}")

    lines = [line for line in completed.stdout.splitlines() if line.strip()]
    messages: list[str] = []
    token_count: dict[str, Any] | None = None

    for line in lines:
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg = data.get("msg")
        if isinstance(msg, dict):
            msg_type = msg.get("type")
            if msg_type == "agent_message":
                messages.append(str(msg.get("message", "")))
            elif msg_type == "token_count":
                token_count = msg

    return RunResult(
        output="\n".join(m.strip() for m in messages if m.strip()),
        elapsed_seconds=elapsed,
        total_tokens=token_count.get("total_tokens") if token_count else None,
        input_tokens=token_count.get("input_tokens") if token_count else None,
        output_tokens=token_count.get("output_tokens") if token_count else None,
        raw_lines=lines,
    )


def grade_output(output: str, checks: list[dict[str, Any]]) -> dict[str, Any]:
    lowered = output.lower()
    results = []
    passed = 0
    for check in checks:
        terms = [term.lower() for term in check.get("any", [])]
        match = next((term for term in terms if term in lowered), None)
        ok = match is not None
        if ok:
            passed += 1
        results.append(
            {
                "name": check["name"],
                "passed": ok,
                "evidence": match or "",
            }
        )
    total = len(results)
    return {
        "passed": passed,
        "total": total,
        "pass_rate": round(passed / total, 4) if total else 0.0,
        "checks": results,
    }


def save_json(path: Path, data: Any) -> None:
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def save_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="gpt-5.4")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[3]
    harness_dir = Path(__file__).resolve().parent
    results_root = harness_dir / "results"
    run_dir = results_root / datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir.mkdir(parents=True, exist_ok=True)

    eval_spec = json.loads(load_text(harness_dir / "evals.json"))

    skill_dir = repo_root / ".claude" / "skills" / "service-contract"
    skill_md = load_text(skill_dir / "SKILL.md")
    workflow_xml = load_text(skill_dir / "references" / "workflow.xml")
    ownership_ref = load_text(skill_dir / "references" / "service-ownership-stosa.md")
    sla_ref = load_text(skill_dir / "references" / "service-level-agreements.md")
    yaml_template = load_text(repo_root / ".claude" / "templates" / "service-contract.yaml")
    report_template = load_text(repo_root / ".claude" / "templates" / "service-contract-report.md")
    matrix_template = load_text(repo_root / ".claude" / "templates" / "service-contract-matrix.md")

    summary: dict[str, Any] = {
        "date": datetime.now().isoformat(),
        "runtime": "codex",
        "model": args.model,
        "skill": eval_spec["skill_name"],
        "results": [],
    }

    for eval_item in eval_spec["evals"]:
        eval_dir = run_dir / eval_item["id"]
        with_dir = eval_dir / "with_skill"
        baseline_dir = eval_dir / "baseline"
        with_dir.mkdir(parents=True, exist_ok=True)
        baseline_dir.mkdir(parents=True, exist_ok=True)

        docs: list[tuple[str, str]] = []
        for rel in eval_item["inputs"]:
            docs.append((rel, load_text(repo_root / rel)))

        artifact_mode = eval_item.get("artifact_mode", "yaml_report")
        selected_yaml_template = yaml_template if artifact_mode == "yaml_report" else None
        selected_matrix_template = matrix_template if artifact_mode == "matrix_report" else None
        selected_report_template = report_template

        with_prompt = build_with_skill_prompt(
            skill_md,
            workflow_xml,
            ownership_ref,
            sla_ref,
            selected_yaml_template,
            selected_report_template,
            selected_matrix_template,
            eval_item["prompt"],
            docs,
        )
        baseline_prompt = build_baseline_prompt(eval_item["prompt"], docs)

        save_text(with_dir / "prompt.txt", with_prompt)
        save_text(baseline_dir / "prompt.txt", baseline_prompt)

        with_result = run_codex(with_prompt, repo_root, args.model)
        baseline_result = run_codex(baseline_prompt, repo_root, args.model)

        save_text(with_dir / "output.txt", with_result.output)
        save_text(baseline_dir / "output.txt", baseline_result.output)
        save_text(with_dir / "raw.jsonl", "\n".join(with_result.raw_lines) + "\n")
        save_text(baseline_dir / "raw.jsonl", "\n".join(baseline_result.raw_lines) + "\n")

        with_metrics = {
            "elapsed_seconds": round(with_result.elapsed_seconds, 3),
            "total_tokens": with_result.total_tokens,
            "input_tokens": with_result.input_tokens,
            "output_tokens": with_result.output_tokens,
        }
        baseline_metrics = {
            "elapsed_seconds": round(baseline_result.elapsed_seconds, 3),
            "total_tokens": baseline_result.total_tokens,
            "input_tokens": baseline_result.input_tokens,
            "output_tokens": baseline_result.output_tokens,
        }
        save_json(with_dir / "metrics.json", with_metrics)
        save_json(baseline_dir / "metrics.json", baseline_metrics)

        with_grade = grade_output(with_result.output, eval_item["checks"])
        baseline_grade = grade_output(baseline_result.output, eval_item["checks"])
        save_json(with_dir / "grading.json", with_grade)
        save_json(baseline_dir / "grading.json", baseline_grade)

        summary["results"].append(
            {
                "eval_id": eval_item["id"],
                "prompt": eval_item["prompt"],
                "with_skill": {
                    "metrics": with_metrics,
                    "grading": with_grade,
                },
                "baseline": {
                    "metrics": baseline_metrics,
                    "grading": baseline_grade,
                },
            }
        )

    def avg(values: list[float]) -> float:
        return round(sum(values) / len(values), 3) if values else 0.0

    with_pass_rates = [r["with_skill"]["grading"]["pass_rate"] for r in summary["results"]]
    baseline_pass_rates = [r["baseline"]["grading"]["pass_rate"] for r in summary["results"]]
    with_tokens = [r["with_skill"]["metrics"]["total_tokens"] or 0 for r in summary["results"]]
    baseline_tokens = [r["baseline"]["metrics"]["total_tokens"] or 0 for r in summary["results"]]
    with_durations = [r["with_skill"]["metrics"]["elapsed_seconds"] for r in summary["results"]]
    baseline_durations = [r["baseline"]["metrics"]["elapsed_seconds"] for r in summary["results"]]

    summary["aggregate"] = {
        "with_skill": {
            "avg_pass_rate": avg(with_pass_rates),
            "avg_total_tokens": avg(with_tokens),
            "avg_elapsed_seconds": avg(with_durations),
        },
        "baseline": {
            "avg_pass_rate": avg(baseline_pass_rates),
            "avg_total_tokens": avg(baseline_tokens),
            "avg_elapsed_seconds": avg(baseline_durations),
        },
    }

    benchmark_json = run_dir / "benchmark.json"
    save_json(benchmark_json, summary)

    lines = [
        "# Service Contract Codex Benchmark",
        "",
        f"- Model: `{args.model}`",
        f"- Runtime: `codex exec`",
        f"- Run directory: `{run_dir.relative_to(repo_root)}`",
        "",
        "## Aggregate",
        "",
        f"- With skill avg pass rate: `{summary['aggregate']['with_skill']['avg_pass_rate']}`",
        f"- Baseline avg pass rate: `{summary['aggregate']['baseline']['avg_pass_rate']}`",
        f"- With skill avg total tokens: `{summary['aggregate']['with_skill']['avg_total_tokens']}`",
        f"- Baseline avg total tokens: `{summary['aggregate']['baseline']['avg_total_tokens']}`",
        f"- With skill avg elapsed seconds: `{summary['aggregate']['with_skill']['avg_elapsed_seconds']}`",
        f"- Baseline avg elapsed seconds: `{summary['aggregate']['baseline']['avg_elapsed_seconds']}`",
        "",
        "## Per Eval",
        "",
    ]
    for result in summary["results"]:
        lines.extend(
            [
                f"### `{result['eval_id']}`",
                "",
                f"- With skill pass rate: `{result['with_skill']['grading']['pass_rate']}`",
                f"- Baseline pass rate: `{result['baseline']['grading']['pass_rate']}`",
                f"- With skill tokens: `{result['with_skill']['metrics']['total_tokens']}`",
                f"- Baseline tokens: `{result['baseline']['metrics']['total_tokens']}`",
                f"- With skill elapsed: `{result['with_skill']['metrics']['elapsed_seconds']}`",
                f"- Baseline elapsed: `{result['baseline']['metrics']['elapsed_seconds']}`",
                "",
            ]
        )

    benchmark_md = run_dir / "benchmark.md"
    save_text(benchmark_md, "\n".join(lines) + "\n")

    shutil.copyfile(benchmark_json, results_root / "latest-benchmark.json")
    shutil.copyfile(benchmark_md, results_root / "latest-benchmark.md")

    print(f"Wrote benchmark to {benchmark_json}")
    print(f"Wrote benchmark to {benchmark_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
