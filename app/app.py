import reflex as rx
from app.components.inputs import inputs_section
from app.components.results import results_section
from app.components.schedule_table import amortization_table


def index() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name="fixed inset-0 -z-10 bg-[radial-gradient(45%_40%_at_50%_60%,rgba(124,58,237,0.13),rgba(255,255,255,0))]"
        ),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.icon("calculator", class_name="w-8 h-8 text-violet-600 mb-4"),
                    rx.el.h1(
                        "EMI Calculator",
                        class_name="text-4xl md:text-5xl font-bold tracking-tight text-gray-900 mb-4",
                    ),
                    rx.el.p(
                        "Plan your loan payments with our advanced amortization scheduler.",
                        class_name="text-lg text-gray-600 max-w-2xl mx-auto",
                    ),
                    class_name="text-center py-12",
                ),
                class_name="w-full max-w-4xl mx-auto px-4 sm:px-6 lg:px-8",
            ),
            rx.el.div(
                inputs_section(),
                results_section(),
                amortization_table(),
                class_name="px-4 sm:px-6 lg:px-8 pb-24",
            ),
            class_name="w-full min-h-screen",
        ),
        class_name="font-['Inter'] bg-white min-h-screen text-gray-900 antialiased",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")