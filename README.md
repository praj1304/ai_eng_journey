# AI Engineering Journey

Learning AI engineering in public by building projects daily.

## Day 1: First LLM Call
A Python script that calls the Groq API using the `openai/gpt-oss-120b` model and prints a 50-word self-introduction.

**What I learned:**
- How to call an LLM API
- Chat message format (`role` and `content`)
- Keeping API keys safe with `.env` and `.gitignore`


## Day 2: System role + temperature
- The system role defines who the model is and how it should behave
- Temperature controls randomness: low for facts, high for creativity
- Even at `temperature=0`, outputs can vary slightly between runs

### Day 3: Tokens and max_tokens
- Tokens are chunks of text; usage = prompt + completion tokens
- `max_tokens` caps output, doesn't guarantee length
- `finish_reason`: `stop` = complete, `length` = truncated
- Reasoning models spend completion tokens on hidden thinking

### Day 4: Structured output with Pydantic
- LLMs return text; code needs structure, so we ask for JSON
- Pydantic class defines the schema; `model_json_schema()` gives it to the LLM
- `response_format={"type": "json_object"}` guarantees valid JSON, not a matching schema
- `model_validate_json()` parses and validates the response into a typed object

### First Project: Resume Parser
- Reads a PDF with `pypdf`, extracts structured data with Groq + Pydantic
- Output validated into a typed `ResumeParser` object
- Learned: shadowed imports (a local `groq` folder broke the install), `uv` workspace errors, why `read_csv` can't read PDFs
 
## Setup
1. Clone the repo
2. Create a `.env` file with `GROQ_API_KEY=your_key_here`
3. Run `uv sync`
4. Run `python file`

## Tech
Python, Groq API, python-dotenv, uv

