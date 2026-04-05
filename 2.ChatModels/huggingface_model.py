from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os
load_dotenv()
# Step 1: Create the base Hugging Face LLM
llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceTB/SmolLM3-3B",  # ✅ a real chat-capable model
    temperature=0.7,
    max_new_tokens=256,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN") 
)

# Step 2: Wrap it in the ChatHuggingFace interface
model = ChatHuggingFace(llm=llm)

# Step 3: Invoke it
response = model.invoke("Explain binary search in one sentence.")
print(response.content)
