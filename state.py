from typing import TypedDict, List, Dict
class PrescriptionsState(TypedDict):
    image_path: str
    extracted_text: str
    medicines: List[Dict]
    otc_results: Dict
    dosage_check: Dict
    interaction_results: Dict
    patient_risk: Dict
    calender_events: List[Dict]
    summerized_memory = str