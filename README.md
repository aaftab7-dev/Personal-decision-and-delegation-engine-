# PDDE — Personal Decision & Delegation Engine

A rule-based task delegation system that evaluates team members against task parameters
and recommends the most suitable person for each task.

---

## Project Structure

```
pdde/
├── backend/
│   ├── __init__.py
│   ├── app.py                 # Flask REST API server
│   ├── db_manager.py          # SQLite CRUD operations
│   └── delegation_engine.py   # Scoring algorithm
├── database/
│   ├── schema.sql             # DB schema
│   └── pdde.db                # Auto-generated SQLite DB
├── frontend/
│   └── index.html             # Full standalone UI
├── requirements.txt
└── README.md
```

---

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Flask API server
```bash
cd pdde
python backend/app.py
```
Server starts at: `http://localhost:5000`

### 3. Open the frontend
Open `frontend/index.html` directly in any browser.
> The frontend works **standalone** (no server needed) using embedded JS logic + localStorage.
> To connect to the Flask backend instead, update the `API_BASE` in the JS (for full persistence).

---

## Delegation Algorithm

The delegation score is computed as:

```
score = (skill_match  × 0.35)
      + (reliability  × 0.25)
      + (availability × 0.25)
      - (risk_penalty × 0.15)
      + urgency_boost
```

Where:
- **skill_match** — Rewards over-qualification, penalises skill gaps
- **availability** — `10 - current_workload` (lower workload = more available)
- **reliability** — Direct member reliability rating (1–10)
- **risk_penalty** — Higher for high-risk tasks assigned to low-skill/reliability members
- **urgency_boost** — Multiplied by availability; urgent tasks prefer available members

Final score is clamped to **[0, 10]**.

### Recommendation Labels
| Score | Label |
|-------|-------|
| ≥ 8.0 | Highly Recommended |
| ≥ 6.0 | Recommended |
| ≥ 4.0 | Acceptable |
| < 4.0 | Not Recommended |

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | `/api/members` | List all members |
| POST   | `/api/members` | Add a member |
| PUT    | `/api/members/<id>` | Update member |
| DELETE | `/api/members/<id>` | Delete member |
| GET    | `/api/tasks` | List all tasks |
| POST   | `/api/tasks` | Create task |
| DELETE | `/api/tasks/<id>` | Delete task |
| PATCH  | `/api/tasks/<id>/status` | Update task status |
| GET    | `/api/delegate/<task_id>` | Run delegation engine |
| POST   | `/api/delegate/<task_id>/confirm` | Confirm delegation |
| GET    | `/api/stats` | Dashboard statistics |
| GET    | `/api/analytics/workload` | Member workload summary |
| GET    | `/api/analytics/log` | Full delegation history |

---

## Team

| Member | Contribution |
|--------|-------------|
| Aarushi Garg  | User Interface Design, System Interface Implementation |
| Aayan Pandit  | GitHub Repository Management, Project Integration |
| Aaftab Khan   | Database Design, System Diagrams & Documentation |

---

## Tech Stack

- **Language**: Python 3.x
- **Backend**: Flask + Flask-CORS
- **Database**: SQLite (via Python `sqlite3`)
- **Frontend**: Vanilla HTML/CSS/JavaScript (no build step)
- **Algorithm**: Rule-based weighted scoring engine
