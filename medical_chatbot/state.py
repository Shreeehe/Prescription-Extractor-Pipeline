from typing import TypedDict, List

class PrescriptionState(TypedDict):
    image_path: str
    extracted_text: str
    medicines: List[dict]
    sql_id: int
    pinecone_ids: List[str]
    safety_enabled: bool
    calendar_enabled: bool
    risk_enabled: bool
