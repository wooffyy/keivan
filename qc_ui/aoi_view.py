import reflex as rx
from qc_ui.state import State

def _loading_view() -> rx.Component:
    return rx.vstack(
        rx.spinner(size="3", color="red"),
        rx.text(
            "Mendeteksi cacat PCB...",
            size="3",
            color="#CCCCCC",
        ),
        rx.text(
            "Menyimpan gambar hasil & mencatat hasil deteksi",
            size="1",
            color="#777777",
        ),
        align="center",
        spacing="3",
    )

def _upload_view() -> rx.Component:
    return rx.vstack(
        rx.cond(
            State.aoi_error != "",
            rx.callout(
                State.aoi_error,
                icon="triangle_alert",
                color_scheme="red",
                width="560px",
                max_width="82vw",
            ),
            rx.fragment(),
        ),
        rx.upload(
            rx.flex(
                rx.vstack(
                    rx.icon("scan-search", size=32, color="#888888"),
                    rx.text(
                        "Mulai Inspeksi",
                        size="5",
                        font_weight="500",
                        color="#F2F2F2",
                    ),
                    rx.text(
                        "Klik atau seret foto PCB ke sini (mendukung banyak foto sekaligus)",
                        size="2",
                        color="#777777",
                        text_align="center",
                    ),
                    align="center",
                    spacing="3",
                ),
                align="center",
                justify="center",
                width="560px",
                max_width="82vw",
                height="300px",
                padding="2rem",
                border="1px solid #2E2E2E",
                border_radius="20px",
                background="#151515",
                cursor="pointer",
                _hover={"border_color": "#555555", "background": "#191919"},
            ),
            id="aoi_upload",
            multiple=True,
            accept={"image/*": [".jpg", ".jpeg", ".png"]},
            on_drop=State.handle_aoi_upload(rx.upload_files(upload_id="aoi_upload")),
            border="none",
            padding="0",
        ),
        spacing="3",
        align="center",
    )

def _carousel_view() -> rx.Component:
    return rx.vstack(
        rx.box(
            rx.image(
                src=rx.get_upload_url(State.current_slide["image_file"]),
                width="100%",
                max_height="62vh",
                object_fit="contain",
                border_radius="16px",
                background="#0D0D0D",
                alt="Foto Hasil Deteksi",
            ),
            rx.cond(
                State.aoi_results.length() > 1,
                rx.button(
                    rx.icon("arrow-left", size=16),
                    on_click=State.prev_slide,
                    radius="full",
                    variant="soft",
                    color_scheme="gray",
                    position="absolute",
                    left="14px",
                    top="50%",
                    transform="translateY(-50%)",
                    cursor="pointer",
                ),
                rx.fragment(),
            ),
            rx.cond(
                State.aoi_results.length() > 1,
                rx.button(
                    rx.icon("arrow-right", size=16),
                    on_click=State.next_slide,
                    radius="full",
                    variant="soft",
                    color_scheme="gray",
                    position="absolute",
                    right="14px",
                    top="50%",
                    transform="translateY(-50%)",
                    cursor="pointer",
                ),
                rx.fragment(),
            ),
            position="relative",
            width="720px",
            max_width="86vw",
            border="1px solid #2E2E2E",
            border_radius="16px",
            overflow="hidden",
            background="#0D0D0D",
        ),
        rx.hstack(
            rx.hstack(
                rx.button(
                    "Tanya di Chat",
                    on_click=State.ask_current_in_chat,
                    variant="outline",
                    color_scheme="gray",
                    radius="medium",
                    cursor="pointer",
                ),
                rx.upload(
                    rx.button(
                        "Inspeksi Baru",
                        variant="ghost",
                        color_scheme="gray",
                        cursor="pointer",
                    ),
                    id="aoi_reupload",
                    multiple=True,
                    accept={"image/*": [".jpg", ".jpeg", ".png"]},
                    on_drop=State.handle_aoi_upload(
                        rx.upload_files(upload_id="aoi_reupload")
                    ),
                    border="none",
                    padding="0",
                ),
                spacing="3",
                align="center",
                flex_shrink="0",
            ),
            rx.text(
                State.current_slide["board_id"],
                " • ",
                State.current_slide["summary"],
                size="2",
                color="#AAAAAA",
                truncate=True,
            ),
            rx.text(
                State.slide_counter,
                size="2",
                font_weight="600",
                color="#F2F2F2",
                flex_shrink="0",
            ),
            justify="between",
            align="center",
            width="720px",
            max_width="86vw",
            gap="1rem",
        ),
        spacing="3",
        align="center",
    )

def aoi_view() -> rx.Component:
    return rx.flex(
        rx.cond(
            State.aoi_processing,
            _loading_view(),
            rx.cond(
                State.aoi_results.length() == 0,
                _upload_view(),
                _carousel_view(),
            ),
        ),
        align="center",
        justify="center",
        flex="1",
        height="100%",
        padding="1.5rem",
    )