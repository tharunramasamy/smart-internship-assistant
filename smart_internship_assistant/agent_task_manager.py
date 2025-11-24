from google.adk.agents import LlmAgent
from .config import DEFAULT_MODEL
from .tools_task import log_task, get_weekly_summary


task_manager_agent = LlmAgent(
    name="task_manager_agent",
    model=DEFAULT_MODEL,
    description="Helps the user log internship tasks and create weekly summaries.",
    instruction=(
        "You help the user log daily internship tasks and produce clear weekly summaries. "
        "When the user describes a task, call log_task(project, description, hours). "
        "When they ask for a summary, call get_weekly_summary(). "
        "Always reply briefly and clearly."
    ),
    tools=[log_task, get_weekly_summary],
)