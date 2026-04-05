from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

load_dotenv()

model = ChatOpenAI()
# using of inbuilt messages in langchain
chat_history =[
    SystemMessage(content="You are a helpful assistant.")
]
while True:
    user_input = input("User: ")
    chat_history.append(HumanMessage(content=user_input))

    if user_input.lower() == "exit":
        break
    

    response = model.invoke(chat_history) 

    chat_history.append(AIMessage(content=response.content))

    print("Assistant:", response.content)
print(chat_history)
 