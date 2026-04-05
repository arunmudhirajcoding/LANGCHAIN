from langchain_voyageai import VoyageAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity  
load_dotenv()

embeddings = VoyageAIEmbeddings(
    model="voyage-law-2"
)


documents = [
    "Caching embeddings enables the storage or temporary caching of embeddings, eliminating the necessity to recompute them each time.",
    "An LLMChain is a chain that composes basic LLM functionality. It consists of a PromptTemplate and a language model (either an LLM or chat model). It formats the prompt template using the input key values provided (and also memory key values, if available), passes the formatted string to LLM and returns the LLM output.",
    "A Runnable represents a generic unit of work that can be invoked, batched, streamed, and/or transformed.",
]

query = "what is llmchain"

# creating embeddings using model
documents_embds = embeddings.embed_documents(documents)

# asking query to model
query_embd = embeddings.embed_query(query)

# print(cosine_similarity([query_embd], documents_embds)) #-> we get 2D array
scores = cosine_similarity([query_embd], documents_embds)[0]
index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]
print(documents[index])
print("similarity scrore is ", score)



