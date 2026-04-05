from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os 
script_dir = os.path.dirname(os.path.abspath(__file__)) 
load_dotenv()

# model = ChatOpenAI()
# prompt = PromptTemplate(
#     template='write a summary of the following document {document}',
#     input_variables=['document']
# )

# parser = StrOutputParser()
loader = PyPDFLoader(os.path.join(script_dir,'samplepdf.pdf'))
# it load the documents page by page (i.e 25 pages of pdf means 25 documents divisions)
# but work for simple files
documents = loader.lazy_load()
for document in documents:
    # print(len(documents)) # len = no. of pages in pdf
    # print(sum(1 for _ in documents)) # length of generator
    print(document.page_content)
    
    

# chain = prompt | model | parser
# result = chain.invoke({'document':documents[0].page_content})
# print(result)
