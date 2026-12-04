import ollama

MODEL = "gemma4:e2b"

messages = [{"role": "system", "content": "You are a helpful AI assistant."}]

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(model=MODEL, messages=messages)

    answer = response.message.content

    print("AI:", answer)

    messages.append({"role": "assistant", "content": answer})
