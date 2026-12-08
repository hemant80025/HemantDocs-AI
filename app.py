
from services.gemini_service import create_chat, send_message
from services.history_service import load_history, save_history, clear_history

print("===== DocuMind AI Assistant =====")

instruction = """
You are a programming teacher.
Explain everything in simple English.
Use practical examples.
Keep answers concise.
"""

chat = create_chat(instruction)

# Load previously saved history
history = load_history()

while True:
    prompt = input("\nAsk your question: ")

    if prompt.lower() == "exit":
        print("Goodbye!")
        break

    if not prompt.strip():
        continue

    if prompt.lower() == "/history":
        if not history:
            print("No conversation history.")
        else:
            for message in history:
                print(f"\n{message['role']}: {message['content']}")
        continue

    if prompt.lower() == "/clear":
        chat = create_chat(instruction)
        history.clear()
        clear_history()
        print("Conversation history cleared!")
        continue

    print("\nGemini Response:")

    answer = send_message(chat, prompt)

    if answer:
        history.append({
            "role": "You",
            "content": prompt
        })

        history.append({
            "role": "AI",
            "content": answer
        })

        # Save history permanently
        save_history(history)
