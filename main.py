from graph_builder import build_graph
from memory.sqlite_memory import init_db


def run():

    # initialize memory database
    init_db()

    graph = build_graph()

    initial_state = {

        "image_path": "prescription_sample.jpg",

        "extracted_text": "",

        "medicines": [],

        "otc_results": {},

        "dosage_check": {},

        "interaction_results": {},

        "patient_risk": {},

        "calendar_events": [],

        "summarized_memory": ""
    }

    result = graph.invoke(initial_state)

    print("\nFINAL OUTPUT\n")
    print(result)


if __name__ == "__main__":
    run()