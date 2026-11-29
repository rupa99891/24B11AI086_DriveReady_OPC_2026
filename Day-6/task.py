# !pip install -q langgraph langchain langchain-groq

import os

from typing import TypedDict
from google.colab import userdata
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2
)

print("Setup successful!")

class TravelState(TypedDict):
    user_input: str
    intent: str
    response: str

def classify_intent(state: TravelState):

    prompt = f"""
    Classify the following travel request into
    exactly one category:

    destination
    budget
    itinerary
    general

    Return only the category name.

    Request: {state['user_input']}
    """

    intent = llm.invoke(prompt).content.strip().lower()

    if intent not in [
        "destination", "budget", "itinerary", "general"
    ]:
        intent = "general"

    return {"intent": intent}

result = classify_intent({
    "user_input": "Plan a 3-day trip to Araku Valley",
    "intent": "",
    "response": ""
})

print(result)

def destination_node(state: TravelState):
    prompt = f"""
    Recommend suitable travel destinations for:
    {state['user_input']}

    Include destination, attractions and best visiting season.
    """

    return {"response": llm.invoke(prompt).content}

def budget_node(state: TravelState):
    prompt = f"""
    Estimate the travel budget for:
    {state['user_input']}

    Include accommodation, food, transportation,
    sightseeing and total estimated cost in INR.

    Clearly state assumptions and approximate prices.
    Ask for essential missing details.
    """

    return {"response": llm.invoke(prompt).content}

def itinerary_node(state: TravelState):
    prompt = f"""
    Create a day-wise travel itinerary for:
    {state['user_input']}

    Include morning, afternoon and evening activities.
    Do not claim confirmed bookings.
    """

    return {"response": llm.invoke(prompt).content}

def general_node(state: TravelState):
    prompt = f"""
    You are TripWise AI Travel Assistant.
    Answer the following request:

    {state['user_input']}
    """

    return {"response": llm.invoke(prompt).content}

def route_intent(state: TravelState):
    return state["intent"]

workflow = StateGraph(TravelState)

# Add nodes
workflow.add_node("classify", classify_intent)
workflow.add_node("destination", destination_node)
workflow.add_node("budget", budget_node)
workflow.add_node("itinerary", itinerary_node)
workflow.add_node("general", general_node)

# Entry point
workflow.add_edge(START, "classify")

# Conditional edges
workflow.add_conditional_edges(
    "classify",
    route_intent,
    {
        "destination": "destination",
        "budget": "budget",
        "itinerary": "itinerary",
        "general": "general"
    }
)

# Exit points
workflow.add_edge("destination", END)
workflow.add_edge("budget", END)
workflow.add_edge("itinerary", END)
workflow.add_edge("general", END)

# Compile workflow
app = workflow.compile()

print("Workflow created successfully!")

from IPython.display import Image, display

display(Image(app.get_graph().draw_mermaid_png()))

def run_workflow(message):

    result = app.invoke({
        "user_input": message,
        "intent": "",
        "response": ""
    })

    print("User:", message)
    print("Selected Node:", result["intent"])
    print("Response:", result["response"])
    print("-" * 60)

run_workflow("Suggest destinations for nature lovers")

run_workflow("Calculate budget for a 3-day Araku trip for 2 people")

run_workflow("Plan a 3-day Hyderabad itinerary")

run_workflow("What should I carry while travelling?")

print("Welcome to TripWise AI Workflow!")

while True:

    query = input("You: ")

    if query.lower().strip() == "exit":
        print("TripWise: Happy travelling!")
        break

    if query.strip():
        run_workflow(query)

