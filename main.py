from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
import os
load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY is not set in the environment variables.")

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", max_tokens=1000)

reply = llm.invoke("Hello, how are you?") # to generate a response to the input prompt "Hello, how are you?" using the llm instance.
#print(type(reply.content)) # to print the generated response to the console.
texts = [
    block["text"]                              # 1. Output expression (what gets added to the new list)
    for block in reply.content                         # 2. Loop (takes one dictionary at a time from `items`)
    if block.get("type") == "text"             # 3. Filter condition A (must be a text block)
    and "text" in block                        # 4. Filter condition B (must have a "text" key)
]
print(texts[0]) # to print the list of text blocks to the console.