import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set. Please set it in your .env file.")  
client = Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
message_system = {"role": "system", "content": "you are a brand manager and you suggest a name for my cloth brand one word"}

prompt = "Suggest a name for my cloth brand 5 name"
message = {"role": "user", "content": prompt}
messages=[message_system, message]
for temp in [0, 0.7, 1.5]:
    response = client.chat.completions.create(
        model=model, messages=messages, temperature=temp
    )
    print(f"--- temp={temp} ---")
    print(response.choices[0].message.content)