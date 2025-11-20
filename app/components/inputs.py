import reflex as rx
from app.states.emi_state import EmiState


def input_field(
    label: str,
    value_state: rx.Var,
    on_change_handler: rx.event.EventType,
    type_: str = "number",
    prefix: str = "",
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-medium text-gray-700 mb-1.5"),
        rx.el.div(
            rx.cond(
                prefix != "",
                rx.el.div(
                    rx.el.span(prefix, class_name="text-gray-500 sm:text-sm"),
                    class_name="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3",
                ),
                rx.el.div(),
            ),
            rx.el.input(
                type=type_,
                default_value=value_state.to_string(),
                on_change=on_change_handler,
                class_name=rx.cond(
                    prefix != "",
                    "block w-full rounded-lg border-gray-300 pl-7 pr-12 focus:border-violet-500 focus:ring-violet-500 sm:text-sm py-2.5 border bg-gray-50",
                    "block w-full rounded-lg border-gray-300 px-3 focus:border-violet-500 focus:ring-violet-500 sm:text-sm py-2.5 border bg-gray-50",
                ),
                placeholder="0",
            ),
            class_name="relative mt-1 rounded-md shadow-sm",
        ),
        class_name="w-full",
    )


def inputs_section() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "Loan Details", class_name="text-lg font-semibold text-gray-900 mb-4"
            ),
            rx.el.div(
                input_field(
                    "Loan Amount",
                    EmiState.loan_amount,
                    EmiState.set_loan_amount,
                    prefix="$",
                ),
                input_field(
                    "Interest Rate (%)",
                    EmiState.interest_rate,
                    EmiState.set_interest_rate,
                    prefix="%",
                ),
                input_field(
                    "Tenure (Months)",
                    EmiState.tenure_months,
                    EmiState.set_tenure_months,
                    prefix="#",
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-6",
            ),
            rx.el.div(
                rx.el.button(
                    rx.el.span("Calculate EMI"),
                    rx.icon("calculator", class_name="w-5 h-5 ml-2"),
                    on_click=EmiState.calculate,
                    class_name="w-full md:w-auto flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-lg text-white bg-violet-600 hover:bg-violet-700 md:py-3 md:text-lg md:px-10 transition-all duration-200 shadow-lg hover:shadow-violet-200",
                ),
                class_name="mt-8 flex justify-end",
            ),
            class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-100",
        ),
        class_name="w-full max-w-4xl mx-auto",
    )