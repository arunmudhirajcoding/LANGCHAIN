from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceTB/SmolLM3-3B",  # ✅ a real chat-capable model
    temperature=0.7,
    max_new_tokens=256,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")  

)

# model = ChatHuggingFace(llm=llm)
model = ChatOpenAI()
template1 = PromptTemplate(
    template="write a detailed report on {topic}",
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='write a 5 line summary on the following text./n {text}',
    input_variables=['text']
)

prompt1 = template1.invoke({'topic':'black hole'})
result = model.invoke(prompt1)

prompt2 = template2.invoke({'text': result.content})

result1 = model.invoke(prompt2)
# print(result1.content)
# print(result1)
print(result)