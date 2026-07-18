import json
import os
from datetime import datetime

DB_FILE = "analyzer_history.json"

def init_db():
    """Initializes the database JSON file if it does not exist."""
    if not os.path.exists(DB_FILE):
        default_data = {
            "resumes": [],
            "github": [],
            "interviews": []
        }
        try:
            with open(DB_FILE, "w") as f:
                json.dump(default_data, f, indent=4)
        except Exception as e:
            print(f"Error initializing DB: {e}")

def load_db():
    """Loads database content, handles corrupted/empty files gracefully."""
    init_db()
    try:
        with open(DB_FILE, "r") as f:
            data = json.load(f)
            # Ensure all keys exist
            for key in ["resumes", "github", "interviews"]:
                if key not in data:
                    data[key] = []
            return data
    except Exception:
        return {"resumes": [], "github": [], "interviews": []}

def save_db(data):
    """Saves database state back to the JSON file."""
    try:
        with open(DB_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Error saving database: {e}")

def save_resume_record(name, score, completeness, project_score, readiness, health):
    """Saves a single resume analysis score sheet."""
    data = load_db()
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "name": name,
        "score": float(score),
        "completeness": float(completeness),
        "project_score": float(project_score),
        "readiness": float(readiness),
        "health": float(health)
    }
    data["resumes"].append(record)
    save_db(data)

def get_resume_records():
    """Returns all resume score history."""
    data = load_db()
    return data.get("resumes", [])

def save_github_record(username, score, repo_count, languages):
    """Saves a GitHub analysis score card."""
    data = load_db()
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "username": username,
        "score": float(score),
        "repo_count": int(repo_count),
        "languages": languages
    }
    data["github"].append(record)
    save_db(data)

def get_github_records():
    """Returns all GitHub profile analysis history."""
    data = load_db()
    return data.get("github", [])

def save_interview_record(role, type_, avg_confidence, avg_communication, qna_history):
    """Saves interview scores and performance history."""
    data = load_db()
    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "role": role,
        "type": type_,
        "avg_confidence": float(avg_confidence),
        "avg_communication": float(avg_communication),
        "qna_history": qna_history
    }
    data["interviews"].append(record)
    save_db(data)

def get_interview_records():
    """Returns mock interview sessions history."""
    data = load_db()
    return data.get("interviews", [])
