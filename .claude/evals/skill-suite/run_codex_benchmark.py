from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import time
from collections import defaultdict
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


TEXT_SUFFIXES = {".md", ".txt", ".xml", ".yaml", ".yml", ".mmd", ".py"}


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def save_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def save_json(path: Path, data: Any) -> None:
    save_text(path, json.dumps(data, indent=2))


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


def normalize_tag(name: str) -> str:
    return "".join(ch if ch.isalnum() else "_" for ch in name.upper()).strip("_")


def load_skill_bundle(skill_dir: Path) -> dict[str, str]:
    bundle: dict[str, str] = {}
    skill_md = skill_dir / "SKILL.md"
    if skill_md.exists():
        bundle["SKILL_MD"] = load_text(skill_md)

    references_dir = skill_dir / "references"
    if references_dir.exists():
        for path in sorted(references_dir.iterdir()):
            if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
                bundle[f"REFERENCE_{normalize_tag(path.name)}"] = load_text(path)

    scripts_dir = skill_dir / "scripts"
    if scripts_dir.exists():
        for path in sorted(scripts_dir.iterdir()):
            if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
                bundle[f"SCRIPT_{normalize_tag(path.name)}"] = load_text(path)

    return bundle


def build_with_skill_prompt(
    skill_name: str,
    bundle: dict[str, str],
    templates: list[tuple[str, str]],
    task_prompt: str,
    docs: list[tuple[str, str]],
) -> str:
    parts = [
        "You are being benchmarked in Codex.",
        f"Apply the following local skill bundle for `{skill_name}` exactly as instructions, but do not write files and do not read any files outside the materials provided inline.",
        "Simulate the final answer the user would receive when invoking that skill in a repo.",
    ]
    for tag, content in bundle.items():
        parts.extend([f"<{tag}>", content, f"</{tag}>"])
    for template_name, template_content in templates:
        tag = f"TEMPLATE_{normalize_tag(template_name)}"
        parts.extend([f"<{tag}>", template_content, f"</{tag}>"])
    parts.extend(["Task:", task_prompt, "Input documents:"])
    for rel_path, content in docs:
        parts.extend([f"### {rel_path}", content])
    parts.extend(
        [
            "Requirements:",
            "- Use only the materials provided inline.",
            "- Do not write files.",
            "- Do not read additional files.",
            "- Return only the final review.",
            "- If the skill would normally save an artifact, draft it inline or clearly name the artifact path in the response.",
        ]
    )
    return "\n\n".join(parts)


def build_baseline_prompt(task_prompt: str, docs: list[tuple[str, str]]) -> str:
    parts = [
        "You are being benchmarked in Codex.",
        "Solve the task using only the inline materials provided. Do not write files.",
        "Return only the final review.",
        "Task:",
        task_prompt,
        "Input documents:",
    ]
    for rel_path, content in docs:
        parts.extend([f"### {rel_path}", content])
    return "\n\n".join(parts)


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
        output="\n".join(message.strip() for message in messages if message.strip()),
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
        ok = True
        evidence: list[str] = []

        any_terms = [term.lower() for term in check.get("any", [])]
        if any_terms:
            match = next((term for term in any_terms if term in lowered), None)
            ok = ok and match is not None
            if match:
                evidence.append(match)

        all_terms = [term.lower() for term in check.get("all", [])]
        if all_terms:
            matches = [term for term in all_terms if term in lowered]
            ok = ok and len(matches) == len(all_terms)
            evidence.extend(matches)

        not_any_terms = [term.lower() for term in check.get("not_any", [])]
        if not_any_terms:
            forbidden = [term for term in not_any_terms if term in lowered]
            ok = ok and not forbidden
            if forbidden:
                evidence.extend(f"forbidden:{term}" for term in forbidden)

        if ok:
            passed += 1

        results.append(
            {
                "name": check["name"],
                "passed": ok,
                "evidence": ", ".join(evidence),
            }
        )

    total = len(results)
    return {
        "passed": passed,
        "total": total,
        "pass_rate": round(passed / total, 4) if total else 0.0,
        "checks": results,
    }


