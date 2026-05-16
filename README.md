# 🗺️ Predictive SLA Monitor: Agentic Partner Intelligence

### Anticipating B2B Integration Breaches with Gemini-Powered Prescriptive Insights

![Gemini 1.5 Pro](https://img.shields.io/badge/AI-Gemini_3.1_Pro-blue?style=for-the-badge&logo=google-gemini)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Vanilla JS](https://img.shields.io/badge/Frontend-Vanilla_JS/CSS-F7DF1E?style=for-the-badge&logo=javascript)
![Role](https://img.shields.io/badge/Role-Senior_Technical_PM-orange?style=for-the-badge)

---

## 🔭 Project Vision

The **Predictive SLA Monitor** is a case study in **Agentic Operations**. It demonstrates how LLMs can be moved from simple chatbots to active "co-pilots" that monitor high-stakes B2B technical integrations. 

By analyzing multi-modal signals (API logs, support tickets, and Slack sentiment), the system identifies partners trending toward an SLA breach *before* it happens, providing Account Managers with a prescriptive "Next Best Action" to save the partnership.

---

## 🔴 The Problem Space: The "Reactive Firefighting" Trap

In enterprise SaaS, technical integration health is a black box for Account Managers (AMs). 
- **The Friction**: AMs rely on lagging indicators (Customer support tickets) or manual health checks.
- **The Consequence**: Technical delays often result in "Silent Churn"—where partners disengage long before the contract is up because the integration was too difficult.
- **The Goal**: Transition from **Reactive Firefighting** to **Predictive Intervention**.

---

## ✅ The Solution: Agentic Reasoning with Gemini 3.1 Pro

This prototype leverages **Gemini 3.1 Pro**'s reasoning capabilities to act as an "Intelligence Layer" over fragmented partner data.

### 1. Multi-Signal Reasoning
The system ingests raw signals—Ticket Velocity, API Inactivity, and Doc Engagement—and uses an agentic heuristic to calculate a **Delay Probability Score**. Unlike static dashboards, this model accounts for the *weight* of each signal relative to the partner's lifecycle.

### 2. Prescriptive Logic (Next Best Action)
Instead of just surfacing a risk, the agentic engine determines the **Primary Driver** of the friction and generates a tailored response. 
- *e.g., If API Silence is detected, the agent suggests a "Technical Health Check-in" email draft.*

### 3. Progressive Disclosure (Trust Building)
To mitigate "Black Box" distrust, the UI uses **Progressive Disclosure**. The "Inspect Logic" feature reveals the internal reasoning trace, showing exactly which signals (and from which data sources) contributed to the prediction.

---

## 📈 Product Impact & PM Takeaways

| Metric | Hypothesis | Strategic Takeaway |
| :--- | :--- | :--- |
| **SLA Breach Rate** | **-30% Reduction** | Proactive alerts prevent minor technical friction from escalating into breaches. |
| **Time-to-Resolution** | **-45% Faster** | Prescriptive actions eliminate the "What do I do now?" analysis phase for AMs. |
| **Automation Bias** | **Mitigated** | Mandatory review notes ensure the human AM remains the final decision-maker. |

> **PM Insight:** AI in the enterprise should not replace human judgment; it should **curate attention**. By surfacing only high-risk accounts with actionable suggestions, we optimize the AM's most limited resource: their time.

---

## 🎥 Visual Walkthrough: The Side-Panel in Action

> [!IMPORTANT]
> **What to observe in the demo:**
> 1. **State Tracking**: Watch how the risk status shifts as you toggle between partners with different signal profiles.
> 2. **Reasoning Trace**: Observe the "Inspect Logic" expansion which reveals the data attribution behind the score.
> 3. **The Feedback Loop**: Notice the guardrail where an AM must log a manual review note to "Resolve" the alert, feeding the "Data Flywheel" for model retraining.

![Predictive SLA Monitor Demo](./assets/demo_recording.webp)
*The Predictive SLA Monitor: Orchestrating complex B2B due-diligence with glassmorphic design and real-time agentic reasoning.*

---

## 🏗️ Repository Architecture

```text
predictive-sla-monitor/
├── src/
│   ├── backend/             # FastAPI logic & Agentic Engine
│   │   ├── main.py          # API Endpoints & Feedback Handling
│   │   ├── engine.py        # Prescriptive Heuristic Logic
│   │   ├── models.py        # Pydantic Schemas
│   │   └── mock_db.py       # Simulated Partner Data
│   └── frontend/            # High-fidelity Side-Panel UI
│       ├── index.html       # Semantic HTML5 Structure
│       ├── css/style.css    # Premium Design System (Glassmorphism)
│       └── js/app.js        # UI Orchestration & API Calls
├── docs/
│   └── PRODUCT_STRATEGY.md  # Deep dive into the "Why" and Roadmap
├── assets/                  # UI Screenshots & Demo Recordings
└── README.md                # Executive Case Study
```

---

## 🚀 Getting started

1. **Backend**: Navigate to `src/backend` in your terminal. Run `pip install -r requirements.txt` followed by `python main.py`.
2. **Frontend**: Open `src/frontend/index.html` directly in your web browser.

---

### ⚠️ Local Troubleshooting (macOS)
If the backend crashes on startup with an `[Errno 8] nodename nor servname provided` error, it is a known macOS local networking quirk. 
1. Open `src/backend/main.py`
2. Change `host="0.0.0.0"` to `host="127.0.0.1"` at the bottom of the file.
3. Remember to revert this to `0.0.0.0` before deploying to a cloud environment or Docker.
