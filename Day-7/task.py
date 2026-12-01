"""Day 7: AI Travel Assistant with Human-in-the-Loop.
Install: python -m pip install langgraph langchain-groq python-dotenv
Set GROQ_API_KEY in .env. Optionally set GROQ_MODEL to an available chat model.
Run: python task.py
"""
import os
from typing import TypedDict
from uuid import uuid4
from dotenv import load_dotenv
from groq import Groq
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

class TravelState(TypedDict, total=False):
    destination: str
    days: int
    travelers: int
    budget: float
    research: str
    estimated_cost: float
    itinerary: str
    approved: bool
    final_message: str

def build_graph(llm):
    def research_agent(state):
        print('Research Agent is working...')
        return {'research': llm.invoke(f"Suggest attractions, local food and travel tips for {state['destination']}. Clearly label unverified information.").content}

    def budget_agent(state):
        print('Budget Agent is working...')
        rooms = (state['travelers'] + 1) // 2
        cost = rooms * max(state['days'] - 1, 0) * 1500 + state['days'] * state['travelers'] * 500 + state['travelers'] * 1500
        return {'estimated_cost': cost}

    def planner_agent(state):
        print('Planner Agent is working...')
        return {'itinerary': llm.invoke(f"Create a {state['days']}-day itinerary for {state['travelers']} travelers in {state['destination']}. Budget INR {state['budget']}; illustrative estimated cost INR {state['estimated_cost']}. Mention any budget excess. Research: {state['research']}. Do not claim live prices or confirmed bookings.").content}

    def approval_node(state):
        answer = interrupt({'question': 'Approve this travel plan?', 'itinerary': state['itinerary'], 'estimated_cost': state['estimated_cost']})
        return {'approved': answer is True}

    def approved_node(state):
        return {'final_message': 'Travel plan approved successfully! No bookings were made.'}

    def rejected_node(state):
        return {'final_message': 'Travel plan rejected.'}

    builder = StateGraph(TravelState)
    for name, node in [('research', research_agent), ('budget', budget_agent), ('planner', planner_agent), ('approval', approval_node), ('approved', approved_node), ('rejected', rejected_node)]:
        builder.add_node(name, node)
    builder.add_edge(START, 'research')
    builder.add_edge('research', 'budget')
    builder.add_edge('budget', 'planner')
    builder.add_edge('planner', 'approval')
    builder.add_conditional_edges('approval', lambda s: 'approved' if s['approved'] else 'rejected', {'approved': 'approved', 'rejected': 'rejected'})
    builder.add_edge('approved', END)
    builder.add_edge('rejected', END)
    return builder.compile(checkpointer=InMemorySaver())

def main():
    load_dotenv()
    if not os.getenv('GROQ_API_KEY'):
        print('Set GROQ_API_KEY in your private .env file first.')
        return
    try:
        models = [m.id for m in Groq().models.list().data]
        model = os.getenv('GROQ_MODEL')
        if not model:
            print('Available models:', '\n'.join(models), sep='\n')
            model = input('Enter an available text chat model ID: ').strip()
        if model not in models:
            print('Model unavailable. Select an ID from the available models.')
            return
        llm = ChatGroq(model=model, temperature=0.3)
        destination = input('Destination: ').strip()
        days = int(input('Days: '))
        travelers = int(input('Travelers: '))
        budget = float(input('Budget (INR): '))
        if not destination or min(days, travelers, budget) <= 0:
            print('Enter valid positive travel details.')
            return
        graph = build_graph(llm)
        config = {'configurable': {'thread_id': str(uuid4())}}
        result = graph.invoke({'destination': destination, 'days': days, 'travelers': travelers, 'budget': budget}, config=config)
        print('\nIllustrative estimated cost (INR):', result['estimated_cost'])
        print(result['itinerary'])
        if result.get('__interrupt__'):
            choice = input('Approve plan (yes/no)? ').strip().lower()
            while choice not in ('yes', 'no'):
                choice = input('Enter yes or no: ').strip().lower()
            result = graph.invoke(Command(resume=choice == 'yes'), config=config)
            print(result['final_message'])
    except Exception as exc:
        print(f'Execution failed ({type(exc).__name__}): {exc}')

if __name__ == '__main__':
    main()
