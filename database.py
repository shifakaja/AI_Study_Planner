import sqlite3
from pathlib import Path
from datetime import date, timedelta

DB_PATH = Path(__file__).parent / "study_planner.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            exam_date TEXT,
            difficulty TEXT,
            target_hours REAL DEFAULT 0
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_name TEXT NOT NULL,
            study_date TEXT NOT NULL,
            hours REAL NOT NULL,
            topics TEXT
        )
    """)

    conn.commit()
    conn.close()


# ---------------- SUBJECT FUNCTIONS ----------------

def add_subject(name, exam_date, difficulty, target_hours):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO subjects
        (name, exam_date, difficulty, target_hours)
        VALUES (?, ?, ?, ?)
    """, (name, str(exam_date), difficulty, target_hours))

    conn.commit()
    conn.close()


def get_subjects():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM subjects ORDER BY id DESC")
    data = cursor.fetchall()

    conn.close()
    return data


def delete_subject(subject_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM subjects WHERE id = ?",
        (subject_id,)
    )

    conn.commit()
    conn.close()


# ---------------- STUDY SESSION FUNCTIONS ----------------

def add_study_session(subject_name, study_date, hours, topics):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO study_sessions
        (subject_name, study_date, hours, topics)
        VALUES (?, ?, ?, ?)
    """, (subject_name, str(study_date), hours, topics))

    conn.commit()
    conn.close()


def get_study_sessions():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM study_sessions
        ORDER BY study_date DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return data


def get_sessions_by_subject(subject_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM study_sessions
        WHERE subject_name = ?
        ORDER BY study_date DESC
    """, (subject_name,))

    data = cursor.fetchall()
    conn.close()

    return data


# ---------------- STUDY HOUR CALCULATIONS ----------------

def get_total_study_hours():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(hours) FROM study_sessions")
    result = cursor.fetchone()[0]

    conn.close()
    return result or 0


def get_today_study_hours():
    conn = get_connection()
    cursor = conn.cursor()

    today = date.today().isoformat()

    cursor.execute("""
        SELECT SUM(hours)
        FROM study_sessions
        WHERE study_date = ?
    """, (today,))

    result = cursor.fetchone()[0]
    conn.close()

    return result or 0


def get_weekly_study_hours():
    conn = get_connection()
    cursor = conn.cursor()

    start_date = (date.today() - timedelta(days=6)).isoformat()

    cursor.execute("""
        SELECT SUM(hours)
        FROM study_sessions
        WHERE study_date >= ?
    """, (start_date,))

    result = cursor.fetchone()[0]
    conn.close()

    return result or 0


# ---------------- ANALYTICS FUNCTIONS ----------------

def get_subject_wise_hours():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT subject_name, SUM(hours)
        FROM study_sessions
        GROUP BY subject_name
    """)

    data = cursor.fetchall()
    conn.close()

    return data


def get_daily_study_hours():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT study_date, SUM(hours)
        FROM study_sessions
        GROUP BY study_date
        ORDER BY study_date
    """)

    data = cursor.fetchall()
    conn.close()

    return data


# ---------------- STUDY TIMER FUNCTION ----------------

def add_completed_timer_session(
    subject_name,
    study_date,
    focus_minutes
):
    hours = focus_minutes / 60

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO study_sessions
        (subject_name, study_date, hours, topics)
        VALUES (?, ?, ?, ?)
    """, (
        subject_name,
        str(study_date),
        hours,
        f"Completed focus timer ({focus_minutes} minutes)"
    ))

    conn.commit()
    conn.close()