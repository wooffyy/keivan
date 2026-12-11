import reflex as rx
from qc_ui.state import State
from qc_ui.sidebar import left_rail
from qc_ui.chat_view import chat_view
from qc_ui.aoi_view import aoi_view

def index() -> rx.Component:
    return rx.flex(
        left_rail(),
        rx.cond(State.active_tab == "chat", chat_view(), aoi_view()),
        direction="row",
        align="stretch",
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
app.add_page(index, title="KEIVAN - Asisten QC PCB")