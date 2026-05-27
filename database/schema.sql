-- PDDE Database Schema

CREATE TABLE IF NOT EXISTS team_members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    skill_level INTEGER NOT NULL CHECK(skill_level BETWEEN 1 AND 10),
    reliability INTEGER NOT NULL CHECK(reliability BETWEEN 1 AND 10),
    current_workload INTEGER NOT NULL CHECK(current_workload BETWEEN 1 AND 10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    urgency INTEGER NOT NULL CHECK(urgency BETWEEN 1 AND 10),
    importance INTEGER NOT NULL CHECK(importance BETWEEN 1 AND 10),
    risk_level INTEGER NOT NULL CHECK(risk_level BETWEEN 1 AND 10),
    required_skill INTEGER NOT NULL CHECK(required_skill BETWEEN 1 AND 10),
    status TEXT DEFAULT 'pending',
    assigned_to INTEGER REFERENCES team_members(id),
    delegation_score REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS delegation_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER REFERENCES tasks(id),
    member_id INTEGER REFERENCES team_members(id),
    score REAL,
    delegated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
