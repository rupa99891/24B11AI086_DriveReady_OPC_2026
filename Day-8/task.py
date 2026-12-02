import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

load_dotenv()

# Initialize the language model.
# Make sure GROQ_API_KEY is set in your .env file.
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
)


# 1. Shared state: information passed between all agents.
class TripState(TypedDict):
    request: str
    destination_info: str
    budget_plan: str
    itinerary: str
    next_agent: str
    logs: list[str]


# 2. Destination Research Agent
def research_agent(state: TripState):
    print("\n[Research Agent] Working...")

    prompt = f"""
You are a travel research agent.
Research useful travel information for this request:
{state['request']}

Include famous places, activities, and travel suggestions.
If you are uncertain about current facts, clearly say so.
"""
    response = llm.invoke(prompt).content

    return {
        "destination_info": response,
        "logs": state["logs"] + ["Research Agent completed"],
    }


# 3. Budget Agent
def budget_agent(state: TripState):
    print("\n[Budget Agent] Working...")

    prompt = f"""
You are a travel budget agent.

User request:
{state['request']}

Destination information:
{state['destination_info']}

Estimate accommodation, food, transport, and other expenses.
Try to respect the user's stated budget. Clearly label estimates.
"""
    response = llm.invoke(prompt).content

    return {
        "budget_plan": response,
        "logs": state["logs"] + ["Budget Agent completed"],
    }


# 4. Itinerary Agent
def itinerary_agent(state: TripState):
    print("\n[Itinerary Agent] Working...")

    prompt = f"""
You are a travel itinerary agent.

User request:
{state['request']}

Destination information:
{state['destination_info']}

Budget plan:
{state['budget_plan']}

Create a practical day-wise itinerary.
"""
    response = llm.invoke(prompt).content

    return {
        "itinerary": response,
        "logs": state["logs"] + ["Itinerary Agent completed"],
    }


# 5. Supervisor: chooses which agent should work next.
def supervisor(state: TripState):
    print("\n[Supervisor] Deciding the next agent...")

    if not state["destination_info"]:
        next_agent = "research"
    elif not state["budget_plan"]:
        next_agent = "budget"
    elif not state["itinerary"]:
        next_agent = "itinerary"
    else:
        next_agent = "finish"

    print(f"[Supervisor] Next: {next_agent}")

    return {
        "next_agent": next_agent,
        "logs": state["logs"] + [f"Supervisor selected: {next_agent}"],
    }


# 6. Build the LangGraph workflow.
builder = StateGraph(TripState)

builder.add_node("supervisor", supervisor)
builder.add_node("research", research_agent)
builder.add_node("budget", budget_agent)
builder.add_node("itinerary", itinerary_agent)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    lambda state: state["next_agent"],
    {
        "research": "research",
        "budget": "budget",
        "itinerary": "itinerary",
        "finish": END,
    },
)

# After each agent finishes, control returns to the supervisor.
builder.add_edge("research", "supervisor")
builder.add_edge("budget", "supervisor")
builder.add_edge("itinerary", "supervisor")

# Compile with a recursion limit at invocation time as an additional safety stop.
app = builder.compile()


# 7. Run the application.
if __name__ == "__main__":
    user_request = input("Enter your trip request: ").strip()

    if not user_request:
        raise SystemExit("Please enter a trip request.")

    initial_state: TripState = {
        "request": user_request,
        "destination_info": "",
        "budget_plan": "",
        "itinerary": "",
        "next_agent": "",
        "logs": [],
    }

    result = app.invoke(
        initial_state,
        config={"recursion_limit": 12},
    )

    print("\n========== DESTINATION INFORMATION ==========")
    print(result["destination_info"])

    print("\n========== BUDGET PLAN ==========")
    print(result["budget_plan"])

    print("\n========== FINAL ITINERARY ==========")
    print(result["itinerary"])

    print("\n========== EXECUTION LOGS ==========")
    for log in result["logs"]:
        print("-", log)
