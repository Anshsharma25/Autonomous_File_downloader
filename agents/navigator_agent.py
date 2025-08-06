import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")
if not API_KEY:
    raise ValueError("GROQ_API_KEY not set in .env")

llm = ChatGroq(
    api_key=API_KEY,
    model_name="llama3-8b-8192",
    temperature=0.3
)
output_parser = StrOutputParser()

with open("prompts/navigator_prompt.txt", "r", encoding="utf-8") as f:
    template_text = f.read()
prompt = PromptTemplate.from_template(template_text)
chain = prompt | llm | output_parser

def navigate_site(context: str) -> str:
    if not context.strip():
        raise ValueError("navigator_agent: context cannot be empty")
    return chain.invoke({"context": context})
