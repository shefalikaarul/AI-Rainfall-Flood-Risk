# AI Rainfall Flood Risk Predictor

## Overview
AI Rainfall Flood Risk Predictor is a web application that estimates flood risk using environmental factors including rainfall, elevation, and proximity to rivers. The application combines rule-based risk analysis with generative AI to provide users with an easy-to-understand explanation of potential flood conditions.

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
