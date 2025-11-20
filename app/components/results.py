import reflex as rx
from app.states.emi_state import EmiState


def result_card(
    title: str, value: str, icon: str, color_class: str, bg_class: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name=f"w-6 h-6 {color_class}"),
                class_name=f"p-3 rounded-lg {bg_class} w-fit",
            ),
            rx.el.div(
                rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
                rx.el.p(
                    rx.el.span(
                        "$", class_name="text-lg text-gray-400 mr-1 font-normal"
                    ),
                    value,
                    class_name="text-2xl font-bold text-gray-900",
                ),
                class_name="mt-4",
            ),
            class_name="flex flex-col items-start h-full justify-between",
        ),
        class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow duration-200",
    )


def results_section() -> rx.Component:
    return rx.cond(
        EmiState.is_calculated,
        rx.el.div(
            rx.el.h2(
                "Payment Breakdown",
                class_name="text-lg font-semibold text-gray-900 mb-4",
            ),
            rx.el.div(
                result_card(
                    "Monthly EMI",
                    EmiState.formatted_monthly_emi,
                    "calendar-clock",
                    "text-violet-600",
                    "bg-violet-50",
                ),
                result_card(
                    "Total Interest",
                    EmiState.formatted_total_interest,
                    "percent",
                    "text-orange-600",
                    "bg-orange-50",
                ),
                result_card(
                    "Total Payable",
                    EmiState.formatted_total_amount,
                    "wallet",
                    "text-emerald-600",
                    "bg-emerald-50",
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-6",
            ),
            class_name="w-full max-w-4xl mx-auto mt-8 animate-fade-in",
        ),
        rx.el.div(),
    )