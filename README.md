# AI Rainfall Flood Risk Predictor

## Overview
This project is a beginner Python program that estimates flood risk based on rainfall, elevation, and whether the location is near a river or water body.

## Why This Project Relates to Geosystems Engineering
Geosystems Engineering includes topics such as water resources, environmental risk, flooding, drainage, terrain, and infrastructure. This project connects basic Python programming with a real-world geosystems problem.

## Inputs
- City name
- Rainfall in inches
- Elevation in feet
- Whether the location is near a river

## Output
The program gives a flood risk level:
- Low
- Medium
- High

## AI Component
After calculating the risk level, the program creates a prompt that can be used with generative AI to explain the result in simple engineering language.

## Sample Input
City: Austin  
Rainfall: 4.5 inches  
Elevation: 430 feet  
Near river: yes  

## Sample Output
Flood Risk Level: High

## Skills Used
- Python
- Conditional statements
- User input
- Environmental risk analysis
- Prompt engineering
- Generative AI

## Web app

This repository includes a simple Flask web app wrapping the same prediction logic from the CLI script.

Run locally:

```bash
python3 -m pip install -r requirements.txt
python3 app.py
```

Open http://127.0.0.1:5000 in your browser and use the form to predict flood risk.

Files added for the web app:

- `app.py` - Flask application that exposes the prediction logic via a web form.
- `templates/index.html` - Frontend form and result view.
- `requirements.txt` - Python dependency list.