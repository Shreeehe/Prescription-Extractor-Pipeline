import google.generativeai as genai
from PIL import Image
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash-lite")


def gemini_extractor(state):

    image_path = state["image_path"]

    image = Image.open(image_path)

    prompt = """
    Read this medical prescription image and extract all visible text.
    """

    response = model.generate_content([prompt, image])

    state["extracted_text"] = response.text

    return state