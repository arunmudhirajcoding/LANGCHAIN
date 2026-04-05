from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser 
import os

load_dotenv()

# llm = HuggingFaceEndpoint(
#     repo_id="HuggingFaceTB/SmolLM3-3B",  # ✅ a real chat-capable model
#     temperature=0.7,
#     max_new_tokens=256,
#     huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")  

# )

# model = ChatHuggingFace(llm=llm)
model = ChatOpenAI()

# define parser 
parser = JsonOutputParser()
# define template with variables
template1 = PromptTemplate(
    template="Give me 5 fact on {topic}. such that they should be key,value pairs \n {format_instruction}",

    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

prompt1 = template1.format(topic='black hole')
result = model.invoke(prompt1)

final_result = parser.parse(result.content)
print(final_result)
print(type(final_result))

for key in final_result.keys():
    print(key)