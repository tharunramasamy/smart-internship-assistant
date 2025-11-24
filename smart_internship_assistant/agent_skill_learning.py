from google.adk.agents import LlmAgent
from .config import DEFAULT_MODEL
from .tools_learning import get_learning_resources


skill_learning_agent = LlmAgent(
    name="skill_learning_agent",
    model=DEFAULT_MODEL,
    description="Creates mini learning plans for tools like Power BI, Excel, Python, etc.",
    instruction=(
        "Given a topic and a time window (for example 'Power BI in 7 days'), "
        "create a realistic daily learning plan. "
        "Use get_learning_resources(topic) to get resource hints, and then structure "
        "a plan with daily objectives and tasks."
    ),
    tools=[get_learning_resources],
)