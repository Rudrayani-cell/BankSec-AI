# BankSec AI — Backend Implementation Plan

Build a Python FastAPI backend for the BankSec AI Insider Threat Detection System, integrate it with the existing React frontend, and make it demonstration-ready.

## Current State

The frontend is fully built with React + Vite + Tailwind CSS inside the `frontend/` directory. It has 7 pages (Dashboard, Employee Monitoring, Risk Alerts, Behavior Analytics, Investigation Cases, System Logs, Settings) all powered by **static mock data** in `frontend/src/data/mockData.js`. The goal is to create a `backend/` directory with a real Python backend that serves data via REST APIs and includes AI/ML anomaly detection, then connect the frontend to it.

---

## Implementation Chunks (6 Steps)

We will implement the backend in **6 incremental chunks**. Each chunk is self-contained and testable before moving to the next.

---

### Chunk 1: Backend Foundation & Database Setup
**Estimated effort**: Core scaffolding

#### What we build:
- FastAPI project skeleton (`backend/main.py` with CORS enabled for Vite frontend)
- `requirements.txt` with all Python dependencies
- `config.py` for app configuration
- `database.py` with SQLAlchemy engine, session, and Base
- SQLAlchemy ORM models for all 4 entities:
  - `Employee` — id, name, role, department, last_login, risk_score, risk_level, status
  - `Alert` — id, employee_id (FK), action, time, risk_score, reasons (JSON), status
  - `Case` — id, employee, alert_type, risk_score, status, investigator, date
  - `SystemLog` — id, timestamp, level, source, message
- `seed_data.py` script that populates the database with ~50 employees, ~20 alerts, ~10 cases, and ~50 log entries using realistic banking scenario data

#### Files:
- `[NEW]` backend/main.py
- `[NEW]` backend/requirements.txt
- `[NEW]` backend/config.py
- `[NEW]` backend/database.py
- `[NEW]` backend/models/employee.py
- `[NEW]` backend/models/alert.py
- `[NEW]` backend/models/case.py
- `[NEW]` backend/models/log.py
- `[NEW]` backend/models/__init__.py
- `[NEW]` backend/seed_data.py

#### Verification:
- Run `python seed_data.py` → SQLite DB created with data
- Run `uvicorn main:app --reload` → Server starts on port 8000
- Visit `http://localhost:8000/docs` → Swagger UI loads

---

### Chunk 2: Pydantic Schemas + CRUD API Routes (Dashboard, Employees, Alerts)
**Estimated effort**: Core API layer

#### What we build:
- Pydantic schemas for request/response validation
- Dashboard API routes:
  - `GET /api/dashboard/stats` — aggregate counts (total monitored, active alerts, high-risk users, suspicious activities)
  - `GET /api/dashboard/timeline` — anomaly timeline data grouped by hour
  - `GET /api/dashboard/department-risk` — department-wise average risk scores
- Employees API routes:
  - `GET /api/employees` — list with search (`?search=`) and filter (`?risk_level=`)
  - `GET /api/employees/{id}` — single employee with behavior profile data
- Alerts API routes:
  - `GET /api/alerts` — list with status filter (`?status=Open`)
  - `POST /api/alerts/{id}/investigate` — update alert status

#### Files:
- `[NEW]` backend/schemas/__init__.py
- `[NEW]` backend/schemas/employee.py
- `[NEW]` backend/schemas/alert.py
- `[NEW]` backend/schemas/dashboard.py
- `[NEW]` backend/routes/__init__.py
- `[NEW]` backend/routes/dashboard.py
- `[NEW]` backend/routes/employees.py
- `[NEW]` backend/routes/alerts.py
- `[MODIFY]` backend/main.py — register routers

#### Verification:
- Test all endpoints via Swagger UI at `/docs`
- Confirm JSON responses match the shape expected by frontend components

---

### Chunk 3: Remaining API Routes (Analytics, Cases, Logs, Settings)
**Estimated effort**: Completing the API surface

#### What we build:
- Analytics API routes:
  - `GET /api/analytics/top-risky` — top N employees sorted by risk score
  - `GET /api/analytics/anomaly-distribution` — count of each anomaly type
  - `GET /api/analytics/insights` — AI-generated text insight string
- Cases API routes:
  - `GET /api/cases` — list all cases with search
  - `POST /api/cases` — create new case from an alert
  - `PATCH /api/cases/{id}` — update status/investigator
- Logs API routes:
  - `GET /api/logs` — list logs with search (`?search=`) and level filter (`?level=CRITICAL`)
- Settings API routes:
  - `GET /api/settings` — get current threshold and model toggle values
  - `PUT /api/settings` — update thresholds and model toggles

#### Files:
- `[NEW]` backend/schemas/case.py
- `[NEW]` backend/schemas/log.py
- `[NEW]` backend/schemas/settings.py
- `[NEW]` backend/routes/analytics.py
- `[NEW]` backend/routes/cases.py
- `[NEW]` backend/routes/logs.py
- `[NEW]` backend/routes/settings.py
- `[NEW]` backend/models/settings.py
- `[MODIFY]` backend/main.py — register new routers

#### Verification:
- All 18 endpoints testable via Swagger UI
- Full API surface ready for frontend integration

---

### Chunk 4: AI/ML Engine — Anomaly Detection & Risk Scoring
**Estimated effort**: ML integration

