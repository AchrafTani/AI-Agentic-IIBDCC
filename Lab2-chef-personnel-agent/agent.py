from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from config import model
from prompts import SYSTEM_PROMPT
from tools import web_search, ingredient_substitution

agent_with_web=create_agent(model=model,tools=[web_search,ingredient_substitution],system_prompt=SYSTEM_PROMPT,checkpointer=InMemorySaver())
agent_local=create_agent(model=model,tools=[ingredient_substitution],system_prompt=SYSTEM_PROMPT,checkpointer=InMemorySaver())
