from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()
model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=1.5
)

# model = ChatOpenAI()
chat_history = {"user": [], "Ai": []}
messages=[]
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break
    
    chat_history["user"].append(user_input)

    # ✅ spread-based message construction
    # providing structural chat history
    messages = [
        *[{"role": "user", "content": u} for u in chat_history["user"]],
        *[{"role": "assistant", "content": a} for a in chat_history["Ai"]],
    ]

    response = model.invoke(messages)
    ai_message = response.content    

    chat_history["Ai"].append(ai_message)

    print("Assistant:", ai_message)

print(chat_history)
print(f"messages:{messages}")
