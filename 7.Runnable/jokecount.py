from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnablePassthrough, RunnableSequence
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template='Genrate a joke on {topic}',
    input_variables=['topic']
)

model = ChatOpenAI()
parser = StrOutputParser()

def jokeCount(joke):
    return len(joke.split())

# query  = prompt1.invoke({"topic":"AI"})
# res = model.invoke(query)

# chain = prompt1 | model | parser
chain = RunnableSequence(prompt1,model,parser)
parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count' : RunnableLambda(jokeCount)
})

# this gives both output using parallel chain
# final_chain = chain | parallel_chain

# below one give single final runnable output
# final_chain = chain | RunnableLambda(jokeCount)


# res  = chain.invoke({'topic':'cricket'})
print(final_chain.invoke({'topic':'cricket'}))