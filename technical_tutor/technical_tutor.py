from openai import OpenAI

MODEL = "qwen2.5:7b"

OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key="ollama"
)

system_prompt = """
You are an expert technical tutor.

When answering:
1. Explain the concept in simple terms.
2. Give an example.
3. Explain why it matters.
4. Keep the answer beginner-friendly.
"""

def answer_q(question):
    response = ollama.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]
    )

    return response.choices[0].message.content


def main():
    print("Technical Tutor")
    print("Type 'quit' to exit.\n")

    while True:
        question = input("Ask a technical question: ")

        if question.lower() == "quit":
            print("Goodbye!")
            break

        answer = answer_q(question)

        print("\nAnswer:\n")
        print(answer)
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    main()