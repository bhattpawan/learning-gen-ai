import ollama

MODEL = "gemma4:e2b"

messages = [{"role": "system", "content": "You are a helpful AI assistant."}]

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(model=MODEL, messages=messages, stream=True)

    answer = ""

    print("AI:", end=" ", flush=True)

    for chunk in response:
        message = chunk["message"]["content"]
        print(message, end="", flush=True)
        answer += message

    print()  # Print a newline after the streamed response

    messages.append({"role": "assistant", "content": answer})
