from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()
prompt = PromptTemplate(
    template='write a summary of the following document {document}',
    input_variables=['document']
)

parser = StrOutputParser()

loader = TextLoader('doc.txt',encoding='utf-8')
documents = loader.load()
chain = prompt | model | parser
result = chain.invoke({'document':documents[0].page_content})
print(result)
# print(documents)
# print(type(documents)) # list
# print(len(documents)) # 1 document
# print(documents[0])
print(documents[0].metadata)