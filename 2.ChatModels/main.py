# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# load_dotenv()
# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     temperature=1.5
# )
# # if temperature is 0 then every time with same prompt we get same output but as temperate near to 1.5 we get different output and creative
# # see readme file for more details
# response = llm.invoke("how are u bro")
# print(response.content)

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
model = ChatOpenAI()
result = model.invoke("Explain binary search in one sentence.")
print(result)
print(result.content)

