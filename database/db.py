import sqlite3
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import config

DB_PATH = config.DATABASE_PATH

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.executescript("""
        CREATE TABLE IF NOT EXISTS team_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            skill_level INTEGER NOT NULL CHECK(skill_level BETWEEN 1 AND 10),
            reliability INTEGER NOT NULL CHECK(reliability BETWEEN 1 AND 10),
            current_workload INTEGER NOT NULL CHECK(current_workload BETWEEN 1 AND 10),
            expertise_tags TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            urgency INTEGER NOT NULL CHECK(urgency BETWEEN 1 AND 10),
            importance INTEGER NOT NULL CHECK(importance BETWEEN 1 AND 10),
            risk_level INTEGER NOT NULL CHECK(risk_level BETWEEN 1 AND 10),
            required_skill TEXT DEFAULT '',
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS delegations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            delegation_score REAL NOT NULL,
            rationale TEXT DEFAULT '',
            delegated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (task_id) REFERENCES tasks(id),
            FOREIGN KEY (member_id) REFERENCES team_members(id)
        );
    """)
    conn.commit()
    conn.close()


# --- Team Members CRUD ---

def add_member(name, role, skill_level, reliability, current_workload, expertise_tags=""):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO team_members (name, role, skill_level, reliability, current_workload, expertise_tags) VALUES (?, ?, ?, ?, ?, ?)",
        (name, role, skill_level, reliability, current_workload, expertise_tags)
    )
    conn.commit()
    member_id = c.lastrowid
    conn.close()
    return member_id


def get_all_members():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM team_members ORDER BY name").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_member(member_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM team_members WHERE id = ?", (member_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def update_member(member_id, name, role, skill_level, reliability, current_workload, expertise_tags):
    conn = get_connection()
    conn.execute(
        "UPDATE team_members SET name=?, role=?, skill_level=?, reliability=?, current_workload=?, expertise_tags=? WHERE id=?",
        (name, role, skill_level, reliability, current_workload, expertise_tags, member_id)
    )
    conn.commit()
    conn.close()


def delete_member(member_id):
    conn = get_connection()
    conn.execute("DELETE FROM team_members WHERE id = ?", (member_id,))
    conn.commit()
    conn.close()


# --- Tasks CRUD ---

def add_task(title, description, urgency, importance, risk_level, required_skill=""):
    conn = get_connection()
    c = conn.cursor()
    c.execute(
        "INSERT INTO tasks (title, description, urgency, importance, risk_level, required_skill) VALUES (?, ?, ?, ?, ?, ?)",
        (title, description, urgency, importance, risk_level, required_skill)
    )
    conn.commit()
    task_id = c.lastrowid
    conn.close()
    return task_id


def get_all_tasks():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_task(task_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def update_task_status(task_id, status):
    conn = get_connection()
    conn.execute("UPDATE tasks SET status=? WHERE id=?", (status, task_id))
    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = get_connection()
    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()


# --- Delegations ---

def save_delegation(task_id, member_id, score, rationale):
    conn = get_connection()
    conn.execute(
        "INSERT INTO delegations (task_id, member_id, delegation_score, rationale) VALUES (?, ?, ?, ?)",
        (task_id, member_id, score, rationale)
    )
    conn.execute("UPDATE tasks SET status='delegated' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()


def get_delegation_history():
    conn = get_connection()
    rows = conn.execute("""
        SELECT d.*, t.title AS task_title, t.urgency, t.importance, t.risk_level,
               m.name AS member_name, m.role AS member_role
        FROM delegations d
        JOIN tasks t ON d.task_id = t.id
        JOIN team_members m ON d.member_id = m.id
        ORDER BY d.delegated_at DESC
    """).fetchall()
    conn.close()
    return [dict(r) for r in rows]
