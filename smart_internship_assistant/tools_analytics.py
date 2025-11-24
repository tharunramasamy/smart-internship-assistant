from collections import Counter
from .memory_bank import memory


def compute_basic_productivity_stats(iso_week: int | None = None) -> str:
    """
    Compute total hours and average hours per day for a given week.

    Smart behavior:
    - If iso_week is provided: analyze only that ISO week.
    - If iso_week is None:
        - First, try the current ISO week.
        - If there are no tasks in the current week, automatically
          fall back to ALL logged tasks.
    """
    # 1) Decide which tasks to use
    if iso_week is not None:
        tasks = memory.get_tasks_for_week(iso_week)
    else:
        # Auto mode: try current week first
        tasks = memory.get_tasks_for_week(None)
        # If nothing logged this week, fall back to all tasks
        if not tasks:
            tasks = memory.get_all_tasks()

    if not tasks:
        return "No tasks found."

    # 2) Basic aggregates
    total_hours = sum(t.hours for t in tasks)
    unique_dates = sorted({t.date for t in tasks})
    num_days = len(unique_dates)
    avg_per_day = total_hours / num_days if num_days else 0.0

    # 3) Hours by project
    project_hours = Counter()
    for t in tasks:
        project_hours[t.project] += t.hours

    # Sort projects by hours (descending)
    project_lines = []
    for project, hrs in project_hours.most_common():
        project_lines.append(f"- {project}: {hrs:.1f} hours")

    # 4) Build a nicely formatted summary
    lines: list[str] = []
    lines.append("📊 **Productivity Overview**")
    lines.append(f"- Total hours worked: **{total_hours:.1f}h**")
    lines.append(f"- Active days: **{num_days}**")
    lines.append(f"- Average per active day: **{avg_per_day:.2f}h**")
    lines.append("")

    if project_lines:
        lines.append("🧩 **Hours by Project**")
        lines.extend(project_lines)
        lines.append("")

    # 5) Simple interpretation / suggestion
    lines.append("💡 **Quick Insight**")
    if total_hours < 5:
        lines.append(
            "Your logged hours are quite low. This might be an early phase of the internship "
            "or you may be under-reporting tasks. Try to log every meaningful activity."
        )
    elif total_hours < 20:
        lines.append(
            "You have a moderate workload. You can probably deepen your impact by taking on "
            "slightly more ownership or longer focused blocks of work."
        )
    else:
        lines.append(
            "You have a strong workload this period. Make sure to balance execution with "
            "reflection and documentation so your learning is captured clearly."
        )

    return "\n".join(lines)