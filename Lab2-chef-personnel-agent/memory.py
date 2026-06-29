preferences = {}

def update_preferences(text: str):
    t=text.lower()
    if "végétarien" in t:
        preferences["diet"]="végétarien"
    if "épic" in t:
        preferences["spicy"]=False
    if "30 minute" in t or "moins de 30" in t:
        preferences["time"]="moins de 30 minutes"

def build_context():
    if not preferences:
        return ""
    lines=["Préférences mémorisées :"]
    if "diet" in preferences:
        lines.append(f"- Régime : {preferences['diet']}")
    if preferences.get("spicy") is False:
        lines.append("- Éviter les plats épicés")
    if "time" in preferences:
        lines.append(f"- Temps de préparation : {preferences['time']}")
    return "\n".join(lines)

def is_preference_message(text:str)->bool:
    t=text.lower()
    keys=["je suis","je n'aime pas","mémorise","je préfère","allerg","végétarien","30 minute","moins de 30"]
    return any(k in t for k in keys)
