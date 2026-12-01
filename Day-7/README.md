# Day 07 – AI Travel Assistant with Human-in-the-Loop

## Project Overview

An AI-powered Travel Assistant demonstrating multi-agent workflows using LangGraph and Groq. The system generates destination information, calculates estimated travel expenses, creates a personalized itinerary, and waits for human approval before completing the workflow.

## Concepts Covered

- Multi-Agent Workflows
- Agent Hand-off through Shared State
- LangGraph Nodes and Edges
- State Management
- Checkpointing
- Human-in-the-Loop (HITL)
- Interrupt and Resume
- Conditional Routing
- Environment Variables and API Key Management
- Error Handling

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- Python-dotenv
- VS Code
- GitHub

## Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Research Agent | Generates destination information and travel suggestions |
| Budget Agent | Calculates estimated travel expenses |
| Planner Agent | Creates a day-wise travel itinerary |
| Approval Node | Waits for human approval |
| Final Node | Displays the approval or rejection status |

## Workflow Architecture

```mermaid
flowchart TD
    A[START] --> B[Research Agent]
    B --> C[Budget Agent]
    C --> D[Planner Agent]
    D --> E{Human Approval}
    E -->|Approved| F[Plan Approved]
    E -->|Rejected| G[Plan Rejected]
    F --> H[END]
    G --> H
```

## Key Features

- Specialized agents with individual responsibilities.
- Shared state for communication between agents.
- Automated travel budget estimation.
- Personalized day-wise itinerary generation.
- Checkpointing using InMemorySaver.
- Human approval before workflow completion.
- Workflow pause using `interrupt()`.
- Workflow continuation using `Command(resume=...)`.
- Available Groq model selection.

## Project Structure

```text
Day-07/
├── task.py
└── README.md
```

## Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Install required dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install langgraph langchain-groq python-dotenv
```

### 3. Configure API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Optionally configure `GROQ_MODEL` with an available text chat model ID.

Never upload API keys to GitHub.

### 4. Run the Application

```powershell
.\.venv\Scripts\python.exe task.py
```

## Example Input

```text
Destination: Goa
Number of Days: 3
Number of Travelers: 2
Budget: Rs. 20000
```

## Example Output

```text
Research Agent is working...
Budget Agent is working...
Planner Agent is working...

Destination: Goa
Estimated Cost: Rs. 9000

Travel Itinerary:
Day 1: Explore beaches and local food.
Day 2: Visit historical attractions.
Day 3: Shopping and departure.

Do you approve this plan? (yes/no): yes

Travel plan approved successfully! No bookings were made.
```

## Human-in-the-Loop (HITL)

Human-in-the-Loop allows users to review and approve AI-generated decisions.

The workflow pauses using `interrupt()` and saves its current state using a checkpointer. After receiving human approval, the workflow resumes using `Command(resume=...)`.

This approach provides greater control over AI workflows.

## Learning Outcomes

- Understood how multiple agents work together.
- Learned how agents communicate through shared state.
- Implemented graph-based workflows using LangGraph.
- Understood checkpointing and state persistence during
