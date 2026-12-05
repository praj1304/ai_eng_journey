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
prompt = "Write a introduction about yourself in 50 words "
message = {"role": "user", "content": prompt}
messages=[message]
response = client.chat.completions.create(model=model, messages=messages)
answer = response.choices[0].message.content
print(answer)