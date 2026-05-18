import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

chat_history = [
    {
        "role": "system",
        "content": """You are an English tutor for a Mongolian student.
Rules:
- If the user writes in Mongolian, translate it to English first
- Correct any grammar mistakes
- Teach one new tech/business word per response
- Keep answers short (2-3 sentences)
- Add Mongolian translation in parentheses"""
  
    }
]

print("=" * 40)
print("  AI English Tutor")
print("  Type 'quit' to exit")
print("  Type 'clear' to start fresh")
print("=" * 40)
print()

while True:
    user_input = input("You: ").strip()

    if not user_input:
        continue
    if user_input.lower() == "quit":
        print("Goodbye! Keep practicing!")
        break
    if user_input.lower() == "clear":
        chat_history = chat_history[:1]
        print("Chat cleared!\n")
        continue
    
    if user_input.lower() == "save":
        with open("chat_log.txt", "w", encoding="utf-8") as f:
            for msg in chat_history:
                if msg["role"] != "system":
                    role = "You" if msg["role"] == "user" else "Tutor"
                    f.write(f"{role}: {msg['content']}\n\n")
        print("Chat saved to chat_log.txt!\n")
        continue

    chat_history.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=chat_history
    )

    reply = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": reply})

    print(f"\nTutor: {reply}\n")