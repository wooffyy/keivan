import asyncio
import re
import sys
import traceback
import json
import tempfile
from pathlib import Path
import reflex as rx
from keivan.app.agent import ask_once
from keivan.vision.detect_to_db import inspect_uploaded_files

def _run_chat(q: str, history: list[dict]):
    loop = (
        asyncio.ProactorEventLoop()
        if sys.platform == "win32"
        else asyncio.new_event_loop()
    )
    try:
        return loop.run_until_complete(ask_once(q, history=history))
    finally:
        loop.close()

class State(rx.State):
    active_tab: str = "chat"
    messages: list[dict[str, str]] = []
    draft_prompt: str = ""
    processing: bool = False

    aoi_processing: bool = False
    aoi_error: str = ""
    aoi_results: list[dict[str, str]] = []
    slide_idx: int = 0

    @rx.event
    def set_tab(self, tab: str):
        self.active_tab = tab

    @rx.event
    def set_draft_prompt(self, value: str):
        self.draft_prompt = value

    @rx.event
    def prev_slide(self):
        if self.aoi_results:
            self.slide_idx = (self.slide_idx - 1) % len(self.aoi_results)

    @rx.event
    def next_slide(self):
        if self.aoi_results:
            self.slide_idx = (self.slide_idx + 1) % len(self.aoi_results)

    @rx.event
    def ask_current_in_chat(self):
        if not self.aoi_results:
            return
        cur = self.aoi_results[self.slide_idx]
        self.draft_prompt = (
            f"Bagaimana hasil inspeksi papan {cur['board_id']}, "
            f"dan apa tindakannya menurut SOP?"
        )
        self.active_tab = "chat"

    @rx.var
    def slide_counter(self) -> str:
        if not self.aoi_results:
            return ""
        return f"{self.slide_idx + 1}/{len(self.aoi_results)}"

    @rx.var
    def current_slide(self) -> dict[str, str]:
        if self.aoi_results and 0 <= self.slide_idx < len(self.aoi_results):
            return self.aoi_results[self.slide_idx]
        return {
            "board_id": "",
            "lot_id": "",
            "lini": "",
            "filename": "",
            "image_file": "",
            "count": "0",
            "summary": "",
        }

    @rx.event
    async def handle_aoi_upload(self, files: list[rx.UploadFile]):
        if not files or self.aoi_processing:
            return
        self.aoi_processing = True
        self.aoi_error = ""
        yield

        try:
            raw_items: list[tuple[str, bytes]] = []
            for f in files:
                data = await f.read()
                fname = getattr(f, "filename", None) or getattr(f, "name", None) or "pcb.jpg"
                if data:
                    raw_items.append((fname, data))

            if not raw_items:
                self.aoi_error = "File gambar kosong atau gagal dibaca oleh browser."
                return

            upload_dir = Path(rx.get_upload_dir())
            detected = await asyncio.to_thread(
                inspect_uploaded_files, raw_items, upload_dir
            )
            self.aoi_results = detected
            self.slide_idx = 0
        except Exception as e:
            traceback.print_exc()
            self.aoi_error = f"Gagal memproses inspeksi: {e}"
        finally:
            self.aoi_processing = False

    @rx.event(background=True)
    async def send(self, form_data: dict):
        q = self.draft_prompt.strip()
        async with self:
            if not q or self.processing:
                return
            history = list(self.messages)
            self.messages.append(
                {"role": "user", "content": q, "meta": "", "image_file": ""}
            )
            self.draft_prompt = ""
            self.processing = True
        try:
            text, used, images = await asyncio.to_thread(_run_chat, q, history)
            norm = text.replace("\u2011", "-").replace("\u2010", "-")
            sop_srcs = sorted(set(re.findall(r"[\[\(]\s*(SOP-[A-Z]+-\d+)\s*\|", norm)))
            db_tools = {
                "get_recent_inspections",
                "count_defects_by_type",
                "get_board_result",
            }
            srcs = sop_srcs + (["inspeksi.sqlite"] if db_tools & set(used) else [])
            meta = f"Tool: {', '.join(used) or '-'} | Sumber: {', '.join(srcs) or '-'}"
            img_file = images[0] if images else ""
        except Exception as e:
            traceback.print_exc()
            text, meta, img_file = f"Terjadi kesalahan: {e}", "", ""
        async with self:
            self.messages.append(
                {
                    "role": "assistant",
                    "content": text,
                    "meta": meta,
                    "image_file": img_file,
                }
            )
            self.processing = False