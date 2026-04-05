import os
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

# Set USER_AGENT to avoid warning
os.environ['USER_AGENT'] = 'MyLangChainBot/1.0'

url = 'https://www.amazon.in/Gold-Wireless-Rechargeable-Lighting-Adjustable/dp/B09DQ5B9FL/'
loader = WebBaseLoader(url)
model = ChatOpenAI()
prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)
parser = StrOutputParser()

docs = loader.load()

chain = prompt | model | parser
result = chain.invoke({'question':'what is the price of the product?','text':docs[0].page_content})
print(result)
