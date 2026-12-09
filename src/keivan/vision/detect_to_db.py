import random
import sqlite3
from datetime import datetime
from pathlib import Path
from huggingface_hub import snapshot_download
from ultralytics import YOLO

ROOT_DIR = Path(__file__).resolve().parents[3]
DB_PATH = ROOT_DIR / "inspeksi.sqlite"
SCHEMA_PATH = ROOT_DIR / "src" / "keivan" / "db" / "schema.sql"
WEIGHTS_PATH = ROOT_DIR / "models" / "best.pt"

KELAS = {"missing_hole", "mouse_bite", "open_circuit", "short", "spur", "spurious_copper"}
LINI = ["Lini Etching", "Lini Pengeboran"]

def get_val_images() -> list[Path]:
    ds_dir = Path(
        snapshot_download(
            repo_id="KeenForgeAI/PKU-Market-PCB-corrected",
            repo_type="dataset",
            allow_patterns=[
                "ImageSets/val_board.txt",
                "images/10_*",
                "images/11_*",
                "images/12_*",
            ],
        )
    )

    val_names = (ds_dir / "ImageSets" / "val_board.txt").read_text(encoding="utf-8").split()
    return [ds_dir / "images" / name for name in val_names if (ds_dir / "images" / name).exists()]

def main(n: int = 15):
    if not WEIGHTS_PATH.exists():
        raise FileNotFoundError(f"Weight not found in {WEIGHTS_PATH}")

    model = YOLO(str(WEIGHTS_PATH))
    imgs = get_val_images()
    random.seed(42)
    sample = random.sample(imgs, min(n, len(imgs)))

    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    start = con.execute(
        "SELECT COALESCE (MAX(CAST(SUBSTR(board_id, 3) AS INTEGER)), 0) FROM inspeksi"
    ).fetchone()[0]

    total_cacat = 0
    for i, img in enumerate(sample, 1):
        res = model.predict(str(img), imgsz=1024, conf=0.25, iou=0.7, verbose=False)[0]
        now = datetime.now()
        board_id = f"B-{start + i:06d}"
        lot_id = f"LOT-{now:%y%m%d}-{(i % 4) + i:02d}"
        dets = [
            (model.names[int(b.cls)], float(b.conf), *b.xyxy[0].tolist()) 
            for b in res.boxes
            if model.names[int(b.cls)] in KELAS
        ]

        con.execute(
            "INSERT INTO inspeksi (board_id, lot_id, lini, waktu, jumlah_cacat) VALUES (?,?,?,?,?)",
            (board_id, lot_id, random.choice(LINI), now.isoformat(timespec="seconds"), len(dets)),
        )

        con.executemany(
            "INSERT INTO cacat (board_id, kelas, confidence, x1, y1, x2, y2) VALUES (?,?,?,?,?,?,?)",
            [
                (board_id, k, round(c,2), round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1))
                for k, c, x1, y1, x2, y2 in dets
            ],
        )

        total_cacat += len(dets)
        print(f"{board_id} ({img.name}): {len(dets)} cacat -> {[d[0] for d in dets]}")

    con.commit()
    con.close()
    print(f"\n[Inspeksi Selesai] {len(sample)} papan diinspeksi, {total_cacat} cacat masuk ke {DB_PATH.name}.")

if __name__ == "__main__":
    main()