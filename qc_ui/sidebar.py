import reflex as rx
from qc_ui.state import State

def _nav_item(label: str, icon_name: str, tab_key: str) -> rx.Component:
    active = State.active_tab == tab_key
    return rx.hstack(
        rx.icon(
            icon_name,
            size=16,
            color=rx.cond(active, "#E5484D", "#777777"),
        ),
        rx.text(
            label,
            size="2",
            font_weight=rx.cond(active, "600", "400"),
            color=rx.cond(active, "#F2F2F2", "#888888"),
        ),
        on_click=State.set_tab(tab_key),
        align="center",
        spacing="3",
        padding="0.5rem 0.75rem",
        border_radius="10px",
        background=rx.cond(active, "#1B1B1B", "transparent"),
        cursor="pointer",
        _hover={"background": "#181818"},
    )

def left_rail() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.image(
                src="/logo.svg",
                height="96px",
                width="auto",
                border_radius="6px",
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
            margin_bottom="1.25rem",
        ),
        _nav_item("Chat", "diamond", "chat"),
        _nav_item("Inspeksi AOI", "circle-dot", "aoi"),
        align="stretch",
        spacing="1",
        width="250px",
        padding="1.25rem 1rem",
        flex_shrink="0",
    )