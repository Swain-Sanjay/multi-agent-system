from langchain.agents import create_agent
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv
import os

# ✅ NEW IMPORTS
from huggingface_hub import InferenceClient
from langchain_core.language_models import LLM
load_dotenv()

# 🔑 Load token
HF_TOKEN = os.getenv("HF_TOKEN")

# 🤖 Hugging Face client
client = InferenceClient(
    model="meta-llama/Meta-Llama-3-8B-Instruct",
    token=HF_TOKEN
)

# 🔧 Custom LLM wrapper
class HuggingFaceLLM(LLM):
    def _call(self, prompt, stop=None):
        response = client.chat.completions.create(
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
        )
        return response.choices[0].message.content

    @property
    def _llm_type(self):
        return "huggingface"

# ✅ DEFINE LLM HERE
llm = HuggingFaceLLM()
llm_with_retry = llm


#first agent
def build_search_agent():
    def run(query):
        return web_search.run(query)
    return run

#2nd agent
def build_reader_agent():
    def run(query):
        return scrape_url.run(query)
    return run
    

#writer chain
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{C}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

# ✅ FIXED THIS LINE (llm_ → llm_with_retry)
writer_chain = writer_prompt | llm_with_retry | StrOutputParser()


#critic chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm_with_retry | StrOutputParser()