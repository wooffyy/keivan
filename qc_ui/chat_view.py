import reflex as rx
from qc_ui.state import State

def _bubble(m: dict) -> rx.Component:
    is_user = m["role"] == "user"
    return rx.box(
        rx.markdown(
            m["content"],
            color="#EDEDED",
            font_size="0.95rem",
            line_height="1.65",
        ),
        rx.cond(
            m["image_file"] != "",
            rx.image(
                src=rx.get_upload_url(m["image_file"]),
                max_height="340px",
                width="auto",
                border_radius="12px",
                border="1px solid #2A2A2A",
                margin_top="0.85rem",
                alt="Hasil Deteksi PCB",
            ),
            rx.fragment(),
        ),
        rx.cond(
            m["meta"] != "",
            rx.box(
                rx.text(m["meta"], size="1", color="#7A7A7A"),
                width="100%",
                margin_top="0.75rem",
                padding_top="0.5rem",
                border_top="1px solid #242424",
            ),
            rx.fragment(),
        ),
        background=rx.cond(is_user, "#1E1E1E", "transparent"),
        border=rx.cond(is_user, "1px solid #2A2A2A", "none"),
        padding=rx.cond(is_user, "0.1rem 1.1rem", "0.25rem 0"),
        border_radius=rx.cond(is_user, "18px", "0px"),
        width=rx.cond(is_user, "auto", "100%"),
        max_width=rx.cond(is_user, "72%", "100%"),
        align_self=rx.cond(is_user, "flex-end", "flex-start"),
    )

def _input_bar() -> rx.Component:
    return rx.box(
        rx.form(
            rx.hstack(
                rx.input(
                    name="message",
                    value=State.draft_prompt,
                    on_change=State.set_draft_prompt,
                    placeholder="Tanya soal SOP atau data inspeksi...",
                    disabled=State.processing,
                    size="3",  
                    radius="full",
                    flex="1",
                    background="#181818",
                    border="1px solid #2E2E2E",
                    color="#F2F2F2",
                    style={
                        "height": "48px",
                        "min_height": "12px",
                        "--text-field-height": "64px",  # Override variabel CSS bawaan Radix
                    },
                    **{
                        "& input": {
                            "padding_left": "1.15rem",
                            "padding_right": "1.15rem",
                        }
                    },
                    _focus={"border_color": "#555555", "outline": "none"},
                ),
                rx.button(
                    rx.cond(
                        State.processing,
                        rx.spinner(size="2"),
                        rx.icon("arrow_up", size=18),
                    ),
                    type="submit",
                    disabled=State.processing,
                    radius="full",
                    width="26px",
                    height="46px",
                    padding="0",
                    cursor="pointer",
                ),
                width="100%",
                max_width="820px",
                margin_x="auto",
                spacing="3",
                align="center",
            ),
            on_submit=State.send,
            width="100%",
        ),
        width="100%",
        padding="0.25rem 1.5rem 1.25rem 1.5rem",
        background="#111111",
        flex_shrink="0",
    )

def chat_view() -> rx.Component:
    return rx.flex(
        rx.cond(
            State.messages.length() == 0,
            rx.flex(
                rx.text(
                    "Tanyakan hasil inspeksi papan PCB atau prosedur SOP QC KDM.",
                    color="#666666",
                    size="3",
                    text_align="center",
                ),
                align="center",
                justify="center",
                flex="1",
                width="100%",
                padding_x="1.5rem",
            ),
            rx.auto_scroll(
                rx.vstack(
                    rx.foreach(State.messages, _bubble),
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
        ),
        _input_bar(),
        direction="column",
        align="stretch",
        flex="1",
        height="100%",
        overflow="hidden",
    )