"""
seed_data.py — Populate the PDDE database with demo team members and tasks.
Run this once: python seed_data.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from database.db import init_db, add_member, add_task

init_db()

# --- Team Members ---
members = [
    ("Priya Sharma",   "Backend Developer",   9, 8, 4, "Python, Django, REST APIs"),
    ("Rahul Mehta",    "Frontend Developer",  7, 9, 6, "React, TypeScript, CSS"),
    ("Sneha Iyer",     "ML Engineer",         8, 7, 3, "TensorFlow, PyTorch, Python"),
    ("Aakash Verma",   "DevOps Engineer",     7, 8, 7, "Docker, Kubernetes, CI/CD"),
    ("Divya Nair",     "QA Engineer",         6, 9, 5, "Selenium, Jest, Testing"),
]

for m in members:
    add_member(*m)

# --- Tasks ---
tasks = [
    ("Implement JWT Authentication",   "Add JWT-based auth to the REST API",    9, 9, 8, "Spring Security, JWT"),
    ("Build CI/CD Pipeline",           "Set up GitHub Actions for auto-deploy", 6, 7, 5, "Docker, GitHub Actions"),
    ("Write Unit Test Suite",          "Cover all service layer methods",        5, 8, 4, "JUnit, Mockito"),
    ("Optimize Database Queries",      "Improve slow queries in reporting module", 7, 8, 6, "SQL, PostgreSQL"),
    ("Design ML Recommendation Model","Prototype a task recommendation system", 4, 6, 5, "Python, Scikit-learn"),
]

for t in tasks:
    add_task(*t)

print("✓ Seed data inserted successfully.")
print(f"  → {len(members)} team members")
print(f"  → {len(tasks)} tasks")
