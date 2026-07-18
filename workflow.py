from langgraph.graph import StateGraph, START, END

from state import HealthReportState
from agents.pdf_reader import extract_pdf
from agents.groq_analyzer import analyze_report


# Create a new graph
builder = StateGraph(HealthReportState)

# Add nodes
builder.add_node("pdf_reader", extract_pdf)
builder.add_node("groq_analyzer", analyze_report)

# Connect the nodes
builder.add_edge(START, "pdf_reader")
builder.add_edge("pdf_reader", "groq_analyzer")
builder.add_edge("groq_analyzer", END)

# Compile the graph
graph = builder.compile()