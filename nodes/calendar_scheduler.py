from datetime import datetime


def calendar_scheduler(state):

    medicines = state["medicines"]

    events = []

    for med in medicines:

        event = {
            "medicine": med["name"],
            "dose": med.get("dose", ""),
            "time": med.get("frequency", ""),
            "created_at": str(datetime.now())
        }

        events.append(event)

    state["calendar_events"] = events

    return state