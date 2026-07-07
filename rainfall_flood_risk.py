print("AI Rainfall Flood Risk Predictor changed by arul")
print("--------------------------------")

city = input("Enter city name: ")
rainfall = float(input("Enter rainfall in inches: "))
elevation = float(input("Enter elevation in feet: "))
near_river = input("Is the area near a river? yes/no: ").lower()

score = 0
reasons = []

if rainfall >= 4:
    score += 3
    reasons.append("heavy rainfall")
elif rainfall >= 2:
    score += 2
    reasons.append("moderate rainfall")
else:
    score += 1
    reasons.append("low rainfall")

if elevation < 500:
    score += 2
    reasons.append("low elevation")
else:
    reasons.append("higher elevation")

if near_river == "yes":
    score += 2
    reasons.append("nearby river or water body")

if score >= 6:
    risk = "High"
elif score >= 4:
    risk = "Medium"
else:
    risk = "Low"

print("\nFlood Risk Report")
print("-----------------")
print("City:", city)
print("Rainfall:", rainfall, "inches")
print("Elevation:", elevation, "feet")
print("Near River:", near_river)
print("Flood Risk Level:", risk)

print("\nReason:")
print("This result is based on", ", ".join(reasons) + ".")

print("\nAI Explanation Prompt:")
print("Act as a geosystems engineering assistant. Explain why", city,
      "has a", risk, "flood risk based on rainfall, elevation, and river proximity.")