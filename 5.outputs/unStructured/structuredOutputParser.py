from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser,ResponseSchema 
import os
load_dotenv()

llm = HuggingFaceEndpoint(
   repo_id = 'google/gemma-2-2b-it',
   task='text-generation'
)

model = ChatHuggingFace(llm=llm)
# model = ChatOpenAI()

#  define schema
schema = [
    ResponseSchema(name='fact_1',description='Fact 1 about the topic'),
    ResponseSchema(name='fact_2',description='Fact 2 about the topic'),
    ResponseSchema(name='fact_3',description='Fact 3 about the topic'),
]

# define parser
parser = StructuredOutputParser.from_response_schemas(schema)

#  define template use variables
template1 = PromptTemplate(
    template="Give me 3 fact about {topic}.\n {format_instruction}",

    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

# prompt1 = template1.format(topic='black hole')
# result = model.invoke(prompt1)

# final_result = parser.parse(result.content)
# print(final_result)
# print(type(final_result))

chain = template1 | model | parser

result = chain.invoke({'topic':'black hole'})
print(result)