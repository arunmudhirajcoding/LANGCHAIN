from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableSequence
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

model = ChatOpenAI()

# prompt = PromptTemplate(
#     template='Generate a linkedin post about {topic}',
#     input_variables=['topic']
# )
# prompt2 = PromptTemplate(
#     template='Generate a tweet about {topic}',
#     input_variables=['topic']
# )



prompt = PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='Explain the following joke - {joke}',
    input_variables=['joke']
)

parser = StrOutputParser()
passthrough = RunnablePassthrough()
joke_gen_chain  = RunnableSequence(prompt,model,parser)

parallel_chain = RunnableParallel({
    'joke':passthrough,
    'explain':RunnableSequence(prompt2,model,parser)
})

final_chain = RunnableSequence(joke_gen_chain,parallel_chain)
result = final_chain.invoke({'topic':'AI'})
print(result)

# parallel_chain = RunnableParallel({
#     'tweet':RunnableSequence(prompt2,model,parser),
#     'linkedin':RunnableSequence(prompt,model,parser)
# })

# result = parallel_chain.invoke({'topic':'Ai'})
# print(result['tweet'])
# print(result['linkedin'])
# print(result)