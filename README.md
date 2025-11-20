🏥 Hospital Patient Flow Optimization Agent
Multi-Agent Intelligent System for Healthcare – Kaggle Agents Intensive Capstone (Agents for Good)

📌 Overview

Hospitals frequently experience bottlenecks during busy hours—delays in patient admissions, inefficient bed allocation, staff overload, and slow discharge cycles. These bottlenecks increase wait times and reduce overall patient care quality.

This project implements a multi-agent AI system that automates and optimizes the entire hospital patient flow lifecycle:

✔ Patient admission
✔ Bed/ward allocation
✔ Scheduling & prioritization
✔ Real-time alerts
✔ Memory-driven workflow tracking

Built entirely using the Google AI Agent Development Kit (ADK) and deployed on Hugging Face Spaces, this system demonstrates how agentic AI can improve healthcare operations using a transparent, modular, and scalable architecture.

🎯 Problem Statement

Hospitals struggle to maintain optimal patient flow during high patient load. Manual decisions lead to:

Long wait times

Bed shortages

Staff inefficiencies

Overloaded departments

Lack of real-time visibility

A solution must:

Track patients automatically

Allocate resources efficiently

Predict & alert bottlenecks early

Provide an explainable reasoning process

Adapt dynamically to hospital changes

💡 Proposed Solution

A Multi-Agent Patient Flow Manager with the following agents:

🤖 1. Patient Tracking Agent

Tracks patient admission, transfer, discharge

Reads EHR-like data from a FHIR mock API

🛏 2. Resource Management Agent

Manages bed availability

Assigns the most suitable ward

Detects resource shortages

📅 3. Scheduling Agent

Optimizes patient procedures

Reduces wait time

Reassigns workflows dynamically

🚨 4. Alerting Agent

Generates automatic alerts:

Bed shortage

Emergency priority

Staff overload

Sends notifications (email/SMS mock)

🧠 5. Orchestrator Agent

Central controller of all sub-agents

Applies sequential → parallel → loop workflows

Maintains memory & session state

Produces a final structured JSON output

🔑 Key Features (Checklist for Kaggle Capstone)

This project satisfies all required Capstone features:

✔ Multi-Agent System

Orchestrator

Tracking agent

Scheduling agent

Resource agent

Alert agent

Parallel + sequential + iterative workflows

✔ Tools

Custom FHIR mock tool

Bed manager tool

Scheduling tool

Notification tool

External calls supported through MCP-compatible structure

✔ Memory

InMemorySessionService

Long-term MemoryBank

Context compaction in Orchestrator

✔ Observability

Logging

Metrics

Execution traces

✔ Evaluation

Performance metrics (wait time reduction, bed occupancy accuracy)

✔ Deployment

Hugging Face Spaces

Free tier

Gradio UI frontend

Runs the exact same orchestration as the notebook demo

🏗 Project Structure
hospital-patient-flow/
├─ README.md
├─ requirements.txt
├─ src/
│  ├─ agents/
│  │  ├─ orchestrator_agent.py
│  │  ├─ patient_tracking_agent.py
│  │  ├─ resource_management_agent.py
│  │  ├─ scheduling_agent.py
│  │  └─ alerting_agent.py
│  ├─ tools/
│  │  ├─ fhir_mock.py
│  │  ├─ bed_manager.py
│  │  ├─ scheduler_tool.py
│  │  └─ notifier.py
│  ├─ memory/
│  │  └─ memory_bank.py
│  ├─ utils/
│  │  └─ metrics.py
│  ├─ api/
│  │  └─ server.py
│  └─ dashboard/
│     └─ gradio_app.py
├─ notebooks/
│  └─ demo_kaggle_notebook.ipynb
├─ submission/
│  ├─ writeup.md
│  └─ video_script.md
└─ tests/

🚀 Getting Started
1. Clone the Repository
git clone https://github.com/kollatikamakshi/hospital-patient-flow
cd hospital-patient-flow

2. Install Requirements
pip install -r requirements.txt

3. Run the Multi-Agent System Locally
python src/api/server.py


This starts a FastAPI endpoint (/admit) for local testing.

🌐 Deployment (Hugging Face Spaces)

This project includes a free-tier Gradio UI.

To run it locally:

python src/dashboard/gradio_app.py


To deploy:

Create a Space:
https://huggingface.co/spaces

Choose:

SDK: Gradio

Hardware: CPU Basic (Free)

Import your GitHub repo

Set entrypoint to:

src/dashboard/gradio_app.py


Done! demo is now live.


📊 Evaluation Metrics

We evaluate the system using:

🏥 Patient Flow Metrics

Average admission time

Ward allocation accuracy

Scheduling delay reduction

🧠 Agentic Performance Metrics

Agent execution trace

Tool call success rate

Memory usage & hits

Metrics implementation:
src/utils/metrics.py

🛠 Tech Stack
AI & Agents

Google Gemini 2.0 Flash

Google ADK (Agent Development Kit)

Frameworks & Tools

Python 3.10+

FastAPI

Gradio

Hugging Face Spaces

Pandas

AsyncIO

Streamlit (optional)

MCP Tools

DevOps

GitHub Actions CI/CD

Dockerfile (optional deployment)

✨ Results

This system:

Reduces bed allocation conflicts

Improves wait times

Automates reporting

Detects bottlenecks early

Runs on free-tier compute

Demonstrates multi-agent intelligence end to end

Perfect for Kaggle’s Agents for Good track.

🏁 Conclusion

This project shows how agentic AI can dramatically improve hospital operations using:

Multi-agent collaboration

Real-time decision-making

Tool-driven execution

Memory-enhanced reasoning

Practical deployment

It demonstrates the full capability of the ADK while remaining simple, modular, and deployable on free-tier infrastructure.