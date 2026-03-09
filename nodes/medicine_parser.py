import google.generativeai as genai
import os
import json

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash-lite")


def medicine_parser(state):

    text = state["extracted_text"]

    prompt = f"""
    From the following prescription text extract medicines.

    Return JSON format:

    [
      {{"name":"medicine","dose":"dosage","frequency":"how often"}}
    ]

    Text:
    {text}
    """

    response = model.generate_content(prompt)

    try:
        medicines = json.loads(response.text)
    except:
        medicines = []

    state["medicines"] = medicines

    return state