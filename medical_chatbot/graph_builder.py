from langgraph.graph import StateGraph, START, END
from state import PrescriptionState

from nodes.gemini_extractor import extract_prescription
from nodes.medicine_parser import parse_medicines
from nodes.sql_storage import sql_storage_node
from nodes.pinecone_store import pinecone_storage_node
from nodes.safety_check import safety_check_node
from nodes.risk_profiler import risk_profiler_node
from nodes.calendar_node import calendar_node

def route_optional_nodes(state: PrescriptionState):
    routes = []
    if state.get("safety_enabled"):
        routes.append("safety_check_node")
    if state.get("risk_enabled"):
        routes.append("risk_profiler_node")
    if state.get("calendar_enabled"):
        routes.append("calendar_node")
        
    if not routes:
        return ["__end__"]
    return routes

def build_graph() -> StateGraph:
    graph = StateGraph(PrescriptionState)
    
    # Add Nodes
    graph.add_node("extract_prescription", extract_prescription)
    graph.add_node("parse_medicines", parse_medicines)
    graph.add_node("sql_storage_node", sql_storage_node)
    graph.add_node("pinecone_storage_node", pinecone_storage_node)
    
    graph.add_node("safety_check_node", safety_check_node)
    graph.add_node("risk_profiler_node", risk_profiler_node)
    graph.add_node("calendar_node", calendar_node)
    
    # Core Pipeline Edges
    graph.add_edge(START, "extract_prescription")
    graph.add_edge("extract_prescription", "parse_medicines")
    graph.add_edge("parse_medicines", "sql_storage_node")
    graph.add_edge("sql_storage_node", "pinecone_storage_node")
    
    # Conditional Edges for Optional Nodes
    graph.add_conditional_edges(
        "pinecone_storage_node",
        route_optional_nodes,
        {
            "safety_check_node": "safety_check_node",
            "risk_profiler_node": "risk_profiler_node",
            "calendar_node": "calendar_node",
            "__end__": END
        }
    )
    
    # Edges from Optional Nodes to END
    graph.add_edge("safety_check_node", END)
    graph.add_edge("risk_profiler_node", END)
    graph.add_edge("calendar_node", END)
    
    return graph.compile()
