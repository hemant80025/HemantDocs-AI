
from google import genai
from google.genai import errors

from config.settings import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def create_chat(system_instruction=None):
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config={
            "system_instruction": system_instruction
        } if system_instruction else None
    )

    return chat





def send_message(chat, prompt):
    try:
        answer = ""

        for chunk in chat.send_message_stream(prompt):
            if chunk.text:
                print(chunk.text, end="", flush=True)
                answer += chunk.text

        print()
        return answer

    except errors.APIError as e:
        print(f"\nGemini API error ({e.code}): {e.message}")
        return ""

    except Exception as e:
        print(f"\nUnexpected error: {e}")
        return ""
