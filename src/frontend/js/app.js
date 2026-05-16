const API_BASE = 'http://localhost:8000';

const elements = {
    partnerSelector: document.getElementById('partner-selector'),
    riskStatus: document.getElementById('risk-status'),
    scoreText: document.getElementById('score-text'),
    scoreCircle: document.getElementById('score-circle'),
    suggestedAction: document.getElementById('suggested-action'),
    inspectBtn: document.getElementById('inspect-btn'),
    logicDetails: document.getElementById('logic-details'),
    signalContainer: document.getElementById('signal-container'),
    lastUpdated: document.getElementById('last-updated'),
    feedbackBtns: document.querySelectorAll('.btn-outline'),
    submitFeedback: document.getElementById('submit-feedback'),
    userContext: document.getElementById('user-context'),
    reviewNote: document.getElementById('review-note')
};

let currentPartnerId = null;
let currentPrediction = null;
let validationState = true; // True Positive by default

// Initialization
async function init() {
    await loadPartners();
    setupEventListeners();
}

async function loadPartners() {
    try {
        const res = await fetch(`${API_BASE}/partners`);
        const partners = await res.json();
        
        elements.partnerSelector.innerHTML = partners.map(p => 
            `<option value="${p.id}">${p.name}</option>`
        ).join('');
        
        if (partners.length > 0) {
            fetchPrediction(partners[0].id);
        }
    } catch (err) {
        console.error('Failed to load partners:', err);
    }
}

async function fetchPrediction(id) {
    currentPartnerId = id;
    try {
        const res = await fetch(`${API_BASE}/predict/${id}`);
        const data = await res.json();
        currentPrediction = data;
        updateUI(data);
    } catch (err) {
        console.error('Failed to fetch prediction:', err);
    }
}

function updateUI(data) {
    // Risk Status
    elements.riskStatus.textContent = data.status;
    elements.riskStatus.className = `badge ${data.status.toLowerCase().replace(' ', '-')}`;
    
    // Score & Radial
    elements.scoreText.textContent = `${data.score}%`;
    const offset = 100 - data.score;
    elements.scoreCircle.setAttribute('stroke-dasharray', `${data.score}, 100`);
    
    // Color of score based on status
    const colors = { 'Critical': '#ef4444', 'At Risk': '#f59e0b', 'On Track': '#10b981' };
    elements.scoreCircle.style.stroke = colors[data.status] || '#38bdf8';
    
    // Suggested Action
    elements.suggestedAction.textContent = data.suggested_action;
    
    // Signals
    renderSignals(data.signals);
    
    // Metadata
    elements.lastUpdated.textContent = new Date().toLocaleTimeString();
}

function renderSignals(signals) {
    elements.signalContainer.innerHTML = signals.map(s => {
        const color = s.status === 'critical' ? '#ef4444' : (s.status === 'warning' ? '#f59e0b' : '#10b981');
        const percentage = s.impact * 100 * 3; // Scalar for visualization
        return `
            <div class="signal-item">
                <div class="signal-header">
                    <span>${s.name}</span>
                    <span style="color: ${color}">${s.description}</span>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${Math.min(percentage, 100)}%; background: ${color}"></div>
                </div>
            </div>
        `;
    }).join('');
}

function setupEventListeners() {
    // Partner Switch
    elements.partnerSelector.addEventListener('change', (e) => {
        fetchPrediction(e.target.value);
    });

    // Inspect Logic Toggle
    elements.inspectBtn.addEventListener('click', () => {
        const isExpanded = elements.logicDetails.classList.contains('active');
        if (isExpanded) {
            elements.logicDetails.classList.remove('active');
            elements.inspectBtn.classList.remove('active');
        } else {
            elements.logicDetails.classList.add('active');
            elements.inspectBtn.classList.add('active');
        }
    });

    // Feedback Toggle (True/False Positive)
    elements.feedbackBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            elements.feedbackBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            validationState = btn.dataset.valid === 'true';
        });
    });

    // Submit Feedback Loop
    elements.submitFeedback.addEventListener('click', async () => {
        const payload = {
            partner_id: currentPartnerId,
            prediction_id: "demo-id",
            is_true_positive: validationState,
            user_context: elements.userContext.value,
            review_note: elements.reviewNote.value
        };

        try {
            const res = await fetch(`${API_BASE}/feedback`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            const result = await res.json();
            
            alert(`SLA Alert Resolved.\n${result.message}`);
            // Reset for demo
            elements.reviewNote.value = '';
        } catch (err) {
            console.error('Feedback failed:', err);
        }
    });
}

init();
