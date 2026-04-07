from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Churn Risk Scoring API",
    description="REST API serving an XGBoost model for daily user churn prediction.",
    version="1.0.0"
)

# We will define the exact features our model expects
class UserFeatures(BaseModel):
    user_id: int
    days_since_last_login: int
    streak_count: int
    lessons_completed_7d: int
    is_premium: int

@app.get("/")
def health_check():
    return {"status": "healthy", "message": "Churn API is running."}

@app.post("/predict")
def predict_churn(user: UserFeatures):
    # TODO: Load XGBoost model and return actual prediction
    # For now, return a mocked response
    mock_risk_score = 0.85 
    return {
        "user_id": user.user_id,
        "churn_risk_score": mock_risk_score,
        "action_required": mock_risk_score > 0.7 
    }