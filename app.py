from flask import Flask, render_template, request

app = Flask(__name__)


def compute_risk(city: str, rainfall: float, elevation: float, near_river: str):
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

    if near_river.lower() == "yes":
        score += 2
        reasons.append("nearby river or water body")

    if score >= 6:
        risk = "High"
    elif score >= 4:
        risk = "Medium"
    else:
        risk = "Low"

    prompt = (
        f"Act as a geosystems engineering assistant. Explain why {city} has a {risk} "
        "flood risk based on rainfall, elevation, and river proximity."
    )

    return {
        "city": city,
        "rainfall": rainfall,
        "elevation": elevation,
        "near_river": near_river,
        "score": score,
        "reasons": reasons,
        "risk": risk,
        "prompt": prompt,
    }


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        try:
            city = request.form.get('city', '').strip() or 'Unknown'
            rainfall = float(request.form.get('rainfall', '0'))
            elevation = float(request.form.get('elevation', '0'))
            near_river = request.form.get('near_river', 'no')
            result = compute_risk(city, rainfall, elevation, near_river)
        except ValueError:
            error = 'Please provide numeric values for rainfall and elevation.'

    return render_template('index.html', result=result, error=error)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
