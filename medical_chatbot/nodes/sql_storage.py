from state import PrescriptionState
from memory.sqlite_memory import insert_prescription, init_db

def sql_storage_node(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Stores medicines as JSON inside SQLite database table called prescriptions.
    Return inserted record ID.
    \"\"\"
    print("--- STORING IN SQLITE ---")
    medicines = state.get("medicines", [])
    
    if not medicines:
        print("No medicines to store.")
        return {"sql_id": None}
        
    init_db()
    record_id = insert_prescription(medicines)
    print(f"Stored {len(medicines)} medicines with ID: {record_id}")
    return {"sql_id": record_id}
