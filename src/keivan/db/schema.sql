CREATE TABLE IF NOT EXISTS inspeksi (
    board_id     TEXT PRIMARY KEY,           -- B-000123
    lot_id       TEXT NOT NULL,              -- LOT-YYMMDD-NN
    lini         TEXT NOT NULL,
    waktu        TEXT NOT NULL,              -- ISO 8601
    jumlah_cacat INTEGER NOT NULL DEFAULT 0,
    image_file   TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS cacat (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    board_id   TEXT NOT NULL REFERENCES inspeksi(board_id),
    kelas      TEXT NOT NULL CHECK (kelas IN
               ('missing_hole','mouse_bite','open_circuit',
                'short','spur','spurious_copper')),
    confidence REAL NOT NULL,
    x1 REAL, y1 REAL, x2 REAL, y2 REAL
);

CREATE INDEX IF NOT EXISTS idx_inspeksi_waktu ON inspeksi(waktu);
CREATE INDEX IF NOT EXISTS idx_cacat_board ON cacat(board_id);