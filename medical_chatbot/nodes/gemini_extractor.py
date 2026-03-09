import os
from google import genai
from PIL import Image
from state import PrescriptionState

def extract_prescription(state: PrescriptionState) -> PrescriptionState:
    \"\"\"
    Reads the prescription image and uses Gemini 2.5 Flash Lite to extract raw text.
    \"\"\"
    print("--- EXTRACTING PRESCRIPTION TEXT ---")
    image_path = state.get("image_path")
    
    if not image_path or not os.path.exists(image_path):
        return {"extracted_text": "Error: Image not found."}
        
    client = genai.Client()
    img = Image.open(image_path)
    
    prompt = "Read this prescription and extract all the text carefully. Return only the raw text."
    
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=[prompt, img]
    )
    
    return {"extracted_text": response.text}
