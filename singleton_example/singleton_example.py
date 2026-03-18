import reflex as rx
from .counter import ThreadSafeCounter


class State(rx.State):
    # This pulls the initial value from the Singleton
    count: int = ThreadSafeCounter().get_count()

    def handle_click(self):
        """Increments the Singleton and updates local state."""
        self.count = ThreadSafeCounter().increment_count()

    def refresh_count(self):
        """Periodic check to sync with the Singleton."""
        self.count = ThreadSafeCounter().get_count()

def index() -> rx.Component:
    return rx.center(
        # This invisible component triggers 'refresh_count' every 1 second
        rx.moment(interval=1000, on_change=State.refresh_count, display="none"),
        
        rx.vstack(
            rx.heading("Global Singleton Counter", size="9", color_scheme="orange"),
            rx.text(
                "Shared across all users and tabs",
                color_scheme="gray",
                size="4"
            ),
            rx.divider(),
            
            # Big centered counter
            rx.heading(
                State.count, 
                size="9", 
                font_size="150px", 
                padding_y="20px"
            ),
            
            rx.button(
                "INCREMENT GLOBAL STATE",
                on_click=State.handle_click,
                size="4",
                color_scheme="orange",
                width="100%",
                padding="30px",
                font_weight="bold"
            ),
            
            rx.text(
                "Open this in another tab to see the magic!",
                italic=True,
                margin_top="20px"
            ),
            
            spacing="5",
            align="center",
            background="var(--gray-2)",
            padding="50px",
            border_radius="20px",
            box_shadow="0 10px 30px rgba(0,0,0,0.1)",
        ),
        min_height="100vh",
    )

app = rx.App(
    theme=rx.theme(appearance="dark", accent_color="orange")
)
app.add_page(index)