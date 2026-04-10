# BankSec AI — Team Implementation Plan

## Team Structure

| Role | Member | Stage |
|------|--------|-------|
| **Team Leader** | You | Stage 1 (Foundation) + Stage 3 (Merge & Polish) |
| **Member B** | Teammate 2 | Stage 2 — Parallel |
| **Member C** | Teammate 3 | Stage 2 — Parallel |
| **Member D** | Teammate 4 | Stage 2 — Parallel |

---

## Workflow Overview

```mermaid
graph TD
    S1["🔧 STAGE 1 — Leader<br/>Backend Foundation + Auth<br/>(Must complete first)"]
    S2B["👤 MEMBER B<br/>Dashboard + Employees<br/>(2 API route files, 2 pages)"]
    S2C["👤 MEMBER C<br/>Alerts + Cases + Logs<br/>(3 API route files, 3 pages)"]
    S2D["👤 MEMBER D<br/>Analytics + Settings + ML<br/>(2 API + ML engine, 2 pages)"]
    S3["🚀 STAGE 3 — Leader<br/>Merge + Demo Polish + Test"]

    S1 --> S2B
    S1 --> S2C
    S1 --> S2D
    S2B --> S3
    S2C --> S3
    S2D --> S3

    style S1 fill:#3B82F6,color:#fff
    style S2B fill:#F59E0B,color:#000
    style S2C fill:#10B981,color:#fff
    style S2D fill:#8B5CF6,color:#fff
    style S3 fill:#EF4444,color:#fff
```

> **Key rule**: Members B, C, D work on **separate files only** — zero overlap, zero dependency between them.

---

## Git Branching Strategy

```
main
 └── stage-1/foundation        ← Leader works here
      ├── feature/member-b     ← Member B branches from stage-1
      ├── feature/member-c     ← Member C branches from stage-1
      └── feature/member-d     ← Member D branches from stage-1
```

1. Leader completes Stage 1, pushes to `main`
2. Each member creates their branch from updated `main`
3. Each member pushes their branch when done
4. Leader merges all 3 branches in Stage 3

---

## STAGE 1 — Team Leader (You)

### Goal: Build the complete backend skeleton so teammates can plug in their code independently

### What you build:

#### 1. Backend Foundation
- `backend/main.py` — FastAPI app with CORS, all routers pre-registered (empty stubs)
- `backend/requirements.txt` — All Python dependencies
- `backend/config.py` — Configuration (DB path, CORS origins, JWT secret)
- `backend/database.py` — SQLAlchemy engine, SessionLocal, Base, get_db dependency

#### 2. ALL Database Models (so everyone shares the same schema)
- `backend/models/__init__.py` — Exports all models
- `backend/models/employee.py` — Employee table
- `backend/models/alert.py` — Alert table
- `backend/models/case.py` — InvestigationCase table
- `backend/models/log.py` — SystemLog table
- `backend/models/settings.py` — PlatformSettings table

#### 3. ALL Pydantic Schemas (so everyone has request/response types ready)
- `backend/schemas/__init__.py`
- `backend/schemas/employee.py` — EmployeeOut, EmployeeDetail
- `backend/schemas/alert.py` — AlertOut, AlertStatusUpdate
- `backend/schemas/case.py` — CaseOut, CaseCreate, CaseUpdate
- `backend/schemas/log.py` — LogOut
- `backend/schemas/settings.py` — SettingsOut, SettingsUpdate
- `backend/schemas/dashboard.py` — DashboardStats, TimelinePoint, DeptRisk
- `backend/schemas/ml.py` — AnomalyInput, AnomalyResult, RiskScoreResult

#### 4. Seed Data Script
- `backend/seed_data.py` — Populates DB with ~50 employees, ~20 alerts, ~10 cases, ~50 logs, default settings

