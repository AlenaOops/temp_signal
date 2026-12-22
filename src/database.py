import sqlite3
import hashlib
from datetime import datetime


class Database:
    def __init__(self, path="measurements.db"):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self._init()

    def _init(self):
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS measurements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT,
                source TEXT,
                sample_rate INTEGER,
                payload_hash TEXT,
                value REAL
            )
            """
        )
        self.conn.commit()

    @staticmethod
    def hash_data(data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()

    def save(self, source, sample_rate, raw_bytes, value):
        cur = self.conn.execute(
            "INSERT INTO measurements(created_at, source, sample_rate, payload_hash, value) VALUES (?,?,?,?,?)",
            (
                datetime.utcnow().isoformat(),
                source,
                sample_rate,
                self.hash_data(raw_bytes),
                float(value),
            ),
        )
        self.conn.commit()
        return cur.lastrowid

    def all(self):
        return self.conn.execute("SELECT * FROM measurements").fetchall()
