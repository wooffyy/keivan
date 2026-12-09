import asyncio
import re
import sys
import traceback
import reflex as rx
from keivan.app.agent import ask_once

def _run(q: str):
    loop = (
        asyncio.ProactorEventLoop()
        if sys.platform == "win32"
        else asyncio.new_event_loop()
    )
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
            db_tools = {
                "get_recent_inspections",
                "count_defects_by_type",
                "get_board_result",
            }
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
        rx.markdown(
            m["content"],
            color="#EDEDED",
            font_size="0.95rem",
            line_height="1.65",
        ),
        rx.cond(
            m["meta"] != "",
            rx.box(
                rx.text(
                    m["meta"],
                    size="1",
                    color="#7A7A7A",
                ),
                width="100%",
                margin_top="0.75rem",
                padding_top="0.5rem",
                border_top="1px solid #242424",
            ),
            rx.fragment(),
        ),
        background=rx.cond(is_user, "#1E1E1E", "transparent"),
        border=rx.cond(is_user, "1px solid #2A2A2A", "none"),
        padding=rx.cond(is_user, "0.65rem 1.1rem", "0.25rem 0"),
        border_radius=rx.cond(is_user, "18px", "0px"),
        width=rx.cond(is_user, "auto", "100%"),
        max_width=rx.cond(is_user, "72%", "100%"),
        align_self=rx.cond(is_user, "flex-end", "flex-start"),
    )

def header() -> rx.Component:
    return rx.hstack(
        rx.image(
            src="/logo.svg",
            height="64px",
            width="auto",
            border_radius="4px",
            object_fit="cover",
            alt="Logo Keivan",
        ),
        rx.text(
            "KEIVAN",
            font_weight="600",
            font_size="1rem",
            letter_spacing="0.14em",
            color="#F2F2F2",
        ),
        rx.text(
            "by KDM",
            font_weight="200",
            font_size="0.5rem",
            letter_spacing="0.14em",
            color="#F2F2F2",
        ),
        align="center",
        spacing="3",
        width="100%",
        padding="1rem 1.25rem",
        background="#111111",
        flex_shrink="0",
    )

def chat_area() -> rx.Component:
    return rx.cond(
        State.messages.length() == 0,
        rx.box(
            rx.text(
                "Tanyakan hasil inspeksi papan PCB atau prosedur SOP QC KDM.",
                color="#666666",
                size="3",
                text_align="center",
            ),
            display="flex",
            align_items="center",
            justify_content="center",
            flex="1",
            width="100%",
            height="100%",
            padding_x="1.5rem",
        ),
        rx.auto_scroll(
            rx.vstack(
                rx.foreach(State.messages, bubble),
                rx.cond(
                    State.processing,
                    rx.hstack(
                        rx.spinner(size="2", color="red"),
                        rx.text("Memeriksa data & SOP...", size="2", color="#888888"),
                        align="center",
                        spacing="2",
                        padding_y="0.5rem",
                        align_self="flex-start",
                    ),
                    rx.fragment(),
                ),
                spacing="4",
                width="100%",
                max_width="820px",
                margin_x="auto",
                padding="1.5rem",
            ),
            flex="1",
            width="100%",
        ),
    )

def input_bar() -> rx.Component:
    return rx.box(
        rx.form(
            rx.hstack(
                rx.input(
                    name="message",
                    placeholder="Tanya soal SOP atau data inspeksi...",
                    disabled=State.processing,
                    flex="1",
                    height="46px",
                    padding_x="1.25rem",
                    border_radius="9999px",
                    background="#181818",
                    border="1px solid #2E2E2E",
                    color="#F2F2F2",
                    _focus={
                        "border_color": "#555555",
                        "outline": "none",
                    },
                ),
                rx.button(
                    rx.cond(
                        State.processing,
                        rx.spinner(size="2"),
                        rx.icon("arrow_up", size=18),
                    ),
                    type="submit",
                    disabled=State.processing,
                    width="46px",
                    height="46px",
                    padding="0",
                    border_radius="9999px",
                    background="#E5E5E5",
                    color="#111111",
                    cursor="pointer",
                    _hover={"background": "#CD0000"},
                ),
                width="100%",
                max_width="820px",
                margin_x="auto",
                spacing="3",
                align="center",
            ),
            on_submit=State.send,
            reset_on_submit=True,
            width="100%",
        ),
        width="100%",
        padding="0.75rem 1.5rem 1.25rem 1.5rem",
        background="#111111",
        flex_shrink="0",
    )

def index() -> rx.Component:
    return rx.flex(
        header(),
        chat_area(),
        input_bar(),
        direction="column",
        height="100vh",
        width="100vw",
        overflow="hidden",
        background="#111111",
    )

app = rx.App(
    theme=rx.theme(
        appearance="dark",
        accent_color="red",
    )
)
app.add_page(index, title="KEIVAN - Asisten QC PCB PT KDM")