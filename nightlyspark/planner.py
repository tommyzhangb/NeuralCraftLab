"""Planner helpers for tracking habitual sparks."""
from dataclasses import dataclass, field
from typing import List

@dataclass
class HabitStage:
    name: str
    focus_area: str
    tasks: List[str] = field(default_factory=list)

    def plan_card(self) -> str:
        tasks_summary = ", ".join(self.tasks) if self.tasks else "no tasks yet"
        return f"{self.name} [{self.focus_area}]: {tasks_summary}"

@dataclass
class HabitPlan:
    title: str
    stages: List[HabitStage] = field(default_factory=list)

    def add_stage(self, stage: HabitStage) -> None:
        self.stages.append(stage)

    def current_stage(self) -> HabitStage:
        if not self.stages:
            raise ValueError("Plan has no stages")
        return self.stages[-1]
