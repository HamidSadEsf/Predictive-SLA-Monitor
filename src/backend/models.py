from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Signal(BaseModel):
    name: str
    value: float  # Raw value (e.g. 5 days)
    impact: float # Contribution to the 0-1 score (e.g. 0.2)
    status: str   # "nominal", "warning", "critical"
    description: str

class PredictionResponse(BaseModel):
    partner_id: str
    partner_name: str
    score: float  # 0.0 to 1.0
    status: str   # "On Track", "At Risk", "Critical"
    primary_driver: str
    suggested_action: str
    signals: List[Signal]
    timestamp: datetime = Field(default_factory=datetime.now)

class FeedbackRequest(BaseModel):
    partner_id: str
    prediction_id: str
    is_true_positive: bool
    review_note: str
    user_context: str # e.g. "Spoke to CTO"
