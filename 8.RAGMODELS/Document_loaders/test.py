from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import CSVLoader
import os 
from langchain_ollama import ChatOllama

model = ChatOllama(model="qwen3-coder-next:cloud",
temperature=0.4
)

# response = chat.invoke("What is React Fiber? tell me in 3 lines. Do not use markdown formatting.")

# print(response.content)
script_dir = os.path.dirname(os.path.abspath(__file__))

load_dotenv()

model = ChatOpenAI()
def documentLoad():
    loader = CSVLoader(os.path.join(script_dir,"currency.csv"),encoding='utf-8')
    docs = loader.load()
    return docs


prompt = PromptTemplate(
    template='generate a manim code which simulated the bubble sort using some interactive elements likes rectangles , numbers etc'
)
# prompt = PromptTemplate(
#     template='explain what it contains {data}',
#     input_types={'data': str}
# )

parser = StrOutputParser()

chain = prompt | model | parser
docs = documentLoad()
res = chain.invoke({})

print(res)
