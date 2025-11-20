import reflex as rx
from app.states.emi_state import EmiState, AmortizationEntry


def table_header(text: str, align: str = "left") -> rx.Component:
    return rx.el.th(
        text,
        class_name=f"px-6 py-4 text-{align} text-xs font-semibold text-gray-500 uppercase tracking-wider",
    )


def table_cell(text: str, align: str = "left", is_bold: bool = False) -> rx.Component:
    return rx.el.td(
        text,
        class_name=f"px-6 py-4 whitespace-nowrap text-sm text-gray-700 text-{align} {rx.cond(is_bold, 'font-medium', '')}",
    )


def row(entry: AmortizationEntry, index: int) -> rx.Component:
    return rx.el.tr(
        table_cell(entry["month"].to_string(), "center"),
        table_cell(f"${entry['emi']}", "right", is_bold=True),
        table_cell(f"${entry['principal_paid']}", "right"),
        table_cell(f"${entry['interest_paid']}", "right"),
        table_cell(f"${entry['balance']}", "right"),
        class_name=rx.cond(
            index % 2 == 0,
            "bg-white hover:bg-gray-50 transition-colors",
            "bg-gray-50/50 hover:bg-gray-50 transition-colors",
        ),
    )


def amortization_table() -> rx.Component:
    return rx.cond(
        EmiState.is_calculated,
        rx.el.div(
            rx.el.h2(
                "Amortization Schedule",
                class_name="text-lg font-semibold text-gray-900 mb-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                table_header("Month", "center"),
                                table_header("EMI", "right"),
                                table_header("Principal", "right"),
                                table_header("Interest", "right"),
                                table_header("Balance", "right"),
                                class_name="bg-gray-50 border-b border-gray-200",
                            )
                        ),
                        rx.el.tbody(
                            rx.foreach(
                                EmiState.schedule,
                                lambda entry, index: row(entry, index),
                            ),
                            class_name="divide-y divide-gray-200 bg-white",
                        ),
                        class_name="min-w-full",
                    ),
                    class_name="overflow-x-auto",
                ),
                class_name="border border-gray-200 rounded-xl overflow-hidden shadow-sm",
            ),
            class_name="w-full max-w-4xl mx-auto mt-8 mb-12 animate-fade-in",
        ),
        rx.el.div(),
    )