def avg(values: list[float]) -> float:
    return round(sum(values) / len(values), 3) if values else 0.0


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

    summary: dict[str, Any] = {
        "date": datetime.now().isoformat(),
        "runtime": "codex",
        "model": args.model,
        "suite": eval_spec["suite_name"],
        "results": [],
    }

    for eval_item in eval_spec["evals"]:
        skill_name = eval_item["skill"]
        skill_dir = repo_root / ".claude" / "skills" / skill_name
        bundle = load_skill_bundle(skill_dir)

        docs: list[tuple[str, str]] = []
        for rel in eval_item["inputs"]:
            docs.append((rel, load_text(repo_root / rel)))

        templates: list[tuple[str, str]] = []
        for template_name in eval_item.get("templates", []):
            template_path = repo_root / ".claude" / "templates" / template_name
            templates.append((template_name, load_text(template_path)))

        eval_dir = run_dir / eval_item["id"]
        with_dir = eval_dir / "with_skill"
        baseline_dir = eval_dir / "baseline"
        with_dir.mkdir(parents=True, exist_ok=True)
        baseline_dir.mkdir(parents=True, exist_ok=True)

        with_prompt = build_with_skill_prompt(
            skill_name=skill_name,
            bundle=bundle,
            templates=templates,
            task_prompt=eval_item["prompt"],
            docs=docs,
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
                "skill": skill_name,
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

    with_pass_rates = [r["with_skill"]["grading"]["pass_rate"] for r in summary["results"]]
    baseline_pass_rates = [r["baseline"]["grading"]["pass_rate"] for r in summary["results"]]
    with_tokens = [r["with_skill"]["metrics"]["total_tokens"] or 0 for r in summary["results"]]
    baseline_tokens = [r["baseline"]["metrics"]["total_tokens"] or 0 for r in summary["results"]]
    with_durations = [r["with_skill"]["metrics"]["elapsed_seconds"] for r in summary["results"]]
    baseline_durations = [r["baseline"]["metrics"]["elapsed_seconds"] for r in summary["results"]]

    skill_groups: dict[str, dict[str, list[float]]] = defaultdict(
        lambda: {
            "with_pass": [],
            "base_pass": [],
            "with_tokens": [],
            "base_tokens": [],
            "with_sec": [],
            "base_sec": [],
        }
    )
    for result in summary["results"]:
        bucket = skill_groups[result["skill"]]
        bucket["with_pass"].append(result["with_skill"]["grading"]["pass_rate"])
        bucket["base_pass"].append(result["baseline"]["grading"]["pass_rate"])
        bucket["with_tokens"].append(result["with_skill"]["metrics"]["total_tokens"] or 0)
        bucket["base_tokens"].append(result["baseline"]["metrics"]["total_tokens"] or 0)
        bucket["with_sec"].append(result["with_skill"]["metrics"]["elapsed_seconds"])
        bucket["base_sec"].append(result["baseline"]["metrics"]["elapsed_seconds"])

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
        "by_skill": {},
    }

    for skill_name, bucket in sorted(skill_groups.items()):
        summary["aggregate"]["by_skill"][skill_name] = {
            "with_skill": {
                "avg_pass_rate": avg(bucket["with_pass"]),
                "avg_total_tokens": avg(bucket["with_tokens"]),
                "avg_elapsed_seconds": avg(bucket["with_sec"]),
            },
            "baseline": {
                "avg_pass_rate": avg(bucket["base_pass"]),
                "avg_total_tokens": avg(bucket["base_tokens"]),
                "avg_elapsed_seconds": avg(bucket["base_sec"]),
            },
        }

    benchmark_json = run_dir / "benchmark.json"
    save_json(benchmark_json, summary)

    lines = [
        "# Skill Suite Codex Benchmark",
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
        "## By Skill",
        "",
    ]

    for skill_name, skill_summary in sorted(summary["aggregate"]["by_skill"].items()):
        lines.extend(
            [
                f"### `{skill_name}`",
                "",
                f"- With skill avg pass rate: `{skill_summary['with_skill']['avg_pass_rate']}`",
                f"- Baseline avg pass rate: `{skill_summary['baseline']['avg_pass_rate']}`",
                f"- With skill avg total tokens: `{skill_summary['with_skill']['avg_total_tokens']}`",
                f"- Baseline avg total tokens: `{skill_summary['baseline']['avg_total_tokens']}`",
                f"- With skill avg elapsed seconds: `{skill_summary['with_skill']['avg_elapsed_seconds']}`",
                f"- Baseline avg elapsed seconds: `{skill_summary['baseline']['avg_elapsed_seconds']}`",
                "",
            ]
        )

    lines.extend(["## Per Eval", ""])
    for result in summary["results"]:
        lines.extend(
            [
                f"### `{result['eval_id']}` ({result['skill']})",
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

    save_json(results_root / "latest-benchmark.json", summary)
    save_text(results_root / "latest-benchmark.md", "\n".join(lines) + "\n")

    print(f"Wrote benchmark to {benchmark_json}")
    print(f"Wrote benchmark to {benchmark_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
