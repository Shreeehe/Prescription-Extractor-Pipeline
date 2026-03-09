import os
from memory.pinecone_vector import query_medicines
from memory.sqlite_memory import get_all_prescriptions

def start_chat():
    print("=========================================")
    print("Welcome to AI Medical Prescription Chatbot")
    print("=========================================\\n")
    
    while True:
        print("Choose an option:")
        print("1. Query stored medicines (via Pinecone/SQLite)")
        print("2. Exit chatbot")
        
        choice = input("> ").strip()
        
        if choice == '1':
            query = input("Ask a question (e.g., 'What medicines were in my last prescription?', 'Search medicines for fever')\\n> ")
            if "last prescription" in query.lower():
                prescriptions = get_all_prescriptions()
                if not prescriptions:
                    print("\\nNo prescriptions stored yet.\\n")
                else:
                    last_id = max(prescriptions.keys())
                    print(f"\\nLast prescription (ID: {last_id}) contained:")
                    for med in prescriptions[last_id]:
                        print(f"- {med.get('name')} {med.get('dose')} {med.get('frequency')}")
                    print("\\n")
            else:
                try:
                    results = query_medicines(query)
                    print("\\nFound the following matching medicines from your history:")
                    for match in results:
                        name = match.get('name')
                        dose = match.get('dose')
                        freq = match.get('frequency')
                        pid = match.get('prescription_id')
                        print(f"- {name} {dose} {freq} (from Prescription #{pid})")
                    print("\\n")
                except Exception as e:
                    print(f"Error querying vector db: {e}")
        elif choice == '2':
            break
        else:
            print("Invalid choice.")
