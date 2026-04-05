from langchain_community.document_loaders import CSVLoader
import os 
script_dir = os.path.dirname(os.path.abspath(__file__))

# import file 
# loader = CSVLoader("8.RAGMODELS/Document_loaders/currency.csv", encoding="utf-8")

loader = CSVLoader(os.path.join(script_dir,"currency.csv"),encoding='utf-8')

# load the file
docs = loader.load()


print(len(docs))

print(type(docs[0].page_content))
# print(docs)