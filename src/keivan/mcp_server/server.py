import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from mcp.server.mcpserver import MCPServer

ROOT_DIR = Path(__file__).resolve().parents[3]
DB_URI = (ROOT_DIR / "inspeksi.sqlite").as_uri() + "?mode=ro"

mcp = MCPServer("inspeksi-pcb")

def _query(sql: str, params: tuple = ()):
    connect = sqlite3.connect(DB_URI, uri=True)
    connect.row_factory = sqlite3.Row
    try:
        return [dict(r) for  r in connect.execute(sql, params). fetchall()]
    finally:
        connect.close()

@mcp.tool()
def get_recent_information(limit: int=5) -> dict:
    rows = _query("SELECT * FROM inspeksi ORDER BY waktu DESC LIMIT ?", (max(1, min(limit, 20))))
    return {'data': rows} if rows else {'message': 'Belum ada data inspeksi'}

@mcp.tool()
def count_defects_by_type(day: int=1) -> dict:
    batas = (datetime.now() - timedelta(days=max(1, day))).isoformat(timespec="seconds")
    rows = _query("""
        SELECT c.kelas, COUNT(*) AS jumlah_temuan, COUNT(DISTINCT c.board_id) AS jumlah_papan
        FROM cacat c
        JOIN inspeksi i USING(board_id)
        WHERE i.waktu >= ?
        GROUP BY c.kelas ORDER BY jumlah_temuan DESC
        """, (batas,)
    )

    return {'periode_hari': day, 'data': rows} if rows else {'message': f"Tidak ada cacat terdeteksi dalam {day} hari terakhir."}

@mcp.tool()
def get_board_result(board_id: str) -> dict:
    board = _query("SELECT * FROM inspeksi WHERE board_id = ?", (board_id.strip().upper(), ))
    if not board:
        return {'message': f"Papan {board_id} tidak ditemukan di data inspeksi"}

    cacat = _query("SELECT kelas, confidence, x1, y1, x2, y2 FROM cacat WHERE board_id = ?", (board[0]["board_id"], ))

    return {'inspeksi': board[0], 'cacat': cacat}

if __name__ == "__main__":
    mcp.run()   


