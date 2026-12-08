
from services.rag_service import answer_question

print("===== DocuMind RAG Assistant =====")
print("Ask questions about your uploaded PDF.")
print("Type 'exit' to quit.\n")

while True:
    question = input("Ask a question about your PDF: ")

    if question.lower().strip() == "exit":
        print("Goodbye!")
        break

    if not question.strip():
        continue

    try:
        answer = answer_question(question)

        print("\n===== AI ANSWER =====")
        print(answer)
        print("\n" + "-" * 50)

    except Exception as e:
        print("Error:", e)
