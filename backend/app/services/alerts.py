def generate_alerts_from_vital(v):
    alerts = []
    if v.heart_rate < 50 or v.heart_rate > 120:
        alerts.append(("high", f"Abnormal heart rate detected: {v.heart_rate} bpm"))
    if v.systolic_bp >= 140 or v.diastolic_bp >= 90:
        alerts.append(("high", f"High blood pressure: {v.systolic_bp}/{v.diastolic_bp}"))
    if v.oxygen < 94:
        alerts.append(("critical", f"Low oxygen level: {v.oxygen}%"))
    if v.temperature >= 38:
        alerts.append(("medium", f"Fever temperature: {v.temperature}°C"))
    if v.glucose > 180:
        alerts.append(("medium", f"High glucose level: {v.glucose} mg/dL"))
    if not alerts:
        alerts.append(("info", "Vitals look stable. Keep monitoring regularly."))
    return alerts
