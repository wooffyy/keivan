import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
DB_PATH = ROOT_DIR / "inspeksi.sqlite"
SCHEMA = Path(__file__).with_name("schema.sql")
KELAS = ["missing_hole", "mouse_bite", "open_circuit",
         "short", "spur", "spurious_copper"]
LINI = ["Lini Etching", "Lini Pengeboran"]

def seed(n_boards: int = 60):
    random.seed(42)
    DB_PATH.unlink(missing_ok=True)
    connect = sqlite3.connect(DB_PATH)
    connect.executescript(SCHEMA.read_text(encoding="utf-8"))
    now = datetime.now()

    for i in range (1, n_boards + 1):
        time = now - timedelta(minutes=random.randint(0, 3 * 24 * 60))
        lot = f"LOT-{time:%y%m%d}-{(i % 4) + 1:02d}"
        board = f"B-{i:06d}"
        n = random.choice([0, 0, 1,1, 2, 3])
        connect.execute("INSERT INTO inspeksi VALUES (?,?,?,?,?)",
                    (board, lot, random.choice(LINI), time.isoformat(timespec="seconds"), n))

        for _ in range(n):
            x, y = random.randint(0, 500), random.randint(0, 500)
            connect.execute("INSERT INTO cacat (board_id,kelas,confidence,x1,y1,x2,y2) VALUES (?,?,?,?,?,?,?)",
                (board, random.choice(KELAS), round(random.uniform(0.4, 0.95), 2),
                 x, y, x + 20, y + 20))

    connect.commit()
    print("inspeksi:", connect.execute("SELECT COUNT(*) FROM inspeksi").fetchone()[0],
          "| cacat:", connect.execute("SELECT COUNT(*) FROM cacat").fetchone()[0])
    connect.close()

if __name__ == "__main__":
    seed()
