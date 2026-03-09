import json
from google import genai
from state import PrescriptionState

def parse_medicines(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Uses Gemini to parse the raw text into structured JSON.
    Expected format: [ {"name":"Paracetamol","dose":"500mg","frequency":"2 times daily"} ]
    \"\"\"
    print("--- PARSING MEDICINES ---")
    extracted_text = state.get("extracted_text", "")
    
    if "Error" in extracted_text or not extracted_text:
        return {"medicines": []}
        
    client = genai.Client()
    
    prompt = f\"\"\"
    Based on the following prescription text, extract the list of medicines, their doses, and frequency.
    Return ONLY a valid JSON array of objects with keys: "name", "dose", "frequency".
    Do not wrap in markdown tags like ```json. Return raw JSON.
    
    Prescription Text:
    {extracted_text}
    \"\"\"
    
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=prompt
    )
    
    raw_json = response.text.strip()
    # Remove markdown codeblocks if model hallucinated them
    if raw_json.startswith("```json"):
        raw_json = raw_json[7:]
    if raw_json.endswith("```"):
        raw_json = raw_json[:-3]
        
    try:
        medicines = json.loads(raw_json)
    except json.JSONDecodeError:
        print("Failed to parse JSON, falling back to empty list.")
        medicines = []
        
    return {"medicines": medicines}
