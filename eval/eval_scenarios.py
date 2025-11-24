from smart_internship_assistant.orchestrator import run_agent

TEST_SCENARIOS = [
    {
        "agent": "task_manager",
        "input": "Log that I worked 2 hours on a Power BI dashboard for sales analysis.",
        "expectation": "Should confirm logging a task.",
    },
    {
        "agent": "task_manager",
        "input": "Give me the summary for this week.",
        "expectation": "Should show at least one logged task.",
    },
    {
        "agent": "skill_learning",
        "input": "Create a 7-day learning plan for Power BI dashboards.",
        "expectation": "Should output a day-wise plan.",
    },
    {
        "agent": "analytics",
        "input": "Analyze my productivity for this week.",
        "expectation": "Should give totals + suggestions.",
    },
]

def run_evaluations():
    for i, s in enumerate(TEST_SCENARIOS, start=1):
        print(f"\n=== Scenario {i} ===")
        print("Agent:", s["agent"])
        print("Input:", s["input"])
        print("Expectation:", s["expectation"])
        out = run_agent(s["agent"], s["input"])
        print("Output:", out)

if __name__ == "__main__":
    run_evaluations()