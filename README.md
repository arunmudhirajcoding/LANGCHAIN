to use langchain llm or chat model 
 - langchain_[model_name] - openai,huggingface

to use embedding models 
- for api models - langchain_[model_name]
- for huggingface local embedding - langchain_huggingface.embeddings

to use promptTemplate 
- langchain_core.prompts
- manual message store and give to model.
- inbuilt message feature like systemmessage, humanmesage, aimessage
 - langchain_core.messages
- dynamic messages by chatprompttemplate
    - langchain_core.prompts

to use chathistory db retrive 
- langchain_core.prompts - chatPromtTemplate and MessagesPlaceholder


to get structure output
- model.with_structured_output([give structure defined])
- we can use json, typeddict, pydantic structures 
- there is no validation means no gurantee to be get string output by using typedDict so we use pydantic(strict data type) . 
- we didnt use result.content , we got direct structure way

to get structure output from unstructre model

- langchain_core.output_parsers - strOutputParser , JsonOutParser, 
- langchain.output_parser - structuredOutputparser, responseSchema
- it will benifit to get direct content without using res.content so that we can use it in chains
- we cant gurantee schema by jsonOoutParser so we use structuredOutputparser but using this we cant validate output so we use pydantic 


to create pipeline we use chains 
- simple pipeline - ' | ' <- operator
- for parallel and conditional chaining 
    - langchain.schema.runnable - runnablebranch,runnablelambda, runnableprallel

to create RAG models we need some components 

document loaders component
- when load every document is list of document type which has metadata,page_content indivially
- langchain_community.document_loader - CSVLoader, DirectoryLoader,PyPDFLoader , TextLoader
- lazy_load() for load on demand
- visit docs for more loaders

to split any document 
- langchain.text_splitter - CharacterTextSplitter,RecursiveCharacterTextSplitter(with language,markdown , language.python), SemanticChunker
- to visualize (chunkviz website)
- overlap should be 20% of chunk size
- RecursiveCharacterTextsplitter is most used then experimental - sementiChunker

to create vector storage
- to store entire story of movie is costly . 
- we can convert them into embedding and store 
- these embedding storage is called vector storage
challenges are 
- gen embeddings
- storage which compactable of embeddings 
- perform embedding cosine similarites with 10k of embedding is highly computational
solution is - vector storage

- vector store is subset of vector database. 
- vector store eg: FAISS
- vector database eg: pinecone
- from langchain_chroma import Chroma

to retrieve content
- 2 types of retrivers - data source , search strategy 
- langchain_community.retrievers - WikipediaRetriever,
- from vector store - vectorstore.as_retriver(search_kwargs={"k": 2}) by vectorstore also we can get it but retrivers are runnable hence we can connect easyly. 
- also we get different strategies using retrieve
- to reduce redandent documents. we use strategy
- in as_retriever(
    use search_type="mmr"
    and also lambda_mult=[0 to 1] 0 (diverse) to 1 (similar)
) 
- from single query which may have ambiguity (less meaning) - multiQuery retriver will generate multiple query and get those result
- langchain_classic.retriever - multi_query , contextual_compression