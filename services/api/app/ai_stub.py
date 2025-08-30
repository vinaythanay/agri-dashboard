# simple AI stub that constructs a short plain-language insight
def ai_insight_for(latest_point):
    sm = latest_point.get("soil_moisture")
    temp = latest_point.get("temperature")
    ph = latest_point.get("ph")
    text = f"Latest: soil moisture {sm}%, temp {temp}°C, pH {ph}. "
    if sm < 25:
        text += "Soil is dry — consider irrigating for ~15 minutes tomorrow morning."
    elif sm > 70:
        text += "Soil moisture high — hold off irrigation."
    else:
        text += "Moisture in normal range — continue monitoring."
    return {"summary": text, "confidence": 78}
