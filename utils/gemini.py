
from google import genai

def generate_study_pack(api_key, prompt):

    # Create Gemini client
    client = genai.Client(api_key=api_key)

    # Send prompt to Gemini
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    # Return generated text
    return response.text