#### What we build:
- **Isolation Forest** anomaly detection model:
  - Trains on synthetic "normal" employee activity features (login_hour, session_duration, download_count, access_frequency, failed_logins)
  - Pre-fits at server startup using seeded historical data
  - Exposes prediction endpoint: `POST /api/ml/detect-anomalies`
- **Dynamic Risk Scorer**:
  - Multi-factor weighted formula (anomaly score 40%, off-hours 20%, data volume 20%, failed logins 10%, restricted access 10%)
  - Endpoint: `GET /api/ml/risk-score/{employee_id}`
- **Explainable reasons generator**:
  - Produces human-readable strings explaining why activity was flagged
  - Example: `["Off-hours login at 02:13 AM", "Download volume 5x above peer average"]`

#### Files:
- `[NEW]` backend/ml/__init__.py
- `[NEW]` backend/ml/anomaly_detector.py
- `[NEW]` backend/ml/risk_scorer.py
- `[NEW]` backend/routes/ml.py
- `[NEW]` backend/schemas/ml.py
- `[MODIFY]` backend/main.py — register ML router, initialize model on startup

#### Verification:
- `POST /api/ml/detect-anomalies` with sample activity data → returns anomaly flag + reasons
- `GET /api/ml/risk-score/EMP-023` → returns calculated risk score with breakdown
- Model predictions produce reasonable results for known risky vs. normal employees

---

### Chunk 5: Frontend ↔ Backend Integration
**Estimated effort**: Connecting all pages to live APIs

#### What we build:
- Create `src/api/apiClient.js` — centralized Axios/fetch wrapper with base URL config
- Create individual API service modules for each page:
  - `src/api/dashboard.js`
  - `src/api/employees.js`
  - `src/api/alerts.js`
  - `src/api/analytics.js`
  - `src/api/cases.js`
  - `src/api/logs.js`
  - `src/api/settings.js`
- Modify each page to use `useEffect` + `useState` to fetch data from APIs instead of importing from `mockData.js`
- Add loading states and error handling to each page
- Ensure all interactive actions work (filter alerts, search employees, create case, update settings)

#### Files:
- `[NEW]` frontend/src/api/apiClient.js
- `[NEW]` frontend/src/api/dashboard.js
- `[NEW]` frontend/src/api/employees.js
- `[NEW]` frontend/src/api/alerts.js
- `[NEW]` frontend/src/api/analytics.js
- `[NEW]` frontend/src/api/cases.js
- `[NEW]` frontend/src/api/logs.js
- `[NEW]` frontend/src/api/settings.js
- `[MODIFY]` frontend/src/pages/DashboardOverview.jsx
- `[MODIFY]` frontend/src/pages/EmployeeMonitoring.jsx
- `[MODIFY]` frontend/src/pages/RiskAlerts.jsx
- `[MODIFY]` frontend/src/pages/BehaviorAnalytics.jsx
- `[MODIFY]` frontend/src/pages/InvestigationCases.jsx
- `[MODIFY]` frontend/src/pages/SystemLogs.jsx
- `[MODIFY]` frontend/src/pages/Settings.jsx

#### Verification:
- Start both frontend (port 5173) and backend (port 8000)
- Navigate through all 7 pages — data loads from API, no mock data imports remain
- Interactive actions (search, filter, create case, investigate alert) work end-to-end

---

### Chunk 6: Demo Polish & Final Testing
**Estimated effort**: Polishing for presentation

#### What we build:
- Add loading skeletons/spinners while API data loads
- Add toast notifications for successful actions (case created, settings saved, alert investigated)
- Add error boundary / fallback UI for API failures
- Seed data enhancement — make demo scenarios more compelling:
  - A clear "insider fraud in progress" scenario with EMP-023
  - A "resolved investigation" scenario
  - Recent realistic timestamps
- Add a `start_demo.bat` / `start_demo.sh` script that launches both frontend and backend
- Final end-to-end walkthrough test

#### Files:
- `[MODIFY]` backend/seed_data.py — richer demo scenarios
- `[NEW]` start_demo.bat — one-click demo launcher (Windows)
- `[MODIFY]` Multiple frontend pages — loading states, toasts, polish
- `[MODIFY]` README.md — final setup instructions

#### Verification:
- Double-click `start_demo.bat` → both servers start
- Full walkthrough: Dashboard → Click high-risk employee → View anomalies → Go to Alerts → Investigate → Open Case → Check Logs → Tune Settings
- All transitions smooth, data consistent, no errors

---

## Implementation Order Summary

| Chunk | Name | Dependencies | Key Deliverable |
|-------|------|-------------|-----------------|
| **1** | Backend Foundation & DB | None | Server runs, DB seeded |
| **2** | Dashboard + Employee + Alert APIs | Chunk 1 | 10 endpoints working |
| **3** | Analytics + Cases + Logs + Settings APIs | Chunk 2 | All 18 endpoints working |
| **4** | AI/ML Engine | Chunk 1 | Anomaly detection + risk scoring |
| **5** | Frontend Integration | Chunks 2, 3, 4 | Frontend fetches from API |
| **6** | Demo Polish | Chunk 5 | Presentation-ready |

---

## Open Questions

> [!IMPORTANT]
> Please confirm the following before we start:
> 1. **Python version**: Do you have Python 3.10+ installed? Which version?
> 2. **Chunk-by-chunk**: Shall I start with **Chunk 1** now and we proceed step-by-step?
> 3. **Authentication**: Should we add a login page with JWT authentication, or keep it simple (no login) for the demo?
> 4. **Database**: SQLite is lightest for demo. Any preference for PostgreSQL instead?