#### 5. Stub Route Files (empty but registered)
Create every route file with an empty APIRouter so the app boots cleanly:
- `backend/routes/__init__.py`
- `backend/routes/dashboard.py` — empty router, prefix `/api/dashboard`
- `backend/routes/employees.py` — empty router, prefix `/api/employees`
- `backend/routes/alerts.py` — empty router, prefix `/api/alerts`
- `backend/routes/analytics.py` — empty router, prefix `/api/analytics`
- `backend/routes/cases.py` — empty router, prefix `/api/cases`
- `backend/routes/logs.py` — empty router, prefix `/api/logs`
- `backend/routes/settings.py` — empty router, prefix `/api/settings`
- `backend/routes/ml.py` — empty router, prefix `/api/ml`

#### 6. ML Stub
- `backend/ml/__init__.py`
- `backend/ml/anomaly_detector.py` — class stub with `train()` and `predict()` methods
- `backend/ml/risk_scorer.py` — class stub with `calculate_score()` method

#### 7. Shared Frontend API Client
- `frontend/src/api/apiClient.js` — Base fetch/axios wrapper with `BASE_URL = http://localhost:8000`

### Files created by Leader (total: ~25 files):

| File | Purpose |
|------|---------|
| `backend/main.py` | FastAPI app entry with CORS + all routers |
| `backend/requirements.txt` | Python dependencies |
| `backend/config.py` | Configuration |
| `backend/database.py` | SQLAlchemy setup |
| `backend/models/__init__.py` | Model exports |
| `backend/models/employee.py` | Employee model |
| `backend/models/alert.py` | Alert model |
| `backend/models/case.py` | Case model |
| `backend/models/log.py` | Log model |
| `backend/models/settings.py` | Settings model |
| `backend/schemas/__init__.py` | Schema exports |
| `backend/schemas/employee.py` | Employee schemas |
| `backend/schemas/alert.py` | Alert schemas |
| `backend/schemas/case.py` | Case schemas |
| `backend/schemas/log.py` | Log schemas |
| `backend/schemas/settings.py` | Settings schemas |
| `backend/schemas/dashboard.py` | Dashboard schemas |
| `backend/schemas/ml.py` | ML schemas |
| `backend/seed_data.py` | Demo data seeder |
| `backend/routes/__init__.py` | Route exports |
| `backend/routes/dashboard.py` | Empty stub |
| `backend/routes/employees.py` | Empty stub |
| `backend/routes/alerts.py` | Empty stub |
| `backend/routes/analytics.py` | Empty stub |
| `backend/routes/cases.py` | Empty stub |
| `backend/routes/logs.py` | Empty stub |
| `backend/routes/settings.py` | Empty stub |
| `backend/routes/ml.py` | Empty stub |
| `backend/ml/__init__.py` | ML module init |
| `backend/ml/anomaly_detector.py` | Detector class stub |
| `backend/ml/risk_scorer.py` | Scorer class stub |
| `frontend/src/api/apiClient.js` | Shared API client |

### Verification:
```bash
cd backend
python seed_data.py          # → banksec.db created with data
uvicorn main:app --reload    # → server starts, /docs shows all routes (empty)
```

---

## STAGE 2 — Parallel Development (No Dependencies Between Members)

---

### 👤 MEMBER B — Dashboard & Employee Monitoring

#### Scope: 2 backend route files + 2 frontend pages + 2 API modules

#### Backend (implement endpoints in existing stub files):

**`backend/routes/dashboard.py`** — 3 endpoints:
| Endpoint | Logic |
|----------|-------|
| `GET /api/dashboard/stats` | Count employees, active alerts, high-risk users, suspicious activities from DB |
| `GET /api/dashboard/timeline` | Group alerts by hour, return anomaly count per time slot |
| `GET /api/dashboard/department-risk` | Average risk score per department |

**`backend/routes/employees.py`** — 2 endpoints:
| Endpoint | Logic |
|----------|-------|
| `GET /api/employees` | List all employees, support `?search=` and `?risk_level=` query params |
| `GET /api/employees/{id}` | Return single employee with behavior profile (typical hours, most accessed, avg downloads) |

