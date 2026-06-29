from langchain.tools import tool
from config import tavily_client

@tool
def ingredient_substitution(ingredient:str)->str:
    '''Substitution d'ingrédient.'''
    data={"beurre":"huile d'olive","lait":"lait végétal","oeuf":"compote de pommes","œuf":"compote de pommes"}
    return data.get(ingredient.lower(),"Aucune substitution connue.")

@tool
def web_search(query:str)->str:
    '''Recherche Web.'''
    result=tavily_client.search(query,max_results=3)
    if result.get("results"):
        return "\n\n".join(f"{r['title']}\n{r['content']}" for r in result["results"])
    return "Aucun résultat."
