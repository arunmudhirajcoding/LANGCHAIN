
from typing import Literal
from langchain.schema.runnable import RunnableBranch, RunnableLambda
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

# define conditions
class Feedback(BaseModel):
    sentiment: Literal['positive','negative'] = Field(description='Give the sentiment of the feedback')

parser2 = PydanticOutputParser(pydantic_object=Feedback)

# sentiment analysis 
prompt1 = PromptTemplate(
    template='classify the sentiment of the following feedback text into positive or negative /n {feedback} \n {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction':parser2.get_format_instructions()}
)


# sentiment given to model
classifier_chain = prompt1 | model | parser2

# inidiviable prompts for +ve and -ve feedback
prompt2 = PromptTemplate(
    template='write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)
prompt3 = PromptTemplate(
    template='write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

# indivial chains for +ve and -ve feedback
chain1 = prompt2 | model | parser
chain2 = prompt3 | model | parser 


# branching on condition
branch_chain = RunnableBranch(
    (lambda x:x.sentiment == 'positive',chain1 ),
    (lambda x:x.sentiment == 'negative',chain2 ),
    RunnableLambda(lambda x : "could not classify the sentiment")
)

# first get feedback them branch 
chain = classifier_chain | branch_chain
result = chain.invoke({'feedback':'this smartphone is not working '})   
print(result)
chain.get_graph().print_ascii()