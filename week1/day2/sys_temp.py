import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"
prompt= "suggest a name for my food brand company"


messages_system = {
        "role": "system",
        "content": "you are my brand manager who suggest a name for my food company. answer should be in  one word"
    
}
    

messages={
        "role": "user",
        "content": prompt
    }


messages = [
    messages_system, messages
]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature= 2

)

print(response.choices[0].message.content)