#### Frontend (connect pages to API):

| File | What to do |
|------|------------|
| `frontend/src/api/dashboard.js` | **[NEW]** — Functions: `getStats()`, `getTimeline()`, `getDeptRisk()` |
| `frontend/src/api/employees.js` | **[NEW]** — Functions: `getEmployees(search, riskLevel)`, `getEmployee(id)` |
| `frontend/src/pages/DashboardOverview.jsx` | **[MODIFY]** — Replace `mockData` imports with API calls using `useEffect`/`useState` |
| `frontend/src/pages/EmployeeMonitoring.jsx` | **[MODIFY]** — Fetch employees from API, search hits API instead of local filter |

#### Member B's file list (only these files — no others):
```
MODIFY  backend/routes/dashboard.py
MODIFY  backend/routes/employees.py
NEW     frontend/src/api/dashboard.js
NEW     frontend/src/api/employees.js
MODIFY  frontend/src/pages/DashboardOverview.jsx
MODIFY  frontend/src/pages/EmployeeMonitoring.jsx
```

---

### 👤 MEMBER C — Alerts, Investigation Cases & System Logs

#### Scope: 3 backend route files + 3 frontend pages + 3 API modules

#### Backend (implement endpoints in existing stub files):

**`backend/routes/alerts.py`** — 2 endpoints:
| Endpoint | Logic |
|----------|-------|
| `GET /api/alerts` | List alerts, support `?status=Open\|Investigating\|Resolved` filter |
| `POST /api/alerts/{id}/investigate` | Update alert status to "Investigating" |

**`backend/routes/cases.py`** — 3 endpoints:
| Endpoint | Logic |
|----------|-------|
| `GET /api/cases` | List all investigation cases, support `?search=` |
| `POST /api/cases` | Create new case (from alert data) |
| `PATCH /api/cases/{id}` | Update case status or assign investigator |

**`backend/routes/logs.py`** — 1 endpoint:
| Endpoint | Logic |
|----------|-------|
| `GET /api/logs` | List system logs, support `?search=` and `?level=CRITICAL` filters |

#### Frontend (connect pages to API):

| File | What to do |
|------|------------|
| `frontend/src/api/alerts.js` | **[NEW]** — Functions: `getAlerts(status)`, `investigateAlert(id)` |
| `frontend/src/api/cases.js` | **[NEW]** — Functions: `getCases(search)`, `createCase(data)`, `updateCase(id, data)` |
| `frontend/src/api/logs.js` | **[NEW]** — Functions: `getLogs(search, level)` |
| `frontend/src/pages/RiskAlerts.jsx` | **[MODIFY]** — Fetch from API, "Investigate" button calls `POST` |
| `frontend/src/pages/InvestigationCases.jsx` | **[MODIFY]** — Fetch from API, "New Case" button calls `POST` |
| `frontend/src/pages/SystemLogs.jsx` | **[MODIFY]** — Fetch from API, search/filter hits API |

#### Member C's file list (only these files — no others):
```
MODIFY  backend/routes/alerts.py
MODIFY  backend/routes/cases.py
MODIFY  backend/routes/logs.py
NEW     frontend/src/api/alerts.js
NEW     frontend/src/api/cases.js
NEW     frontend/src/api/logs.js
MODIFY  frontend/src/pages/RiskAlerts.jsx
MODIFY  frontend/src/pages/InvestigationCases.jsx
MODIFY  frontend/src/pages/SystemLogs.jsx
```

---

### 👤 MEMBER D — Behavior Analytics, Settings & ML Engine

#### Scope: 2 backend route files + ML engine + 2 frontend pages + 2 API modules

#### Backend (implement endpoints + build ML engine):

