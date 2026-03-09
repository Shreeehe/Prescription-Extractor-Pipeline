from state import PrescriptionState

def calendar_node(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Generate reminder events for medicines based on frequency.
    \"\"\"
    print("--- GENERATING CALENDAR EVENTS ---")
    medicines = state.get("medicines", [])
    
    events = []
    for med in medicines:
        name = med.get("name", "Unknown")
        freq = med.get("frequency", "Unknown frequency")
        
        events.append(f"Reminder set for {name} ({freq})")
        
    print("\\n[CALENDAR REMINDERS]")
    for event in events:
        print(f"- {event}")
    print("----------------------")
        
    return {}
