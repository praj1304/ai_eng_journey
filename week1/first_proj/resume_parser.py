import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel

from pypdf import PdfReader

reader = PdfReader("Prajwal_BA.pdf")
resume_text = "\n".join(page.extract_text() or "" for page in reader.pages)
#print(resume_text[:500])   # quick check that text was extracted
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
if not client.api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set. Please set it in your .env file.")

model="openai/gpt-oss-120b"
class ResumeParser(BaseModel):   
    name: str
    email: str
    skills: list
    education: list


schema= ResumeParser.model_json_schema()
response_format ={
    "type": "json_object"
}

#system prompt
system_message = f''' extract the personal info fron the resume strictly based on this schema: {schema} and return the output in {response_format} format. '''
message_system = {"role": "system", "content": system_message}

#user prompt
role="user"
text=resume_text
prompt = f'''this is a resume. Please extract the following information from the {text}'''
message = {"role": role, "content":prompt}

messages=[message_system, message]
response = client.chat.completions.create(model=model, messages=messages,response_format=response_format,temperature=0)
answer = response.choices[0].message.content


import json
raw_json = answer
data_file=json.loads(raw_json)
resume = ResumeParser(**data_file)
print(resume.name)
print("")
print(resume.email)
print("")
print(resume.skills)
print("")
print(resume.education)