**`backend/routes/analytics.py`** — 3 endpoints:
| Endpoint | Logic |
|----------|-------|
| `GET /api/analytics/top-risky` | Top N employees sorted by risk score descending |
| `GET /api/analytics/anomaly-distribution` | Count alerts grouped by anomaly type |
| `GET /api/analytics/insights` | Return AI-generated text insight based on current data patterns |

**`backend/routes/settings.py`** — 2 endpoints:
| Endpoint | Logic |
|----------|-------|
| `GET /api/settings` | Return current thresholds + model toggle states from Settings table |
| `PUT /api/settings` | Update thresholds + model toggles |

**`backend/ml/anomaly_detector.py`** — Full implementation:
- Isolation Forest model trained on employee activity features
- `train(data)` — fit on historical normal activity
- `predict(activity)` — return anomaly flag + explainable reasons

**`backend/ml/risk_scorer.py`** — Full implementation:
- Multi-factor weighted risk score calculator
- `calculate_score(employee_data)` — return 0–100 score with breakdown

**`backend/routes/ml.py`** — 2 endpoints:
| Endpoint | Logic |
|----------|-------|
| `POST /api/ml/detect-anomalies` | Accept activity data, run anomaly detector, return results |
| `GET /api/ml/risk-score/{employee_id}` | Calculate and return real-time risk score |

#### Frontend (connect pages to API):

| File | What to do |
|------|------------|
| `frontend/src/api/analytics.js` | **[NEW]** — Functions: `getTopRisky()`, `getAnomalyDist()`, `getInsights()` |
| `frontend/src/api/settings.js` | **[NEW]** — Functions: `getSettings()`, `updateSettings(data)` |
| `frontend/src/pages/BehaviorAnalytics.jsx` | **[MODIFY]** — Fetch charts from API, show live AI insight |
| `frontend/src/pages/Settings.jsx` | **[MODIFY]** — Load/save settings from API, "Save Changes" calls `PUT` |

#### Member D's file list (only these files — no others):
```
MODIFY  backend/routes/analytics.py
MODIFY  backend/routes/settings.py
MODIFY  backend/ml/anomaly_detector.py
MODIFY  backend/ml/risk_scorer.py
MODIFY  backend/routes/ml.py
NEW     frontend/src/api/analytics.js
NEW     frontend/src/api/settings.js
MODIFY  frontend/src/pages/BehaviorAnalytics.jsx
MODIFY  frontend/src/pages/Settings.jsx
```

---

## STAGE 3 — Leader (Merge + Demo Polish)

### Goal: Integrate all branches, resolve conflicts, polish for presentation

#### Tasks:
1. **Merge** all 3 feature branches into `main`
2. **Resolve** any merge conflicts (should be minimal due to file isolation)
3. **Integration test** — walk through all 7 pages end-to-end
4. **Add loading skeletons** while API data loads on each page
5. **Add toast notifications** for actions (alert investigated, case created, settings saved)
6. **Enrich seed data** — make demo scenarios more compelling
7. **Create `start_demo.bat`** — one-click launcher for both servers
8. **Update `README.md`** with final setup instructions
9. **Final walkthrough** — record demo flow

---

## Workload Balance Summary

| Member | Backend Endpoints | Frontend Pages | ML Work | Difficulty |
|--------|:-:|:-:|:-:|:-:|
| **Leader (You)** | 0 (stubs only) | 0 | Stubs | 🔧 Foundation |
| **Member B** | 5 | 2 | None | ⭐⭐ Medium |
| **Member C** | 6 | 3 | None | ⭐⭐ Medium |
| **Member D** | 7 | 2 | Full ML engine | ⭐⭐⭐ Hard |

> [!TIP]
> Member D has the ML complexity but fewer frontend pages. Members B and C are balanced — C has one more page but simpler endpoints. This keeps the workload fair.

---

## File Ownership Matrix (Zero Overlap)

