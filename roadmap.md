# langChain (0.3version)

LangChain is an opensource framework , it provides components to build chatbots etc. 

1. Supports all the major LLMs
2. simplifies dev llM
3. integrations
4. covers GenAI use cases 

it covers all flours of user-side genAi, breifly

## why do we need LangChain instead of LLM ?
1. multiple LLM pipelines
2. easy to use collaboration
3. seamless integration with other tools
4. same code for different LLMs
5. similar tools like langChain : 
    - haystack
    - LLamaIndex 


# six components of langChain
## 1. LLMs
- NLP  -> chatbot -> NLU,reply -> LLMs
- due to large size of LLMs, it is not possible to run it on local machine so we use api's to access it
- but api code is different for different type of models so we use langChain to standardize it
- see models folder
- 2 types of models
1. language models (text to text) and 
2. embedding models (text to vector)

## 2. Prompt Engineering
- promps are the input to the llms. with small change of prompt, result may vary.
- types of prompts 
1. dynamic and reuseable
2. role-based Prompts
3. few shot prompting
- see prompts folder

## 3. Chains
- chains are the sequence of depending works 
- see chains folder

## 4. Indexs
- doc loader, text splitter, vector store, vector store, retrievers
- see LANGCHAIN PDF at pg.no. 19

## 5. Memory
- LLM api calls are stateless
- eg if we ask who is the pm of India, LLM will ans modi, next time if we are how old is he, that info will not be available to LLM. it does knows context talking about.
- langchain provides memory to LLMs
- types of Memories
1. conversationBufferMemory -> stores conversation history
2. ConversationBufferWindowMemory -> Only stores last n messages
3. ConversationSummaryMemory -> stores summary of conversation
4. custom Memory->  For advanced use cases, you can store specialized state (e.g.,the user’s preferences or key facts about them) in a custom memory class

## 6. Agents
- agents are the LLMs(NLU + textgen) with resoning capabilities and external tools 
- see agents folder
