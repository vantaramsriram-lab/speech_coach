import sqlite3
from pathlib import Path
from contextlib import closing
from pydantic import BaseModel


class DailyReport(BaseModel):
    report: str
    tomorrow_goal: str


DB_PATH = Path(__file__).resolve().parents[2] / "data" / "speech_coach.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_reports (
                date TEXT PRIMARY KEY NOT NULL,
                report TEXT NOT NULL,
                tomorrow_goal TEXT NOT NULL
            )
        """)

        conn.commit()


def save_report(date: str, report, tomorrow_goal):
    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO daily_reports (date, report, tomorrow_goal)
            VALUES (?, ?, ?)
            ON CONFLICT(date) DO UPDATE SET
                report = excluded.report,
                tomorrow_goal = excluded.tomorrow_goal
        """, (date, report, tomorrow_goal))

        conn.commit()


def get_previous_goal() -> dict | None:
    with closing(get_connection()) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT date, report, tomorrow_goal
            FROM daily_reports
            WHERE date = DATE('now', 'localtime', '-1 day')
        """)

        row = cursor.fetchone()
        return dict(row) if row else None


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
    # USE THIS FOR TESTING PURPOSE
#     with closing(get_connection()) as conn:
#       cursor = conn.cursor()
#       cursor.execute("""
#         SELECT * 
#         FROM daily_reports
# """)

#       for row in cursor.fetchall():
#         print(dict(row))