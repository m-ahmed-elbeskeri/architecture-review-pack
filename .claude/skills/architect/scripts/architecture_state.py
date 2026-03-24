from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


STALE_DAYS = 90
AGING_DAYS = 30

CATEGORY_MAP = {
    "availability": {"availability-assessment.md"},
    "service_behavior": {"service-failure-review.md", "service-dependency-dag.mmd", "dependency-criticality-review.md"},
    "service_contract": {
        "service-contract.yaml",
        "service-contract-report.md",
        "service-contract-matrix.md",
        "stosa-assessment.md",
        "service-ownership-matrix.md",
        "internal-slas.md",
        "internal-sla-matrix.md",
        "service-sla-dashboard-notes.md",
    },
    "service_tiers": {"service-tiers.md", "service-tier-matrix.md", "dependency-criticality-review.md"},
    "risk_management": {
        "risk-matrix.md",
        "risk-mitigation-plan.md",
        "recovery-plan.md",
        "disaster-recovery-plan.md",
        "game-day-plan.md",
        "game-day-report.md",
        "reduced-risk-review.md",
    },
    "coordination": {"architecture-workboard.md"},
}


@dataclass
class Artifact:
    name: str
    category: str
    modified_at: str
    age_days: int
    freshness: str


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def freshness_from_age(age_days: int) -> str:
    if age_days > STALE_DAYS:
        return "stale"
    if age_days > AGING_DAYS:
        return "aging"
    return "fresh"


def classify_category(name: str) -> str:
    for category, names in CATEGORY_MAP.items():
        if name in names:
            return category
    return "other"


def summarize_category(artifacts: list[Artifact]) -> dict[str, Any]:
    if not artifacts:
        return {
            "present": False,
            "status": "missing",
            "artifact_count": 0,
            "newest_age_days": None,
            "artifacts": [],
        }

    newest = min(a.age_days for a in artifacts)
    status = freshness_from_age(newest)
    return {
        "present": True,
        "status": status,
        "artifact_count": len(artifacts),
        "newest_age_days": newest,
        "artifacts": [a.name for a in sorted(artifacts, key=lambda item: item.name)],
    }


def inspect(repo_root: Path) -> dict[str, Any]:
    architecture_dir = repo_root / ".architecture"
    generated_at = now_utc()
    artifacts: list[Artifact] = []

    if architecture_dir.exists():
        for path in sorted(architecture_dir.iterdir()):
            if not path.is_file():
                continue
            stat = path.stat()
            modified = datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc)
            age_days = max((generated_at - modified).days, 0)
            artifacts.append(
                Artifact(
                    name=path.name,
                    category=classify_category(path.name),
                    modified_at=modified.isoformat(),
                    age_days=age_days,
                    freshness=freshness_from_age(age_days),
                )
            )

    by_category: dict[str, list[Artifact]] = {category: [] for category in CATEGORY_MAP}
    by_category["other"] = []
    for artifact in artifacts:
        by_category.setdefault(artifact.category, []).append(artifact)

    category_summary = {name: summarize_category(items) for name, items in by_category.items()}

    missing_categories = [name for name, summary in category_summary.items() if name != "other" and not summary["present"]]
    stale_categories = [name for name, summary in category_summary.items() if summary["status"] == "stale"]
    aging_categories = [name for name, summary in category_summary.items() if summary["status"] == "aging"]

    return {
        "generated_at": generated_at.isoformat(),
        "repo_root": str(repo_root),
        "architecture_dir": str(architecture_dir),
        "architecture_dir_exists": architecture_dir.exists(),
        "artifact_count": len(artifacts),
        "artifacts": [asdict(artifact) for artifact in artifacts],
        "categories": category_summary,
        "missing_categories": missing_categories,
        "aging_categories": aging_categories,
        "stale_categories": stale_categories,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=None)
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve() if args.repo_root else Path(__file__).resolve().parents[4]
    result = inspect(repo_root)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