| File | Leader | B | C | D |
|------|:------:|:---:|:---:|:---:|
| `backend/main.py` | ✅ | | | |
| `backend/requirements.txt` | ✅ | | | |
| `backend/config.py` | ✅ | | | |
| `backend/database.py` | ✅ | | | |
| `backend/models/*` (all) | ✅ | | | |
| `backend/schemas/*` (all) | ✅ | | | |
| `backend/seed_data.py` | ✅ | | | |
| `backend/routes/dashboard.py` | stub | ✅ | | |
| `backend/routes/employees.py` | stub | ✅ | | |
| `backend/routes/alerts.py` | stub | | ✅ | |
| `backend/routes/cases.py` | stub | | ✅ | |
| `backend/routes/logs.py` | stub | | ✅ | |
| `backend/routes/analytics.py` | stub | | | ✅ |
| `backend/routes/settings.py` | stub | | | ✅ |
| `backend/routes/ml.py` | stub | | | ✅ |
| `backend/ml/anomaly_detector.py` | stub | | | ✅ |
| `backend/ml/risk_scorer.py` | stub | | | ✅ |
| `frontend/src/api/apiClient.js` | ✅ | | | |
| `frontend/src/api/dashboard.js` | | ✅ | | |
| `frontend/src/api/employees.js` | | ✅ | | |
| `frontend/src/api/alerts.js` | | | ✅ | |
| `frontend/src/api/cases.js` | | | ✅ | |
| `frontend/src/api/logs.js` | | | ✅ | |
| `frontend/src/api/analytics.js` | | | | ✅ |
| `frontend/src/api/settings.js` | | | | ✅ |
| `frontend/src/pages/DashboardOverview.jsx` | | ✅ | | |
| `frontend/src/pages/EmployeeMonitoring.jsx` | | ✅ | | |
| `frontend/src/pages/RiskAlerts.jsx` | | | ✅ | |
| `frontend/src/pages/InvestigationCases.jsx` | | | ✅ | |
| `frontend/src/pages/SystemLogs.jsx` | | | ✅ | |
| `frontend/src/pages/BehaviorAnalytics.jsx` | | | | ✅ |
| `frontend/src/pages/Settings.jsx` | | | | ✅ |
| `start_demo.bat` | ✅ (Stage 3) | | | |

> [!IMPORTANT]
> **Every file has exactly ONE owner.** No two members ever edit the same file. This guarantees zero merge conflicts during Stage 3.

---

## Quick Reference for Each Member

### For Member B:
```
"Your job: Make the Dashboard and Employee Monitoring pages work with real backend data.
- Implement 5 API endpoints in backend/routes/dashboard.py and employees.py
- Create 2 frontend API modules in frontend/src/api/
- Update 2 React pages to fetch from API instead of mockData
- Use the schemas from backend/schemas/ and the db session from backend/database.py
- Test by running: uvicorn main:app --reload (backend) + npm run dev (frontend)"
```

### For Member C:
```
"Your job: Make the Alerts, Cases, and System Logs pages work with real backend data.
- Implement 6 API endpoints in backend/routes/alerts.py, cases.py, and logs.py
- Create 3 frontend API modules in frontend/src/api/
- Update 3 React pages to fetch from API instead of mockData
- Use the schemas from backend/schemas/ and the db session from backend/database.py
- Test by running: uvicorn main:app --reload (backend) + npm run dev (frontend)"
```

### For Member D:
```
"Your job: Build the AI/ML engine and make Analytics + Settings pages work.
- Implement Isolation Forest anomaly detection in backend/ml/anomaly_detector.py
- Implement risk scoring formula in backend/ml/risk_scorer.py
- Implement 7 endpoints in backend/routes/analytics.py, settings.py, and ml.py
- Create 2 frontend API modules in frontend/src/api/
- Update 2 React pages to fetch from API instead of mockData
- Test by running: uvicorn main:app --reload (backend) + npm run dev (frontend)"
```
