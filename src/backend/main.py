import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from models import PredictionResponse, FeedbackRequest
from mock_db import PARTNERS
from engine import calculate_sla_risk

app = FastAPI(title="Predictive SLA Monitor API")

# Enable CORS for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/partners", response_model=List[dict])
async def get_partners():
    return [{"id": k, "name": v["name"]} for k, v in PARTNERS.items()]

@app.get("/predict/{partner_id}", response_model=PredictionResponse)
async def get_prediction(partner_id: str):
    if partner_id not in PARTNERS:
        raise HTTPException(status_code=404, detail="Partner not found")
    
    partner_data = PARTNERS[partner_id]
    prediction = calculate_sla_risk(partner_id, partner_data)
    return prediction

@app.post("/feedback")
async def submit_feedback(feedback: FeedbackRequest):
    # In a real app, this would be logged to a database for model retraining
    # For the prototype, we simulate a successful ingestion
    print(f"FEEDBACK RECEIVED: Partner={feedback.partner_id}, Valid={feedback.is_true_positive}")
    print(f"Context: {feedback.user_context} | Note: {feedback.review_note}")
    
    return {
        "status": "success",
        "message": "Feedback captured for model optimization loop."
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)