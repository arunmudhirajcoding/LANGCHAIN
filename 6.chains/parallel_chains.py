from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from langchain.schema.runnable import RunnableParallel

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceTB/SmolLM3-3B",  # ✅ a real chat-capable model
    temperature=0.7,
    max_new_tokens=256,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN") 
)
llm2 = HuggingFaceEndpoint(
    repo_id="google/gemma-2-9b-it",
    temperature=0.7,
    max_new_tokens=256,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN") 
)
model1 = ChatOpenAI()
model2 = ChatOpenAI()
model3 = ChatOpenAI()
# model2 = ChatHuggingFace(llm=llm)
# model3 = ChatHuggingFace(llm=llm2)

parser = StrOutputParser()

#  create notes
prompt1 = PromptTemplate(
    template='generate short and simple notes from the following text \n {text}',
    input_variables=['text']
)

# genrate question and answer 
prompt2 = PromptTemplate(
    template='generate 5 short question answers from the following text \n {text}',
    input_variables=['text']
)

#  merge notes and questions
prompt3 = PromptTemplate(
    template='Merge the provided notes and quize into a single document \n notes -> {notes} and quiz {quiz}',
    input_variables=['notes','quiz']

)

# prompt1 create notes send to model then we parse it
# prompt2 create using the notes and generate quize sent to mdoel then parser
# parallel chain
parallel_chain = RunnableParallel(
    {
        'notes': prompt1 | model1 | parser,
        'quiz' : prompt2 | model2 | parser
    }
)

# prompt3 will merge send to model then parse
merge_chain = prompt3 | model3 | parser # sequestional chain

# after getting parallel then merge 
chain = parallel_chain | merge_chain # simple chain

text = """

LLMs are trained on massive general corpora (e.g., web text) using self-supervised methods. These models become pre-trained models which can be further trained on domain-specific labeled data to adapt to specialized tasks or stylistic needs. This technique is called fine tuning and it can be done using:

    1. LoRA
    2. QLoRA
    3. Peft
    4. Reinforcement Learning from Human Feedback (RLHF)
    5. LLM Distilation

"""

result = chain.invoke({'text':text})
print(result)

chain.get_graph().print_ascii()


