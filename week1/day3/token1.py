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
role="user"
prompt = "Suggest a name for my cloth brand 5 name"
prompt1="explain time travel in 2000 words"
prompt2="explain ML in simple words in 5 lines "
prompts=[prompt, prompt1, prompt2]

for prompt in prompts:
    message = {
        "role": role, 
        "content": prompt
        }
    messages=[message]
    response = client.chat.completions.create(model=model, messages=messages, temperature=1,max_tokens=1000)
    usage = response.usage
    print(f"prompt:{prompt} -->prompt_tokens:{usage.prompt_tokens} completion_tokens:{usage.completion_tokens} total_tokens:{usage.total_tokens} finish reason:{response.choices[0].finish_reason}")


