from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from tavily import TavilyClient

load_dotenv()

model = ChatOllama(model="llama3.2:3b", temperature=0)
tavily_client = TavilyClient()
