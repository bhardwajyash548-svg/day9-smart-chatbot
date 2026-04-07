from openai import OpenAI

client = OpenAI()

print("🤖 AI Chatbot Started (type 'exit' to quit)")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("AI: Bye! 👋")
        break

    response = client.chat.completions.create(model="gpt-4o-mini",messages=[{"role": "system", "content": "You are a helpful AI assistant."},{"role": "user", "content": user_input}])

    answer = response.choices[0].message.content

    print("AI:", answer)
