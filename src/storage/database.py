import sqlite3
from pathlib import Path


class Database:
    """SQLite-хранилище. Методы: add, get_all, get_by_id, update, delete."""

    def __init__(self, db_path="data/warehouse.db"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        cur = self.conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS materials (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                quantity REAL NOT NULL DEFAULT 0,
                unit TEXT NOT NULL,
                price REAL NOT NULL DEFAULT 0,
                min_quantity REAL NOT NULL DEFAULT 0
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS movements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                material_id INTEGER NOT NULL,
                kind TEXT NOT NULL CHECK(kind IN ('in','out')),
                amount REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(material_id) REFERENCES materials(id) ON DELETE CASCADE
            )
        """)
        self.conn.commit()
      
    def add(self, name, category, quantity, unit, price, min_quantity):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO materials (name, category, quantity, unit, price, min_quantity) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (name, category, quantity, unit, price, min_quantity),
        )
        self.conn.commit()
        return cur.lastrowid

    def get_all(self):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM materials ORDER BY id")
        return [dict(row) for row in cur.fetchall()]

    def get_by_id(self, material_id):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM materials WHERE id = ?", (material_id,))
        row = cur.fetchone()
        return dict(row) if row else None

    def update(self, material_id, name, category, quantity, unit, price, min_quantity):
        cur = self.conn.cursor()
        cur.execute(
            "UPDATE materials SET name=?, category=?, quantity=?, unit=?, price=?, min_quantity=? "
            "WHERE id=?",
            (name, category, quantity, unit, price, min_quantity, material_id),
        )
        self.conn.commit()
        return cur.rowcount > 0

    def delete(self, material_id):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM materials WHERE id=?", (material_id,))
        self.conn.commit()
        return cur.rowcount > 0

    def add_movement(self, material_id, kind, amount):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO movements (material_id, kind, amount) VALUES (?, ?, ?)",
            (material_id, kind, amount),
        )
        self.conn.commit()
        return cur.lastrowid

    def get_movements(self):
        cur = self.conn.cursor()
        cur.execute("""
            SELECT m.id, m.material_id, mat.name AS material_name, m.kind, m.amount, m.created_at
            FROM movements m JOIN materials mat ON mat.id = m.material_id
            ORDER BY m.id DESC
        """)
        return [dict(row) for row in cur.fetchall()]

    def close(self):
        self.conn.close()

    def seed_if_empty(self):
        if self.get_all():
            return
        sample = [
            ("Семена пшеницы", "Семена", 500, "кг", 45.0, 100),
            ("Семена кукурузы", "Семена", 300, "кг", 60.0, 80),
            ("Аммиачная селитра", "Удобрения", 200, "кг", 30.0, 50),
            ("Суперфосфат", "Удобрения", 40, "кг", 55.0, 50),
            ("Гербицид", "Средства защиты", 15, "л", 400.0, 10),
            ("Инсектицид", "Средства защиты", 5, "л", 600.0, 8),
            ("Лопата", "Инвентарь", 20, "шт", 300.0, 5),
            ("Грабли", "Инвентарь", 3, "шт", 250.0, 5),
            ("Дизельное топливо", "Топливо", 1000, "л", 65.0, 200),
            ("Бензин АИ-92", "Топливо", 150, "л", 58.0, 100),
        ]
        for s in sample:
            self.add(*s)
