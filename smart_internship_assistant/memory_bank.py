from dataclasses import dataclass, field
from typing import List, Dict
import datetime


@dataclass
class TaskEntry:
    date: str
    project: str
    description: str
    hours: float


@dataclass
class MemoryBank:
    """Very simple in-memory store for internship data."""
    tasks: List[TaskEntry] = field(default_factory=list)
    company_info: Dict[str, str] = field(default_factory=dict)

    def add_task(self, project: str, description: str, hours: float):
        today = datetime.date.today().isoformat()
        self.tasks.append(
            TaskEntry(date=today, project=project, description=description, hours=hours)
        )

    def get_tasks_for_week(self, iso_week: int | None = None) -> List[TaskEntry]:
        if iso_week is None:
            iso_week = datetime.date.today().isocalendar().week
        return [
            t
            for t in self.tasks
            if datetime.date.fromisoformat(t.date).isocalendar().week == iso_week
        ]

    def get_all_tasks(self) -> List[TaskEntry]:
        """Return all logged tasks."""
        return list(self.tasks)

    def set_company_info(self, key: str, value: str):
        self.company_info[key] = value

    def get_company_info(self) -> Dict[str, str]:
        return self.company_info


# Global singleton memory instance used by all tools
memory = MemoryBank()