# TripWise – Day 8: Multi-Agent System with Supervisor

## Project Overview

TripWise is an AI-powered travel assistant that helps users plan trips based on their destination, budget, and travel preferences.

In Day 8, we are implementing a **Multi-Agent System** using LangGraph. Multiple specialized agents work together under the coordination of a Supervisor.

## Agents

### 1. Destination Research Agent
- Understands the user's travel request.
- Generates destination-related information.
- Identifies useful details for trip planning.

### 2. Budget Agent
- Analyzes the destination information.
- Creates an estimated travel budget.
- Considers travel expenses and other costs.

### 3. Itinerary Agent
- Uses destination information and the budget plan.
- Generates a basic travel itinerary.

### 4. Supervisor
- Coordinates all agents.
- Checks which task needs to be completed.
- Routes execution to the appropriate agent.
- Stops the workflow when all tasks are completed.

## Workflow

```text
User Request
     |
     v
  Supervisor
     |
     v
Research Agent
     |
     v
  Supervisor
     |
     v
 Budget Agent
     |
     v
  Supervisor
     |
     v
Itinerary Agent
     |
     v
  Supervisor
     |
     v
   FINISH
```

## Project Structure

```text
tripwise-day8/
│
├── task.py
├── .env
├── .gitignore
└── requirements.txt
```

## Technologies Used

- Python
- LangGraph
- LangChain Groq
- Groq LLM
- python-dotenv

## Installation

### 1. Create a Virtual Environment

```bash
python -m venv .venv
```

### 2. Activate the Environment

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your Groq API key.

**Important:** Never upload your `.env` file or API key to GitHub.

## Run the Project

```bash
python task.py
```

Enter your travel request when prompted.

The agents will work together to generate:
1. Destination information
2. Estimated budget
3. Travel itinerary
4. Execution logs

## Key Concepts Learned

- Multi-Agent Architecture
- Agent Responsibilities
- Shared State
- Supervisor Pattern
- Conditional Routing
- LangGraph StateGraph
- Workflow Execution
- Recursion Limit
- Execution Logging

## Learning Outcome

This project demonstrates how multiple specialized AI agents can collaborate to complete a complex task.

Instead of building one agent to handle everything, TripWise divides travel planning into smaller responsibilities and coordinates them using a Supervisor.

**Day 8 Focus:** Building an AI workforce where multiple agents work together under one Supervisor.
