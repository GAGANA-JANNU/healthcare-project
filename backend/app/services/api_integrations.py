from .insights import local_health_tips
from ..utils.error_handlers import safe_get_json

def get_5_healthcare_api_results(topic: str = "wellness"):
    """
    Educational API-integration layer.
    Uses public endpoints where possible and safe local fallback data.
    No paid key is required, so project does not crash.
    """
    results = []

    # 1. OpenFDA public API example
    results.append(safe_get_json("https://api.fda.gov/drug/label.json?limit=1"))

    # 2. PubMed-like fallback placeholder
    results.append({
        "ok": True,
        "source": "local_medical_research_fallback",
        "data": {"topic": topic, "summary": f"Research-style wellness information for {topic}."}
    })

    # 3. Nutrition fallback
    results.append({
        "ok": True,
        "source": "nutrition_fallback",
        "data": {"tip": "Balanced meals: protein + fiber + water + limited processed sugar."}
    })

    # 4. Fitness fallback
    results.append({
        "ok": True,
        "source": "fitness_fallback",
        "data": {"goal": "Aim for 7000-10000 steps/day depending on fitness level."}
    })

    # 5. Medication interaction fallback
    results.append({
        "ok": True,
        "source": "medication_interaction_fallback",
        "data": {"warning": "Always consult a doctor/pharmacist before combining medicines."}
    })

    # 6. Local health tips engine
    results.append({
        "ok": True,
        "source": "local_health_insights_engine",
        "data": local_health_tips(topic)
    })

    return results
