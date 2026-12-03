from google import genai
from dotenv import load_dotenv
from google.genai import types
import os

load_dotenv()
api_key = os.getenv(api_key="GEMINI_API_KEY")
if not api_key:
    raise ValueError("Api key not found")

client = genai.Client(api_key=api_key)
print("Chatbot")
print("Type 'exit' to end the conversation")

messages = []

while True:
    user_input = input("YOU:")
    if user_input.lower() == 'exit':
        break

    messages.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_input)]
        )
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        content=messages,
        config=types.GenerateContentConfig(
            system_instructions="You are a helpful AI Assistant",
            max_output_tokens=200,
            temperature=0.8
        )
    )

    answer = response.text

    messages.append(
        types.Content(
            role="model",
            parts=[types.Part.from_text(text=answer)]
        )
    )

    print("Chatbot:", answer)
    print()

client.close()
