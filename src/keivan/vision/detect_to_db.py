import os
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import random
import sqlite3
import cv2
import random
import sqlite3
import cv2
import shutil
from collections import Counter
from datetime import datetime
from pathlib import Path
from huggingface_hub import snapshot_download
from ultralytics import YOLO

ROOT_DIR = Path(__file__).resolve().parents[3]
DB_PATH = ROOT_DIR / "inspeksi.sqlite"
SCHEMA_PATH = ROOT_DIR / "src" / "keivan" / "db" / "schema.sql"
WEIGHTS_PATH = ROOT_DIR / "models" / "best.pt"
RAW_IMG_DIR = ROOT_DIR / "uploaded_files" / "raw"
ANN_IMG_DIR = ROOT_DIR / "uploaded_files" / "annotated"

KELAS = {"missing_hole", "mouse_bite", "open_circuit", "short", "spur", "spurious_copper"}
LINI = ["Lini Etching", "Lini Pengeboran"]

_MODEL: YOLO | None = None 

def _get_model() -> YOLO:
    global _MODEL
    if _MODEL is None:
        if not WEIGHTS_PATH.exists():
                raise FileNotFoundError(f"Weight not found in {WEIGHTS_PATH}")
        _MODEL = YOLO(str(WEIGHTS_PATH))
    return _MODEL

def _ensure_schema(con: sqlite3.Connection) -> None:
     con.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
     cols = {r[1] for r in con.execute("PRAGMA table_info(inspeksi)").fetchall()}
     if "image_file" not in cols:
          con.execute("ALTER TABLE inspeksi ADD COLUMN image_file TEXT NOT NULL DEFAULT ''")

def inspect_uploaded_files(items: list[tuple[str, bytes]], public_upload_dir: Path) -> list[dict[str, str]]:
    RAW_IMG_DIR.mkdir(parents=True, exist_ok=True)
    ANN_IMG_DIR.mkdir(parents=True, exist_ok=True)
    public_upload_dir.mkdir(parents=True, exist_ok=True)

    model = _get_model()
    con = sqlite3.connect(DB_PATH)
    _ensure_schema(con)

    start = con.execute(
        "SELECT COALESCE(MAX(CAST(SUBSTR(board_id, 3) AS INTEGER)), 0) FROM inspeksi"
    ).fetchone()[0]

    results: list[dict[str, str]] = []
    for i, (original_name, raw_bytes) in enumerate(items, 1):
        now = datetime.now()
        board_id = f"B-{start + i:06d}"
        lot_id = f"LOT-{now:%y%m%d}-{(i % 4) + 1:02d}"
        lini = random.choice(LINI)

        ext = Path(original_name).suffix.lower() or ".jpg"
        raw_path = RAW_IMG_DIR / f"{board_id}_{Path(original_name).stem}{ext}"
        raw_path.write_bytes(raw_bytes)

        res = model.predict(str(raw_path), imgsz=1024, conf=0.25, iou=0.7, verbose=False)[0]
        dets = [
            (model.names[int(b.cls)], float(b.conf), *b.xyxy[0].tolist())
            for b in res.boxes
            if model.names[int(b.cls)] in KELAS
        ]

        image_file = f"{board_id}.jpg"
        ann_path = ANN_IMG_DIR / image_file
        cv2.imwrite(str(ann_path), res.plot())
        shutil.copy2(ann_path, public_upload_dir / image_file)

        con.execute(
            "INSERT INTO inspeksi (board_id, lot_id, lini, waktu, jumlah_cacat, image_file) "
            "VALUES (?,?,?,?,?,?)",
            (board_id, lot_id, lini, now.isoformat(timespec="seconds"), len(dets), image_file),
        )
        con.executemany(
            "INSERT INTO cacat (board_id, kelas, confidence, x1, y1, x2, y2) VALUES (?,?,?,?,?,?,?)",
            [
                (board_id, k, round(c, 2), round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1))
                for k, c, x1, y1, x2, y2 in dets
            ],
        )

        counts = Counter(d[0] for d in dets)
        summary = (
            ", ".join(f"{k} ({v})" for k, v in counts.items())
            if counts
            else "Tidak ada cacat terdeteksi"
        )
        results.append(
            {
                "board_id": board_id,
                "lot_id": lot_id,
                "lini": lini,
                "filename": original_name,
                "image_file": image_file,
                "count": str(len(dets)),
                "summary": summary,
            }
        )

    con.commit()
    con.close()
    return results

if __name__ == "__main__":
    import json
    import sys

    if len(sys.argv) >= 3 and sys.argv[1] == "--batch":
        payload = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        items = [(Path(p).name, Path(p).read_bytes()) for p in payload["files"]]
        out = inspect_uploaded_files(items, Path(payload["upload_dir"]))
        print("__JSON_RESULT__" + json.dumps(out))