import sqlite3
from pathlib import Path

DB_PATH = Path('lan_tournament_custom.db')

def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS matches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        team1 TEXT NOT NULL,
        team2 TEXT NOT NULL,
        game TEXT,
        ip TEXT,
        points1 REAL,
        points2 REAL,
        completed INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    conn.commit()
    conn.close()



def add_match(game, ip, team1, team2, points1, points2):
    conn = get_conn()
    conn.execute(
        "INSERT INTO matches (game, ip, team1, team2, points1, points2) VALUES (?, ?, ?, ?, ?, ?)",
        (game, ip, team1, team2, points1, points2)
    )
    conn.commit()
    conn.close()

def get_standings():
    conn = get_conn()
    df = conn.execute("""
        SELECT team, SUM(points) as total_points FROM (
            SELECT team1 AS team, points1 AS points FROM matches WHERE completed=1
            UNION ALL
            SELECT team2 AS team, points2 AS points FROM matches WHERE completed=1
        )
        GROUP BY team
        ORDER BY total_points DESC
    """).fetchall()
    conn.close()
    return df


def get_history(limit: int = 1000):
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM matches WHERE completed=1 ORDER BY created_at DESC LIMIT ?",
        (limit,)
    ).fetchall()
    conn.close()
    return rows


def delete_by_rowid(rowid):
    conn = get_conn()
    conn.execute("DELETE FROM standings WHERE rowid = ?", (rowid,))
    conn.commit()
    conn.close()

def delete_match(match_id: int):
    conn = get_conn()
    conn.execute("DELETE FROM matches WHERE id = ?", (match_id,))
    conn.commit()
    conn.close()

def add_ongoing_match(game, ip, team1, team2):
    conn = get_conn()
    conn.execute(
        "INSERT INTO matches (game, ip, team1, team2, completed) VALUES (?, ?, ?, ?, 0)",
        (game, ip, team1, team2)
    )
    conn.commit()
    conn.close()

def submit_match_result(match_id, points1, points2):
    conn = get_conn()
    conn.execute(
        "UPDATE matches SET points1=?, points2=?, completed=1 WHERE id=?",
        (points1, points2, match_id)
    )
    conn.commit()
    conn.close()

def get_ongoing_matches():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM matches WHERE completed=0 ORDER BY created_at").fetchall()
    conn.close()
    return rows
