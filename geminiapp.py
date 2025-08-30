import google.generativeai as genai

genai.configure(api_key="your api key")

model = genai.GenerativeModel('gemini-2.0-flash')

chat_history = []

while True:
    q = input("You: ")
    chat_history.append(f"User: {q}")
    prompt = "\n".join(chat_history) + "\nAI:"
    response = model.generate_content(prompt)
    chat_history.append(f"AI: {response.text}")
    print(f"AI: {response.text}")
    if q.lower() == "exit":
        break
c