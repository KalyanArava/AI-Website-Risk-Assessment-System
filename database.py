import sqlite3

DB_NAME = "scan_history.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            final_risk INTEGER,
            status TEXT,
            confidence INTEGER,
            scan_time TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_scan(url, final_risk, status, confidence, scan_time):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO scans (url, final_risk, status, confidence, scan_time)
        VALUES (?, ?, ?, ?, ?)
    """, (url, final_risk, status, confidence, scan_time))

    conn.commit()
    conn.close()


def get_all_scans():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        SELECT url, final_risk, status, confidence, scan_time
        FROM scans
        ORDER BY id DESC
    """)

    rows = cur.fetchall()
    conn.close()

    return rows
