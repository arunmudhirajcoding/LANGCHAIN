from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv
import os 

load_dotenv()

HF_TOKEN = os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")

embeddings = HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2",
    huggingfacehub_api_token=HF_TOKEN
)

text = "what is machine learning?"
print(embeddings.embed_query(text)[:5])