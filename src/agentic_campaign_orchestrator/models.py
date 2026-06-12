from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class CampaignBrief:
    name: str
    objective: str
    audience: str
    offer: str
    channels: tuple[str, ...]
    constraints: tuple[str, ...] = field(default_factory=tuple)
    success_metrics: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class CampaignTask:
    title: str
    owner: str
    priority: int
    window: str
    acceptance_check: str
    dependencies: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class CampaignPlan:
    campaign: CampaignBrief
    tasks: tuple[CampaignTask, ...]

    @property
    def launch_readiness_score(self) -> int:
        if not self.tasks:
            return 0
        return round(sum(task.priority for task in self.tasks) / len(self.tasks))
