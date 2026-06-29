from langchain.messages import HumanMessage
from agent import agent_local,agent_with_web
from memory import update_preferences,build_context,is_preference_message

config={"configurable":{"thread_id":"chef-personnel"}}

def needs_web(q):
    q=q.lower()
    return any(k in q for k in ["recherche","internet","tendance","récent","traditionnelle"])

print("Chef Personnel IA v2")

while True:
    q=input("Vous : ")
    if q.lower() in ("quit","exit"):
        break

    if is_preference_message(q):
        update_preferences(q)
        print("\nChef : C'est noté. Vos préférences ont été mémorisées et seront prises en compte pour les prochaines recettes.\n")
        continue

    ctx=build_context()
    final=(ctx+"\n\nQuestion : "+q) if ctx else q

    ag=agent_with_web if needs_web(q) else agent_local

    r=ag.invoke({"messages":[HumanMessage(content=final)]},config)

    print("\nChef :",r["messages"][-1].content,"\n")
