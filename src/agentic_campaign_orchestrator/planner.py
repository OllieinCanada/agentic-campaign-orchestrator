from __future__ import annotations

from .models import CampaignBrief, CampaignPlan, CampaignTask


CHANNEL_TASKS = {
    "landing_page": (
        "Draft landing page narrative",
        "Creative Agent",
        "Page includes hero, offer, proof, CTA, and FAQ sections.",
    ),
    "email": (
        "Build launch email sequence",
        "Lifecycle Agent",
        "Sequence includes announcement, proof, objection handling, and final CTA.",
    ),
    "sms": (
        "Prepare SMS follow-up path",
        "Conversation Agent",
        "Messages are short, compliant, and tied to one clear next step.",
    ),
    "paid_social": (
        "Map paid social test matrix",
        "Growth Agent",
        "Campaign includes audience, angle, creative, and measurement variants.",
    ),
    "organic_social": (
        "Schedule organic content arc",
        "Content Agent",
        "Posts progress from pain awareness to proof to direct offer.",
    ),
}


def build_campaign_plan(brief: CampaignBrief) -> CampaignPlan:
    tasks: list[CampaignTask] = [
        CampaignTask(
            title="Define campaign promise",
            owner="Strategy Agent",
            priority=96,
            window="Day 1",
            acceptance_check="Message connects target pain, offer, and proof.",
        ),
        CampaignTask(
            title="Create measurement plan",
            owner="Analytics Agent",
            priority=92,
            window="Day 1",
            acceptance_check="Each success metric has a source, owner, and review cadence.",
            dependencies=("Define campaign promise",),
        ),
    ]

    for index, channel in enumerate(brief.channels, start=1):
        template = CHANNEL_TASKS.get(
            channel,
            (
                f"Activate {channel.replace('_', ' ')} channel",
                "Operations Agent",
                "Channel has a clear message, owner, launch checklist, and KPI.",
            ),
        )
        title, owner, acceptance = template
        tasks.append(
            CampaignTask(
                title=title,
                owner=owner,
                priority=max(72, 91 - (index * 3)),
                window=f"Days {index}-{index + 1}",
                acceptance_check=acceptance,
                dependencies=("Define campaign promise", "Create measurement plan"),
            )
        )

    tasks.append(
        CampaignTask(
            title="Run launch readiness review",
            owner="QA Agent",
            priority=95,
            window="Launch minus 1 day",
            acceptance_check="All assets, links, tracking, automations, and fallbacks pass review.",
            dependencies=tuple(task.title for task in tasks),
        )
    )

    return CampaignPlan(campaign=brief, tasks=tuple(tasks))
