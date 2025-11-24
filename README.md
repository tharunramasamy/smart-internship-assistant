<img width="1024" height="1024" alt="Smart Internship Assistant" src="https://github.com/user-attachments/assets/1f3096cf-cd83-4a18-b7a5-79db2e2f9d3a" />

**Smart Internship Assistant
A Multi-Agent System Built with Google ADK + Gemini for Task Logging, Reporting, Learning & Productivity Analytics**

**1. Overview**

**Internship students often struggle to:**
Track day-to-day internship tasks
Prepare structured weekly/final internship reports
Plan learning for tools like Power BI, Excel, Python
Analyze productivity and hours spent
Maintain consistency in documentation
To solve these challenges, Smart Internship Assistant provides a complete, AI-powered multi-agent workflow using Google ADK and Gemini models.

This project was built as part of the Google Agents Intensive Capstone, showcasing real-world application of ADK concepts:

Multi-agent architecture
Tools (custom functions)
Memory & session management
Long-running operations
Observability (logging)
Evaluation scenario testing

****2. System Capabilities****

**This multi-agent system includes 4 specialized Gemini-powered agents:**

**1️ Task Manager Agent**

Logs internship tasks
Stores date, project, hours, description
Provides weekly summaries
Validates inputs
Interacts with an in-memory dataset

**2️ Report Writer Agent**

Converts logged tasks into structured internship report sections
Auto-detects week
Falls back to all tasks when needed
Produces clean, MBA-style writeups
Uses real data from MemoryBank

**3️ Skill Learning Agent**

Creates 7-day learning plans for topics
Power BI, Python, Excel, Tableau, SQL, etc.
Day-wise breakdown
Resource-linked, actionable plan

**4️ Analytics Agent (Advanced)**

Auto-detects week
Falls back to all tasks

**Computes:**

Total hours
Active days
Average hours per day
Hours per project

Gives productivity insights + suggestions
No more ISO-week questions

**3. Architecture**

![alt text](Workflow.png) <img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/99504613-aeeb-4f33-9692-da3ef28e87ef" />


**4. Project File Structure**

smart-internship-assistant/
│
├── smart_internship_assistant/
│   ├── agent_task_manager.py
│   ├── agent_report_writer.py
│   ├── agent_skill_learning.py
│   ├── agent_analytics.py
│   ├── tools_task.py
│   ├── tools_report.py
│   ├── tools_learning.py
│   ├── tools_analytics.py
│   ├── memory_bank.py
│   ├── orchestrator.py
│   ├── config.py
│
├── eval/
│   └── eval_scenarios.py
│
├── demo_cli.py
├── requirements.txt
├── .env.example
├── README.md


**5. Tech Stack & Features**
Google ADK

LlmAgent

Runner

InMemorySessionService

Tools with function-call support

Content Parts

Async model calls

Gemini Models

Used in all 4 agents

gemini-2.0-flash

Custom Tools

Task logging + week summary

Fetch raw task text

Compute productivity

Learning resources

MemoryBank

Stores all tasks in structured format

Supports auto week detection

Used across agents

Long-running Operations

Runner streaming

Thread-based async handling

Observability

Logging enabled:

Each agent call

Runner creation

Session creation

Final LLM responses

Written to: agent_logs.log

Evaluation Script

eval/eval_scenarios.py tests the whole pipeline.

**6. How to Run**
Install environment:
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

Setup .env:
GOOGLE_API_KEY=YOUR_KEY
GEMINI_MODEL=gemini-2.0-flash

Run CLI:
python demo_cli.py


You’ll see:

=== Smart Internship Assistant CLI ===
Agents:
1) Task Manager
2) Report Writer
3) Skill Learning
4) Analytics
5) Weekly Reporting Demo

**7. Evaluation (Automated)**

Run:

python -m eval.eval_scenarios


This tests:

Logging

Summaries

Learning plan

Analytics

Outputs are displayed cleanly.

**8. Example Workflow**
Log tasks:
Log that I worked 2 hours on a Power BI dashboard.
Log that I worked 1.5 hours on customer segmentation.

Summary:
Give me the summary for this week.

Report:
Create a weekly internship report section using my logged tasks.

Learning plan:
Create a 7-day learning plan for Power BI dashboards.

Analytics:
Analyze my productivity for this week.

**9. Future Scope**

Export weekly report as PDF

Web dashboard (Streamlit)

Persistent storage (SQLite / Firestore)

Multi-user workspace

Graph-based analytics dashboard

**10. Author

Tharunbalaaje Ramasamy
MBA – Business Analytics
Internship + AI + Data Science Enthusiast
Created as part of Google Agents Intensive Capstone.**
    
![alt text](Workflow.png)
