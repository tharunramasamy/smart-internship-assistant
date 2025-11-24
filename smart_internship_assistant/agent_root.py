from google.adk.agents import LlmAgent
from .config import DEFAULT_MODEL

from .tools_task import log_task, get_weekly_summary
from .tools_report import get_raw_task_text_for_report
from .tools_learning import get_learning_resources
from .tools_analytics import compute_basic_productivity_stats


root_agent = LlmAgent(
    name="root_internship_assistant",
    model=DEFAULT_MODEL,
    description="Root agent that can manage tasks, reports, learning plans, and analytics.",
    instruction=(
        "You are a Smart Internship Assistant for an MBA student. "
        "Depending on the user's request, decide whether to:\n"
        "- Log tasks or get weekly summaries\n"
        "- Generate internship report sections\n"
        "- Create learning plans\n"
        "- Analyze productivity\n"
        "Use the appropriate Python tools when needed, and give short, clear answers."
    ),
    tools=[
        log_task,
        get_weekly_summary,
        get_raw_task_text_for_report,
        get_learning_resources,
        compute_basic_productivity_stats,
    ],
)