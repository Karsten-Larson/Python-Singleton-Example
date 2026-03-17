import reflex as rx

config = rx.Config(
    app_name="singleton_example",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)