def risk_profiler(state):

    medicines = state["medicines"]
    interactions = state["interaction_results"]

    risk = "LOW"

    if interactions:
        risk = "MEDIUM"

    if any("danger" in str(v).lower() for v in interactions.values()):
        risk = "HIGH"

    state["patient_risk"] = {
        "risk_level": risk,
        "medicine_count": len(medicines)
    }

    return state