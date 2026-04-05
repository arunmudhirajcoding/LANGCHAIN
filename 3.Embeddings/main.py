from langchain_voyageai import VoyageAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

# open source embeddings
embeddings = VoyageAIEmbeddings(
    model="voyage-law-2"
)
# query = "What's an LLMChain?"
# query_embd = embeddings.embed_query(query)
# print(query_embd[:5])

documents = [
    "Caching embeddings enables the storage or temporary caching of embeddings, eliminating the necessity to recompute them each time.",
    "An LLMChain is a chain that composes basic LLM functionality. It consists of a PromptTemplate and a language model (either an LLM or chat model). It formats the prompt template using the input key values provided (and also memory key values, if available), passes the formatted string to LLM and returns the LLM output.",
    "A Runnable represents a generic unit of work that can be invoked, batched, streamed, and/or transformed.",
]

documents_embds = embeddings.embed_documents(documents)
print(str(documents_embds))



# from langchain_openai import OpenAIEmbeddings
# from dotenv import load_dotenv
# load_dotenv()

# embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
# query_embd = embeddings.embed_query("What's an LLMChain?")
# print(query_embd[:5])
