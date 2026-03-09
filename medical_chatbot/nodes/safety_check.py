import os
from google import genai
from state import PrescriptionState

def load_text_file(filename):
    filepath = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    with open(filepath, 'r') as f:
        return f.read()

def safety_check_node(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Check OTC status, dosage limits, and interactions using text files.
    \"\"\"
    print("--- RUNNING SAFETY CHECK ---")
    medicines = state.get("medicines", [])
    
    if not medicines:
        print("No medicines to check.")
        return {}
        
    otc_list = load_text_file('otc_list.txt')
    dosage_rules = load_text_file('dosage_rules.txt')
    drug_interactions = load_text_file('drug_interactions.txt')
    
    prompt = f\"\"\"
    Analyze this list of prescribed medicines: {medicines}
    
    Against the following rules:
    OTC List: {otc_list}
    Dosage Rules: {dosage_rules}
    Drug Interactions: {drug_interactions}
    
    Return a brief text summary of any identified safety warnings, dosage violations, or interactions.
    If none, state "Safety Check: All clear."
    \"\"\"
    
    client = genai.Client()
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=prompt
    )
    
    print("\\n[SAFETY WARNINGS]")
    print(response.text)
    print("-------------------")
    
    # We could store warnings in state if we wanted to
    return {}
