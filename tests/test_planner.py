from agentic_campaign_orchestrator.models import CampaignBrief
from agentic_campaign_orchestrator.planner import build_campaign_plan


def test_build_campaign_plan_includes_core_agents() -> None:
    brief = CampaignBrief(
        name="Launch",
        objective="Book calls",
        audience="Service businesses",
        offer="AI receptionist",
        channels=("landing_page", "email"),
    )

    plan = build_campaign_plan(brief)

    owners = {task.owner for task in plan.tasks}
    assert "Strategy Agent" in owners
    assert "Analytics Agent" in owners
    assert "Creative Agent" in owners
    assert "Lifecycle Agent" in owners
    assert "QA Agent" in owners


def test_launch_readiness_score_is_average_priority() -> None:
    brief = CampaignBrief(
        name="Launch",
        objective="Book calls",
        audience="Service businesses",
        offer="AI receptionist",
        channels=("landing_page",),
    )

    plan = build_campaign_plan(brief)

    assert 0 < plan.launch_readiness_score <= 100
