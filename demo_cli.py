from smart_internship_assistant.orchestrator import run_agent, demo_weekly_reporting_flow


def main():
    print("=== Smart Internship Assistant CLI ===")
    print("Agents:")
    print(" 1) Task Manager")
    print(" 2) Report Writer")
    print(" 3) Skill Learning")
    print(" 4) Analytics")
    print(" 5) Weekly Reporting Demo")
    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        user_input = input("Describe the task you want to log or ask for summary: ")
        print(run_agent("task_manager", user_input))

    elif choice == "2":
        user_input = input("Ask for a report section: ")
        print(run_agent("report_writer", user_input))

    elif choice == "3":
        topic = input("What do you want to learn (e.g. 'Power BI in 7 days')? ")
        print(run_agent("skill_learning", topic))

    elif choice == "4":
        question = input("Ask about your productivity (e.g. 'Analyze this week'): ")
        print(run_agent("analytics", question))

    elif choice == "5":
        result = demo_weekly_reporting_flow()
        print("\n--- Weekly Summary ---")
        print(result["summary"])
        print("\n--- Weekly Report Section ---")
        print(result["report_section"])

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()