from langgraph.graph import StateGraph, END

from state import PrescriptionState

from nodes.gemini_extractor import gemini_extractor
from nodes.medicine_parser import medicine_parser
from nodes.otc_checker import otc_checker
from nodes.dosage_checker import dosage_checker
from nodes.interaction_checker import interaction_checker
from nodes.risk_profiler import risk_profiler
from nodes.calendar_scheduler import calendar_scheduler
from nodes.memory_manager import memory_summarizer


def build_graph():

    graph = StateGraph(PrescriptionState)

    # Nodes
    graph.add_node("extract_text", gemini_extractor)
    graph.add_node("parse_medicine", medicine_parser)
    graph.add_node("check_otc", otc_checker)
    graph.add_node("dosage_check", dosage_checker)
    graph.add_node("interaction_check", interaction_checker)
    graph.add_node("risk_profile", risk_profiler)
    graph.add_node("calendar_schedule", calendar_scheduler)
    graph.add_node("save_memory", memory_summarizer)

    # Entry point
    graph.set_entry_point("extract_text")

    # Flow
    graph.add_edge("extract_text", "parse_medicine")

    graph.add_edge("parse_medicine", "check_otc")

    graph.add_edge("check_otc", "dosage_check")

    graph.add_edge("dosage_check", "interaction_check")

    graph.add_edge("interaction_check", "risk_profile")

    graph.add_edge("risk_profile", "calendar_schedule")

    graph.add_edge("calendar_schedule", "save_memory")

    graph.add_edge("save_memory", END)

    return graph.compile()