def local_health_tips(topic: str):
    topic = topic.lower()
    base = {
        "sleep": "Maintain fixed sleep timing, reduce screen use before sleep, avoid caffeine at night.",
        "fitness": "Start with walking, light stretching, hydration, and gradual progress.",
        "nutrition": "Prefer home food, protein, vegetables, fruits, and enough water.",
        "stress": "Use breathing exercises, journaling, regular movement, and social support.",
        "medication": "Follow timing, dosage, and doctor instructions. Do not self-mix medicines."
    }
    for key, value in base.items():
        if key in topic:
            return {"topic": key, "insight": value}
    return {"topic": topic, "insight": "Track symptoms, vitals, diet, sleep, medicine, and consult a professional for serious issues."}

def summarize_research(query: str):
    return (
        f"Medical research summary for '{query}': "
        "Recent health decisions should combine symptoms, vitals, medical history, lifestyle data, "
        "and professional consultation. This system provides educational insights, not diagnosis."
    )
