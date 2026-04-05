from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import Literal, Optional, TypedDict,Annotated,Optional
load_dotenv()
model = ChatOpenAI(model="gpt-4o-mini")

# define structure using json
Review = {
    "title":"Review",
    "type": "object",
    "properties":{
        "key_themes": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "write down all the key themes discussed in the review in a list"
        },
        "summary": {
            "type": "string",
            "description": "A concise summary of the review"
        },
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg"],
            "description": "The sentiment of the review either false,false or neutral"
        },
        "pros": {
            "type": ["array","null"],
            "items":{
                "type":"string"
            },
            "description": "write down all the pros discussed in the review in a list"
        },
        "cons": {
            "type": ["array","null"],
            "items":{
                "type":"string"
            },
            "description": "write down all the cons discussed in the review in a list"
        },
        "name": {
            "type": ["string","null"],
            "description": "write down the name of the reviewer who wrote this review not the name of  review product"
        }
    }
}

# provide strcuture to mdel

structured_model= model.with_structured_output(Review)

# provide query or prompt to get strurcture output 
result = structured_model.invoke(
    """
    I recently purchased a Samsung Galaxy S21 Ultra and am overall very satisfied with it. The phone is fast and responsive, with a sleek design that feels premium. The inbuilt stylus is also quite good. The tip of the stylus is quite durable and can withstand daily use. The pen also has a good range of pressure sensitivity, which allows for precise writing.

    One downside of the Samsung Galaxy S21 Ultra is that the battery life is quite poor. The phone often runs out of juice by the end of the day, especially if you use it heavily for extended periods. Also, the phone can be quite warm to the touch, which is a bit of a drawback.

    pros:
    The pros of the Samsung Galaxy S21 Ultra include its speed, sleek design, and the inbuilt stylus. The phone is also very durable and has a good screen quality. The stylus is also quite good, with a comfortable grip and a good range of pressure sensitivity.

    cons:
    The cons of the Samsung Galaxy S21 Ultra include its poor battery life, warm touch, and the fact that it is quite expensive. However, these are minor drawbacks and the phone is still very good value for money.

    """
)
try:
    print(f"result:{result}\n\n")
    print(type(result))
    print(f"summary:{result['summary']}")
    print(f"sentiment:{result['sentiment']}")
    print(f"pros:{result['pros']}")
    print(f"cons:{result['cons']}")
    print(f"name:{result['name']}")
    print(f"key_themes:{result['key_themes']}")
except Exception as e:
    print(e)

