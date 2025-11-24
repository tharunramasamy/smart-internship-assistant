from .memory_bank import memory

def get_raw_task_text_for_report(iso_week: int | None = None) -> str:
    """
    Return raw text of tasks for report writing.

    Behavior:
    - If iso_week is provided: use only that week.
    - If iso_week is None:
        - First, try current week.
        - If current week has no tasks, automatically fall back to ALL tasks.
    """
    # Explicit week requested
    if iso_week is not None:
        tasks = memory.get_tasks_for_week(iso_week)
    else:
        # Auto mode: current week first
        tasks = memory.get_tasks_for_week(None)
        # If no tasks this week, fall back to all tasks
        if not tasks:
            tasks = memory.get_all_tasks()

    if not tasks:
        return "No tasks found."

    lines = [
        f"{t.date} - {t.project} - {t.description} ({t.hours}h)"
        for t in tasks
    ]
    return "\n".join(lines)