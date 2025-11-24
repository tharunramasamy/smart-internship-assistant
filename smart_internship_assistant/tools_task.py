from .memory_bank import memory

def log_task(project: str, description: str, hours: float) -> str:
    """
    Log a single internship task in the in-memory bank.
    """
    memory.add_task(project=project, description=description, hours=hours)
    return f"Logged task: {project} - {description} ({hours} hours)."

def get_weekly_summary(iso_week: int | None = None) -> str:
    """
    Return a simple text summary of tasks for a week.
    """
    tasks = memory.get_tasks_for_week(iso_week)
    if not tasks:
        return "No tasks found for this week."

    lines = [
        f"{t.date} | {t.project} | {t.description} | {t.hours}h"
        for t in tasks
    ]
    total_hours = sum(t.hours for t in tasks)
    return "Weekly Tasks:\n" + "\n".join(lines) + f"\nTotal hours: {total_hours}"