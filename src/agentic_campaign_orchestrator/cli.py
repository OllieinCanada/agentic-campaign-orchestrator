from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .models import CampaignBrief
from .planner import build_campaign_plan


def load_brief(path: Path) -> CampaignBrief:
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return CampaignBrief(
        name=data["name"],
        objective=data["objective"],
        audience=data["audience"],
        offer=data["offer"],
        channels=tuple(data.get("channels", ())),
        constraints=tuple(data.get("constraints", ())),
        success_metrics=tuple(data.get("success_metrics", ())),
    )


def render_plan(brief_path: Path) -> str:
    plan = build_campaign_plan(load_brief(brief_path))
    lines = [
        f"Campaign: {plan.campaign.name}",
        f"Objective: {plan.campaign.objective}",
        f"Audience: {plan.campaign.audience}",
        f"Offer: {plan.campaign.offer}",
        f"Launch readiness score: {plan.launch_readiness_score}",
        "",
    ]

    for number, task in enumerate(plan.tasks, start=1):
        lines.extend(
            [
                f"{number}. {task.owner} - {task.title}",
                f"   Priority: {task.priority} | Window: {task.window}",
                f"   Acceptance: {task.acceptance_check}",
            ]
        )
        if task.dependencies:
            lines.append(f"   Depends on: {', '.join(task.dependencies)}")
        lines.append("")

    return "\n".join(lines).rstrip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Plan an agentic campaign workflow.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    plan_parser = subparsers.add_parser("plan", help="Generate a campaign plan.")
    plan_parser.add_argument("brief", type=Path, help="Path to a campaign brief JSON file.")

    args = parser.parse_args()
    if args.command == "plan":
        print(render_plan(args.brief))


if __name__ == "__main__":
    main()
