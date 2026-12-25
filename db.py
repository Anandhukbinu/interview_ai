import sqlite3
from contextlib import closing
from pathlib import Path

DB = Path.home() / "avatar_interview.db"

QUESTIONS = [
    ("What is your full name?", "name"),
    ("What is your email address?", "email"),
    ("What is your mobile number?", "phone"),
    ("Where do you live? Please include the pincode.", "address"),
    ("How many years of experience do you have?", "number"),
    ("Tell me about a project you worked on.", "text"),
]

MESSAGES = {
    "welcome": "Hello, I am Maya. I will ask you a few questions.",
    "closing": "Thank you. Your details are saved.",
}


def run(sql, values=()):
    with closing(sqlite3.connect(DB)) as con, con:
        return con.execute(sql, values).fetchall()


def setup():
    run("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
    run("CREATE TABLE IF NOT EXISTS questions (id INTEGER PRIMARY KEY, question TEXT, type TEXT)")
    run("CREATE TABLE IF NOT EXISTS candidates (id INTEGER PRIMARY KEY, created_at TEXT DEFAULT (datetime('now', 'localtime')))")
    run("CREATE TABLE IF NOT EXISTS answers (candidate_id INTEGER, question TEXT, answer TEXT)")
    if not run("SELECT 1 FROM settings"):
        for key, value in MESSAGES.items():
            run("INSERT INTO settings VALUES (?, ?)", (key, value))
        save_questions(QUESTIONS)


def get_messages():
    return dict(run("SELECT key, value FROM settings"))


def get_questions():
    return run("SELECT question, type FROM questions ORDER BY id")


def save_questions(questions):
    with closing(sqlite3.connect(DB)) as con, con:
        con.execute("DELETE FROM questions")
        con.executemany("INSERT INTO questions (question, type) VALUES (?, ?)", questions)


def save_message(key, value):
    run("UPDATE settings SET value = ? WHERE key = ?", (value, key))


def save_candidate(answers):
    with closing(sqlite3.connect(DB)) as con, con:
        candidate_id = con.execute("INSERT INTO candidates DEFAULT VALUES").lastrowid
        con.executemany(
            "INSERT INTO answers VALUES (?, ?, ?)",
            [(candidate_id, question, answer) for question, answer in answers],
        )


def get_responses():
    rows = run(
        "SELECT c.id, c.created_at, a.question, a.answer FROM candidates c "
        "JOIN answers a ON a.candidate_id = c.id ORDER BY c.id DESC, a.rowid"
    )
    return [dict(zip(["candidate", "date", "question", "answer"], row)) for row in rows]
