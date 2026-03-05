from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

from prompts import INTENT_PROMPT, CYPHER_GENERATION_PROMPT
from neo4j_connection import Neo4jConnection

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

db = Neo4jConnection()


def classify_intent(user_input):

    prompt = INTENT_PROMPT.format(input=user_input)

    response = llm.invoke(prompt)

    return response.content.strip().lower()


def generate_cypher(user_input):

    prompt = CYPHER_GENERATION_PROMPT.format(input=user_input)

    response = llm.invoke(prompt)

    return response.content.strip()


def execute_query(query):

    return db.run_query(query)