import os
from graph_builder import build_graph
from chatbot.chat_interface import start_chat
from dotenv import load_dotenv

def main():
    load_dotenv()
    
    if not os.getenv("GEMINI_API_KEY") or not os.getenv("PINECONE_API_KEY"):
        print("WARNING: API Keys missing in .env file. Please check GEMINI_API_KEY and PINECONE_API_KEY.")
    
    pipeline = build_graph()
    
    print("=========================================")
    print("AI Medical Prescription Chatbot Pipeline")
    print("=========================================\\n")
    
    while True:
        mode = input("Select mode:\\n1. Process new prescription\\n2. Open chatbot\\n3. Exit\\n> ").strip()
        
        if mode == '1':
            image_path = input("Enter path to prescription image: ").strip()
            
            if not os.path.exists(image_path):
                print("Image not found.\\n")
                continue
                
            safety = input("Enable Safety Checks? (y/n): ").strip().lower() == 'y'
            risk = input("Enable Risk Profiler? (y/n): ").strip().lower() == 'y'
            calendar = input("Enable Calendar Reminders? (y/n): ").strip().lower() == 'y'
            
            initial_state = {
                "image_path": image_path,
                "safety_enabled": safety,
                "risk_enabled": risk,
                "calendar_enabled": calendar
            }
            
            print("\\n--- Starting Pipeline ---")
            final_state = pipeline.invoke(initial_state)
            print("--- Pipeline Finished ---\\n")
            
        elif mode == '2':
            start_chat()
        elif mode == '3':
            break
        else:
            print("Invalid input.\\n")

if __name__ == "__main__":
    main()
