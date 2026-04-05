from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage
#input1:
# chat_template = ChatPromptTemplate(
#     [
#         SystemMessage(content="You are a helpful {domain} expert"),
#         HumanMessage(content="explain in simple terms, what is {topic}")
#     ]
# )
#output1: output will be same as given in content ({domain } as it is)
# messages=[SystemMessage(content='You are a helpful {domain} expert', additional_kwargs={}, response_metadata={}), HumanMessage(content='explain in simple terms, what is {topic}', additional_kwargs={}, response_metadata={})]

# so langchain provide below one
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful {domain} expert"),
    ("human", "explain in simple terms, what is {topic}"),
])

prompt = chat_template.invoke({'domain':'cricket','topic':'Dusra'})

print(prompt)

