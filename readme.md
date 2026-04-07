# Churn Risk Prediction API

A REST API microservice that scores user churn risk daily, allowing customer success platforms to trigger proactive retention flows automatically.

## Architecture
- **API Framework:** FastAPI
- **Model:** XGBoost Classifier
- **Data:** Aggregated daily user interactions and CRM data

## Target Metrics
- Serve 10K+ predictions per day via REST endpoint.
- Improve 30-day user retention by 14% through integrated automated nudges.

## Setup
1. Run `pip install -r requirements.txt`
2. Run `generate_crm_data.py` to create the synthetic daily login and streak data.
3. Start the server with `uvicorn main:app --reload`.