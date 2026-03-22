#!/usr/bin/env python3
"""Availability and outage-budget helper for the assess-availability skill."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from decimal import Decimal, InvalidOperation
from typing import Iterable

SECONDS_PER_DAY = 86_400
SECONDS_PER_HOUR = 3_600
SECONDS_PER_MINUTE = 60


def parse_duration(value: str) -> float:
    match = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*([smhdSMHD])\s*", value)
    if not match:
        raise argparse.ArgumentTypeError(
            f"Invalid duration '{value}'. Use forms like 26s, 15m, 2h, or 1.5d."
        )
    amount = float(match.group(1))
    unit = match.group(2).lower()
    multipliers = {
        "s": 1,
        "m": SECONDS_PER_MINUTE,
        "h": SECONDS_PER_HOUR,
        "d": SECONDS_PER_DAY,
    }
    return amount * multipliers[unit]


def format_duration(seconds: float) -> str:
    if seconds < 1:
        return f"{seconds:.3f}s"
    if seconds < SECONDS_PER_MINUTE:
        return f"{seconds:.1f}s"
    if seconds < SECONDS_PER_HOUR:
        return f"{seconds / SECONDS_PER_MINUTE:.2f}m"
    if seconds < SECONDS_PER_DAY:
        return f"{seconds / SECONDS_PER_HOUR:.2f}h"
    return f"{seconds / SECONDS_PER_DAY:.2f}d"


def period_seconds(period: str, days: float | None) -> float:
    presets = {
        "day": SECONDS_PER_DAY,
        "week": 7 * SECONDS_PER_DAY,
        "month": 30 * SECONDS_PER_DAY,
        "year": 365 * SECONDS_PER_DAY,
    }
    if period == "custom":
        if days is None:
            raise argparse.ArgumentTypeError("--days is required when --period custom is used.")
        return days * SECONDS_PER_DAY
    return presets[period]


def validate_percentage(value: float) -> float:
    if value < 0 or value > 100:
        raise argparse.ArgumentTypeError("Availability percentages must be between 0 and 100.")
    return value


def cmd_from_downtime(args: argparse.Namespace) -> dict[str, float]:
    total = period_seconds(args.period, args.days)
    downtime = sum(args.downtime)
    availability_fraction = max(0.0, (total - downtime) / total)
    return {
        "period_seconds": total,
        "downtime_seconds": downtime,
        "availability_fraction": availability_fraction,
        "availability_percent": availability_fraction * 100,
    }


def cmd_budget(args: argparse.Namespace) -> dict[str, float]:
    total = period_seconds(args.period, args.days)
    availability_percent = validate_percentage(args.availability)
    availability_fraction = availability_percent / 100.0
    downtime = total * (1.0 - availability_fraction)
    return {
        "period_seconds": total,
        "target_availability_percent": availability_percent,
        "allowed_downtime_seconds": downtime,
    }


def percentile_to_nines(availability_percent: float) -> float | int:
    try:
        fraction = Decimal(str(validate_percentage(availability_percent))) / Decimal("100")
    except (InvalidOperation, argparse.ArgumentTypeError) as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc
    if fraction >= Decimal("1"):
        return math.inf
    remaining = Decimal("1") - fraction
    if remaining <= 0:
        return math.inf
    count = 0
    threshold = Decimal("0.1")
    while remaining <= threshold:
        count += 1
        threshold /= Decimal("10")
    return count


def cmd_nines(args: argparse.Namespace) -> dict[str, float | int]:
    availability_percent = validate_percentage(args.availability)
    count = percentile_to_nines(availability_percent)
    return {
        "availability_percent": availability_percent,
        "nines": count,
    }


def validate_positive(value: float, label: str) -> float:
    if value <= 0:
        raise argparse.ArgumentTypeError(f"{label} must be greater than 0.")
    return value


def cmd_nodes(args: argparse.Namespace) -> dict[str, float | int]:
    request_rate = validate_positive(args.request_rate, "Request rate")
    per_node = validate_positive(args.per_node, "Per-node capacity")
    unavailable = args.unavailable
    if unavailable < 0:
        raise argparse.ArgumentTypeError("Unavailable nodes must be 0 or greater.")
    min_working_nodes = int(math.ceil(request_rate / per_node))
    total_nodes = min_working_nodes + unavailable
    return {
        "request_rate": request_rate,
        "per_node_capacity": per_node,
        "min_working_nodes": min_working_nodes,
        "survive_unavailable_nodes": unavailable,
        "total_nodes_required": total_nodes,
    }


def cmd_multi_dc(args: argparse.Namespace) -> dict[str, float | int]:
    request_rate = validate_positive(args.request_rate, "Request rate")
    per_node = validate_positive(args.per_node, "Per-node capacity")
    data_centers = args.data_centers
    failed_data_centers = args.failed_data_centers
    if data_centers <= 0:
        raise argparse.ArgumentTypeError("Data centers must be greater than 0.")
    if failed_data_centers < 0:
        raise argparse.ArgumentTypeError("Failed data centers must be 0 or greater.")
    remaining_data_centers = data_centers - failed_data_centers
    if remaining_data_centers <= 0:
        raise argparse.ArgumentTypeError("Remaining data centers must be at least 1.")
    min_working_nodes = int(math.ceil(request_rate / per_node))
    nodes_per_data_center = int(math.ceil(min_working_nodes / remaining_data_centers))
    total_nodes = nodes_per_data_center * data_centers
    return {
        "request_rate": request_rate,
        "per_node_capacity": per_node,
        "data_centers": data_centers,
        "failed_data_centers_to_survive": failed_data_centers,
        "min_working_nodes": min_working_nodes,
        "nodes_per_data_center": nodes_per_data_center,
        "total_nodes_required": total_nodes,
    }


def emit(result: dict[str, float | int], as_json: bool) -> int:
    if as_json:
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0

    if "availability_percent" in result and "downtime_seconds" in result:
        print(f"Availability: {result['availability_percent']:.6f}%")
        print(f"Downtime: {format_duration(float(result['downtime_seconds']))}")
        print(f"Period: {format_duration(float(result['period_seconds']))}")
        return 0

    if "allowed_downtime_seconds" in result:
        print(f"Target availability: {result['target_availability_percent']:.6f}%")
        print(f"Allowed downtime: {format_duration(float(result['allowed_downtime_seconds']))}")
        print(f"Period: {format_duration(float(result['period_seconds']))}")
        return 0

    if "nines" in result:
        nines = result["nines"]
        nines_label = "infinite" if nines == math.inf else str(nines)
        print(f"Availability: {result['availability_percent']:.6f}%")
        print(f"Approximate nines: {nines_label}")
        return 0

    if "min_working_nodes" in result and "survive_unavailable_nodes" in result:
        print(f"Minimum working nodes: {result['min_working_nodes']}")
        print(f"Unavailable nodes to survive: {result['survive_unavailable_nodes']}")
        print(f"Total nodes required: {result['total_nodes_required']}")
        return 0

    if "nodes_per_data_center" in result:
        print(f"Minimum working nodes: {result['min_working_nodes']}")
        print(f"Data centers: {result['data_centers']}")
        print(f"Failed data centers to survive: {result['failed_data_centers_to_survive']}")
        print(f"Nodes per data center: {result['nodes_per_data_center']}")
        print(f"Total nodes required: {result['total_nodes_required']}")
        return 0

    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


def add_common_period_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--period",
        choices=["day", "week", "month", "year", "custom"],
        default="month",
        help="Observation window. Month uses 30 days and year uses 365 days.",
    )
    parser.add_argument(
        "--days",
        type=float,
        help="Custom period length in days. Required when --period custom is used.",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Calculate availability and outage budgets.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    from_downtime = subparsers.add_parser(
        "from-downtime", help="Calculate availability from one or more downtime values."
    )
    add_common_period_args(from_downtime)
    from_downtime.add_argument(
        "--downtime",
        action="append",
        required=True,
        type=parse_duration,
        help="Downtime amount such as 37m, 15m, 2h, or 26s. Repeat the flag for multiple outages.",
    )
    from_downtime.set_defaults(func=cmd_from_downtime)

    budget = subparsers.add_parser(
        "budget", help="Calculate allowed downtime for a target availability percentage."
    )
    add_common_period_args(budget)
    budget.add_argument(
        "--availability",
        required=True,
        type=float,
        help="Target availability percentage such as 99.9 or 99.99.",
    )
    budget.set_defaults(func=cmd_budget)

    nines = subparsers.add_parser("nines", help="Approximate the number of nines in a percentage.")
    nines.add_argument(
        "--availability",
        required=True,
        type=float,
        help="Availability percentage such as 99.9 or 99.99.",
    )
    nines.set_defaults(func=cmd_nines)

    nodes = subparsers.add_parser(
        "nodes",
        help="Calculate total nodes required to survive a chosen number of unavailable nodes at peak load.",
    )
    nodes.add_argument(
        "--request-rate",
        required=True,
        type=float,
        help="Peak requests per second the service must handle.",
    )
    nodes.add_argument(
        "--per-node",
        required=True,
        type=float,
        help="Requests per second a single node can safely handle.",
    )
    nodes.add_argument(
        "--unavailable",
        type=int,
        default=0,
        help="How many nodes can be unavailable while the service still handles peak load.",
    )
    nodes.set_defaults(func=cmd_nodes)

    multi_dc = subparsers.add_parser(
        "multi-dc",
        help="Calculate total nodes required to survive one or more failed data centers.",
    )
    multi_dc.add_argument(
        "--request-rate",
        required=True,
        type=float,
        help="Peak requests per second the service must handle.",
    )
    multi_dc.add_argument(
        "--per-node",
        required=True,
        type=float,
        help="Requests per second a single node can safely handle.",
    )
    multi_dc.add_argument(
        "--data-centers",
        required=True,
        type=int,
        help="Total number of data centers in use.",
    )
    multi_dc.add_argument(
        "--failed-data-centers",
        type=int,
        default=1,
        help="How many full data-center failures the system should survive.",
    )
    multi_dc.set_defaults(func=cmd_multi_dc)

    return parser


def main(argv: Iterable[str]) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv))
    try:
        result = args.func(args)
    except argparse.ArgumentTypeError as exc:
        parser.error(str(exc))
    return emit(result, args.json)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
