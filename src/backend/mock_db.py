PARTNERS = {
    "acme-001": {
        "name": "Acme Corp",
        "industry": "FinTech",
        "signals": {
            "ticket_velocity": 12,      # High number of recent tickets
            "api_inactivity": 6,       # 6 days since last call
            "doc_engagement": 85,      # High page views but no implementation
            "sentiment": 0.3           # Negative sentiment in last sync
        }
    },
    "globex-002": {
        "name": "Globex International",
        "industry": "Logistics",
        "signals": {
            "ticket_velocity": 4,       # Normal
            "api_inactivity": 1,       # Fresh
            "doc_engagement": 15,      # Low
            "sentiment": 0.8           # Positive
        }
    },
    "stark-003": {
        "name": "Stark Industries",
        "industry": "Energy",
        "signals": {
            "ticket_velocity": 25,      # Spike!
            "api_inactivity": 0,       # Very active
            "doc_engagement": 40,      # Moderate
            "sentiment": 0.6           # Neutral-Positive
        }
    }
}
