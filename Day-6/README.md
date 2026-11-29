# Day 06 – AI Workflows with LangGraph

## Project: TripWise AI Travel Workflow

An AI-powered travel assistant that uses LangGraph to classify user requests and dynamically route them to specialized workflow nodes.

## Concepts Covered

- LangGraph StateGraph
- State management using TypedDict
- Nodes and edges
- Conditional routing
- Intent classification
- Graph compilation and execution
- Workflow visualization

## Features

- Automatic user intent classification
- Destination recommendations
- Travel budget estimation
- Day-wise itinerary generation
- General travel assistance
- Interactive chatbot

## Workflow Architecture

User Input → Intent Classification → Conditional Routing → Specialized Node → Response

The workflow dynamically selects one of four specialized nodes:

- Destination Node
- Budget Node
- Itinerary Node
- General Travel Node

## Technologies Used

- Python
- LangGraph
- LangChain
- Groq LLM
- Google Colab

## Learning Outcomes

- Built structured AI workflows using LangGraph.
- Implemented conditional edges for dynamic decision-making.
- Managed shared data using workflow state.
- Integrated LLMs with specialized workflow nodes.
- Visualized and executed graph-based workflows.

## Limitations

Travel budgets are AI-generated estimates rather than verified live prices. RAG and persistent conversation memory are not integrated into this version.

## Conclusion

This project demonstrates how LangGraph enables controlled, modular and intelligent AI workflows through state management and conditional routing.
