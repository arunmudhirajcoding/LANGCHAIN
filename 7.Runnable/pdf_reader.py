from langchain.document_loaders import TextLoader
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.llms import OpenAI


loader = TextLoader("docs.txt")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
splitted_docs = text_splitter.split_documents(documents)



embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(splitted_docs,embeddings)

retriever = vectorstore.as_retriever()

query = 'what are the key takeways from the document?'
retrieved_docs = retriever.get_relevant_documents(query)

retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])
  
llm = OpenAI()

prompt = f"based on the following text, answer the question: {query}\n\n {retrieved_text}"

answer =  llm.predict(prompt)
print(answer)
