import urllib.request
import json
from academic_data import academic_data

print("================================")
print("       R25 ACADEMIC BOT")
print("================================")
print("Ask questions about your academics!")
print("Type 'exit' to stop.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Thank you for using R25 Academic Bot!")
        break

    context = json.dumps(academic_data, indent=2)

    prompt = f"""
    You are R25 Academic Assistant for MLRITM students.

    Use the following academic information to answer questions:

    {context}

    Student question: {question}

    Explain clearly in simple language.
    """

    data = {
        "model": "llama3.2:3b",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    try:
        req = urllib.request.Request(
            "http://localhost:11434/api/chat",
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )

        response = urllib.request.urlopen(req)
        result = json.loads(response.read().decode("utf-8"))

        print("\nBot:", result["message"]["content"])

    except Exception as e:
        print("Error:", e)