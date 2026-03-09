import google.generativeai as genai
import os

from memory.sqlite_memory import save_memory

genai.configure(api_key, os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash-lite")

def memory_summerizer(state):
    important_date = {
        "medicines": state["medicines"],
        "risks": state["patient_risk"],
    }

    prompt = f""""
    summarize this prescription result inn SHORT KEYWORDS:

    Rules:
    - only important medical words
    - remove filler words
    - minimal tokens
    - LLM readable memory
    
    Example Format:
    "Paracetamol 500mg fever OTC safe
    
    Data:
    {important_date} 
    """
   
    respone = model.generate_content(prompt)
    summary = respone.text
    save_memory(summary)

    state["summerized_memory"] = summary
    
    return state
   