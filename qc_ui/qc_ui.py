import asyncio
import re
import sys
import traceback
import reflex as rx
from keivan.app.agent import ask_once

def _run(q: str):
    loop = asyncio.ProactorEventLoop() if sys.platform == "win32" else asyncio.new_event_loop()
    try:
        return loop.run_until_complete(ask_once(q))
    finally:
        loop.close()


class State(rx.State):
    messages: list[dict[str, str]] = []
    processing: bool = False

    @rx.event(background=True)
    async def send(self, form_data: dict):
        q = (form_data.get("message") or "").strip()
        async with self:
            if not q or self.processing:
                return
            self.messages.append({"role": "user", "content": q, "meta": ""})
            self.processing = True
        try:
            text, used = await asyncio.to_thread(_run, q)
            norm = text.replace("\u2011", "-").replace("\u2010", "-")
            sop_srcs = sorted(set(re.findall(r"[\[\(]\s*(SOP-[A-Z]+-\d+)\s*\|", norm)))
            db_tools = {"get_recent_inspections", "count_defects_by_type", "get_board_result"}
            srcs = sop_srcs + (["inspeksi.sqlite"] if db_tools & set(used) else [])
            meta = f"Tool: {', '.join(used) or '-'} | Sumber: {', '.join(srcs) or '-'}"
        except Exception as e:
            traceback.print_exc()
            text, meta = f"Terjadi kesalahan: {e}", ""
        async with self:
            self.messages.append({"role": "assistant", "content": text, "meta": meta})
            self.processing = False


def bubble(m: dict) -> rx.Component:
    is_user = m["role"] == "user"
    return rx.box(
        rx.markdown(m["content"]),
        rx.cond(m["meta"] != "", rx.text(m["meta"], size="1", color_scheme="gray"), rx.fragment()),
        background=rx.cond(is_user, rx.color("accent", 4), rx.color("gray", 3)),
        padding="0.75em",
        border_radius="0.75em",
        max_width="85%",
        align_self=rx.cond(is_user, "flex-end", "flex-start"),
    )


def index() -> rx.Component:
    return rx.container(
        rx.heading("Asisten QC PCB KDM (demo)"),
        rx.text("Perusahaan dan dokumen SOP bersifat fiktif.", size="2", color_scheme="gray"),
        rx.vstack(rx.foreach(State.messages, bubble), spacing="3", width="100%", margin_y="1em"),
        rx.cond(State.processing, rx.hstack(rx.spinner(), rx.text("Memproses...")), rx.fragment()),
        rx.form(
            rx.hstack(
                rx.input(name="message", placeholder="Tanya soal SOP atau data inspeksi",
                         flex="1", disabled=State.processing),
                rx.button("Kirim", type="submit", loading=State.processing),
            ),
            on_submit=State.send,
            reset_on_submit=True,
        ),
        size="3",
    )

app = rx.App()
app.add_page(index)
