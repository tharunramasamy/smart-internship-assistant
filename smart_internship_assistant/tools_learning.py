def get_learning_resources(topic: str) -> str:
    """
    Return a rough list of learning resources for a topic.
    In a real app, this would call a web search tool.
    """
    return (
        f"Learning resources for {topic}:\n"
        f"- Official documentation or docs site for {topic}\n"
        f"- One good beginner YouTube playlist on {topic}\n"
        f"- One structured online course (Coursera/Udemy/etc.) on {topic}\n"
        f"- Practice: build 2–3 mini projects using {topic}"
    )