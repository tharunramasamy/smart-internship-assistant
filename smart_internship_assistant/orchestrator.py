
from typing import Literal, Dict, Any
import asyncio
import logging

from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from .agent_task_manager import task_manager_agent
from .agent_report_writer import report_writer_agent
from .agent_skill_learning import skill_learning_agent
from .agent_analytics import analytics_agent

# ---------------------------
# Basic logging / observability
# ---------------------------
logging.basicConfig(
    filename="agent_logs.log",
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

# In your ADK error, it inferred app name "agents"
APP_NAME = "agents"
USER_ID = "cli_user"

AgentName = Literal[
    "task_manager",
    "report_writer",
    "skill_learning",
    "analytics",
]

AGENT_MAP: Dict[AgentName, LlmAgent] = {
    "task_manager": task_manager_agent,
    "report_writer": report_writer_agent,
    "skill_learning": skill_learning_agent,
    "analytics": analytics_agent,
}

_session_service = InMemorySessionService()
_runner_cache: Dict[AgentName, Runner] = {}
_session_ids: Dict[AgentName, str] = {}


def _ensure_session_created(agent_name: AgentName) -> str:
    """
    Ensure a session exists for the given agent.
    Uses asyncio.run(...) because create_session is async in your ADK version.
    """
    if agent_name in _session_ids:
        return _session_ids[agent_name]

    session_id = f"cli_session_{agent_name}"

    async def _create():
        await _session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            session_id=session_id,
        )

    # Run the async session creation in a fresh event loop
    asyncio.run(_create())

    _session_ids[agent_name] = session_id
    logging.info("Session created for agent '%s' with session_id '%s'", agent_name, session_id)
    return session_id


def _get_runner(agent_name: AgentName) -> Runner:
    """
    Get (or create) a Runner for the given agent.
    """
    if agent_name in _runner_cache:
        return _runner_cache[agent_name]

    agent = AGENT_MAP[agent_name]
    runner = Runner(
        agent=agent,
        app_name=APP_NAME,
        session_service=_session_service,
    )
    _runner_cache[agent_name] = runner
    logging.info("Runner created for agent '%s'", agent_name)
    return runner


def run_agent(agent_name: AgentName, user_input: str) -> str:
    """
    Run the given agent via Runner and return the final text response.
    """
    logging.info("Running agent '%s' with input: %s", agent_name, user_input)

    # 1) Make sure session exists
    session_id = _ensure_session_created(agent_name)

    # 2) Get runner
    runner = _get_runner(agent_name)

    # 3) Build content
    content = types.Content(
        role="user",
        parts=[types.Part(text=user_input)],
    )

    final_text = "No response received."
    for event in runner.run(
        user_id=USER_ID,
        session_id=session_id,
        new_message=content,
    ):
        if event.is_final_response() and event.content:
            final_text = event.content.parts[0].text

    logging.info("Agent '%s' responded with: %s", agent_name, final_text)
    return final_text


def demo_weekly_reporting_flow() -> Dict[str, Any]:
    """
    Sequential:
    1) Weekly summary (task_manager)
    2) Report section (report_writer)
    """
    summary = run_agent(
        "task_manager",
        "Give me a clear summary of this week's tasks.",
    )

    report_prompt = (
        "Using this weekly summary, write a professional weekly internship "
        "report section suitable for an MBA report:\n\n"
        f"{summary}"
    )

    report_section = run_agent("report_writer", report_prompt)
    return {"summary": summary, "report_section": report_section}