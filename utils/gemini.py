
from google import genai
from google.genai import types


# Maximum output tokens
MAX_OUTPUT_TOKENS = 4000

# Gemini model
MODEL_NAME = "gemini-3.8-flash"


def generate_study_pack(api_key, prompt):

    # Create Gemini client
    client = genai.Client(
        api_key=api_key
    )

    # Send prompt to Gemini
    response = client.models.generate_content(

        model=MODEL_NAME,

        contents=prompt,

        config=types.GenerateContentConfig(

            max_output_tokens=MAX_OUTPUT_TOKENS,

            temperature=0.4
        )
    )

    # Return generated text
    return response.text or ""
