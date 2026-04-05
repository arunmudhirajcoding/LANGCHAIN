# Models
**agenda**:
- visit LANGCHAIN PDF  Pgno. 24
## language models
### LLMS
- general purpose work like text gen , summaries, code gen, ques & and etc
- old -> llms , new -> chatmodels
- chatmodels are more recent and conversation based
### chatmodel
- text -> json -> text
- adjust temperate

| Temperature   | Behavior                                    | Example                                                          |
| ------------- | ------------------------------------------- | ---------------------------------------------------------------- |
| **0.0**       |   Deterministic, factual, consistent                                         | “The capital of France is Paris.”                                |
| **0.3 – 0.6** |   Mildly creative, still factual                                         | “Paris, the City of Light, is France’s capital.”                 |
| **0.8 – 1.0** |   More variety, expressive phrasing                                         | “France’s buzzing heart, Paris, wears the crown of its capital.” |
| **>1.0**      |   Highly random, poetic, sometimes inaccurate                                         | “Paris dances as France’s dream of stone and light.”             |

- max_completion_tokens = <number>
### opensource models
- we can use either huggingface api or running locally
-   

## prompting componenet
### types of prompts
- we use prompt template 
- advantages 
 - inbuit validations
 - chaining
 - reusble template generation
- simple list append chathistory

## text splitting
- it is used for example . if we want to convert one pdf into embeddings to store in vector db . 
- we couldnt perform on entire pdf so we use to split pdf and chunks will be embedded