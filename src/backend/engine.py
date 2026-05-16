from typing import Dict, Any
from models import Signal, PredictionResponse
from datetime import datetime

def calculate_sla_risk(partner_id: str, data: Dict[str, Any]) -> PredictionResponse:
    signals = data["signals"]
    
    # Weights
    W_TICKET = 0.3
    W_API = 0.4
    W_DOC = 0.2
    W_SENT = 0.1
    
    # Normalized Signal Values (0 to 1)
    # Ticket velocity: > 20 is critical
    s_ticket = min(signals["ticket_velocity"] / 20.0, 1.0)
    # API Inactivity: > 7 days is critical
    s_api = min(signals["api_inactivity"] / 7.0, 1.0)
    # Doc Engagement: > 100 views without success is high
    s_doc = min(signals["doc_engagement"] / 100.0, 1.0)
    # Sentiment: inverted (0 is bad, 1 is good)
    s_sent = 1.0 - signals["sentiment"]
    
    # Weighted Score
    total_score = (s_ticket * W_TICKET) + (s_api * W_API) + (s_doc * W_DOC) + (s_sent * W_SENT)
    
    # Determine Primary Driver
    impacts = {
        "Ticket Velocity": s_ticket * W_TICKET,
        "API Inactivity": s_api * W_API,
        "Doc Engagement": s_doc * W_DOC,
        "Sentiment Decay": s_sent * W_SENT
    }
    primary_driver = max(impacts, key=impacts.get)
    
    # Suggested Action Mapping (Prescriptive AI)
    action_map = {
        "Ticket Velocity": "Schedule Technical Deep-Dive",
        "API Inactivity": "Draft 'Integration Health' Check-in",
        "Doc Engagement": "Page Solutions Engineer for Office Hours",
        "Sentiment Decay": "Escalate to Account Executive"
    }
    suggested_action = action_map.get(primary_driver, "Review Account Logs")
    
    # Status Bucketing
    if total_score > 0.75:
        status = "Critical"
    elif total_score > 0.45:
        status = "At Risk"
    else:
        status = "On Track"
        
    # Build Signal Objects
    signal_list = [
        Signal(
            name="Ticket Velocity", 
            value=signals["ticket_velocity"], 
            impact=impacts["Ticket Velocity"],
            status="critical" if s_ticket > 0.7 else "nominal",
            description=f"{signals['ticket_velocity']} tickets in 48h"
        ),
        Signal(
            name="API Inactivity", 
            value=signals["api_inactivity"], 
            impact=impacts["API Inactivity"],
            status="critical" if s_api > 0.7 else "nominal",
            description=f"{signals['api_inactivity']} days since last call"
        ),
        Signal(
            name="Doc Engagement", 
            value=signals["doc_engagement"], 
            impact=impacts["Doc Engagement"],
            status="warning" if s_doc > 0.7 else "nominal",
            description=f"{signals['doc_engagement']} page views"
        ),
        Signal(
            name="Sentiment", 
            value=signals["sentiment"], 
            impact=impacts["Sentiment Decay"],
            status="warning" if s_sent > 0.5 else "nominal",
            description=f"{int(signals['sentiment']*100)}% positive sentiment"
        )
    ]
    
    return PredictionResponse(
        partner_id=partner_id,
        partner_name=data["name"],
        score=round(total_score * 100, 1),
        status=status,
        primary_driver=primary_driver,
        suggested_action=suggested_action,
        signals=signal_list,
        timestamp=datetime.now()
    )
