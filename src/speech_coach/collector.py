import os
import sqlite3
from pathlib import Path

DB_PATH = Path(os.environ["APPDATA"])/"Wispr Flow"/"flow.sqlite"

def fetch_today_dictations():
  conn = sqlite3.connect(
    DB_PATH.as_uri() + "?mode=ro", 
    uri=True
  )
  conn.row_factory = sqlite3.Row
  try:
    cursor = conn.execute(
    """
            SELECT
                timestamp,
                asrText,
                app
            FROM History
            WHERE DATE(timestamp, 'localtime') = DATE('now', 'localtime')
            ORDER BY timestamp ASC
    """
    )
    return [dict(row) for row in cursor.fetchall()]
  except Exception as e:
    print("Error in fetching data: ", e)
  finally:
    conn.close()
if __name__ == "__main__":
    dictations = fetch_today_dictations()
    for item in dictations:
        print(item)
