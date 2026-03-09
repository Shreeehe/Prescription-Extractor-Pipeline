from state import PrescriptionState
from memory.pinecone_vector import insert_medicines_vectors

def pinecone_storage_node(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Create embeddings for each medicine entry and store them in Pinecone.
    \"\"\"
    print("--- STORING IN PINECONE ---")
    medicines = state.get("medicines", [])
    sql_id = state.get("sql_id")
    
    if not medicines or not sql_id:
        print("No medicines or sql_id available for Pinecone storage.")
        return {"pinecone_ids": []}
        
    try:
        pinecone_ids = insert_medicines_vectors(medicines, sql_id)
        print(f"Stored {len(pinecone_ids)} vectors in Pinecone.")
        return {"pinecone_ids": pinecone_ids}
    except Exception as e:
        print(f"Error storing in Pinecone: {e}")
        return {"pinecone_ids": []}
