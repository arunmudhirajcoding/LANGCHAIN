
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()
# model = ChatGroq(
#     model="llama-3.1-8b-instant",
#     temperature=1.5
# )
model = ChatOpenAI()


chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent"),
    MessagesPlaceholder(variable_name="chat_history"),#for database retrive
    ("human", "{human_input}"),
])


chat_history = []
while True:
    user_input = input("user: ")
    # with open('chat_history.txt') as f:
    #     chat_history.extend(f.readlines())
    # print(chat_history)
    if user_input.lower() == "exit":
        break

    # store in db after every user input
    with open('chat_history2.txt','a') as f:
        f.write(f"HumanMessage(content='{user_input}')\n")
    with open('chat_history2.txt') as f:
        chat_history.extend(f.readlines())  

    # sending today query and history to template as context
    prompt = chat_template.invoke({'chat_history':chat_history, 'human_input':user_input})
    # prompt = chat_template.invoke({'chat_history':chat_history,'human_input':'where is my refund?'})
    
    ai_message = model.invoke(prompt)

    with open('chat_history2.txt','a') as f:
        f.write(f"AImessage(content='{ai_message.content}')\n")
    with open('chat_history2.txt') as f:
        chat_history.extend(f.readlines())
    print(f"ai: {ai_message.content}")

print(prompt)