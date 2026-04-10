# Component 2: AI/ML Strategy & Implementation Roadmap

This document outlines the high-level strategy for the BankSec AI Anomaly Detection engine. It is designed to guide the team member (Member D) through implementation and provide the "pitch" logic for judges.

---

## 1. The AI Vision: "The Invisible Sentry"

**The Concept:**
Instead of setting rigid rules (e.g., "Alert if > 500MB"), BankSec AI uses **Unsupervised Behavioral Analysis**. It learns what "Normal" looks like for every specific employee and alerts only when that behavior deviates significantly.

**Why this wins with judges:**
- **Zero-Day Threat Detection**: It catches threats that haven't been seen before because it doesn't rely on known "fraud patterns"—only on "unusual behavior."
- **Reduced Alert Fatigue**: It filters out high-volume tasks that are normal for some roles (e.g., DB admins) but flags them for others (e.g., HR staff).

---

## 2. Our Model: Isolation Forest

We have chosen **Isolation Forest** for our core anomaly detection.

### How to explain it to Judges:
> *"We use an Isolation Forest algorithm. Think of it like this: If we try to describe a 'normal' employee's day, it takes many steps (logs in at 9 AM, opens 5 files, stays 8 hours). But to describe an 'anomaly' like Bob's 2 AM bulk download, it's so different that it 'stands out' almost immediately. The algorithm 'isolates' these outliers by seeing how few steps it takes to separate them from the rest of the data crowd."*

**Key Features (The Data inputs):**
1. **Temporal Context**: *When* is the action happening? (Login Hour)
2. **Velocity**: *How much* data is moving? (MB per minute)
3. **Volume**: Total data exported (MB).
4. **Scope**: Is the employee accessing resources outside their usual department?

---

## 3. Implementation Roadmap (Member D)

Member D will execute the implementation in four clear phases:

### Phase 1: Data Preparation (The Foundation)
- Define the feature set (hour, volume, resource type, etc.).
- Create a script to generate "Normal" historical logs so the model has something to learn from.

### Phase 2: Model Training (The Intelligence)
- Implement the `train()` method in `backend/ml/anomaly_detector.py`.
- Configure the `contamination` parameter (how strict should the AI be?).

### Phase 3: Pipeline Integration (The Connection)
- Connect the `POST /api/activity/log` route to the ML engine.
- Replace hardcoded "Mock" alerts with real predictions from the model.

### Phase 4: Risk Scoring & Reasoning (The XAI)
- Use the `RiskScorer` to combine ML confidence with business rules.
- **Explainable AI (XAI)**: Ensure the alert reasons are human-readable (e.g., *"Flagged because data volume is 85% higher than peers"*).

---

## 4. Key Talking Points for Presentation

When the judges ask "How does your AI work?", use these points:

- **"Unsupervised Learning"**: We don't need "labeled" fraud data. The system learns the bank's unique environment on its own.
- **"Explainability"**: Every alert tells the security admin *exactly why* the AI is suspicious, providing transparency.
- **"Dynamic Risk Scoring"**: Risk isn't just "Yes/No." We calculate a score from 0-100 that evolves as behavior changes.
- **"Real-time Pipeline"**: Logs are analyzed in milliseconds, allowing the admin to stop a breach *while it's happening.*

---

## 5. Visual Suggestions for the Team
- **Anomaly Heatmap**: A chart showing dots (logs) where anomalies are highlighted in red.
- **Risk Trend Line**: A line graph showing Bob's risk score spiking at 2 AM.
