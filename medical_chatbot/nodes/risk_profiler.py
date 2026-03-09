from google import genai
from state import PrescriptionState

def risk_profiler_node(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Analyze medicine list and determine patient risk level: LOW, MEDIUM, HIGH.
    \"\"\"
    print("--- RUNNING RISK PROFILER ---")
    medicines = state.get("medicines", [])
    
    if not medicines:
        print("No medicines to profile.")
        return {}
        
    prompt = f\"\"\"
    Based on the following list of medicines: {medicines}
    Determine the patient risk level as ONLY one of these words: LOW, MEDIUM, HIGH.
    Do not return any other text.
    \"\"\"
    
    client = genai.Client()
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=prompt
    )
    
    risk_level = response.text.strip().upper()
    print(f"Assigned Risk Level: {risk_level}")
    
    # State update could include risk level if added to TypedDict
    return {}
