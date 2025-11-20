import reflex as rx
from typing import TypedDict
import math
import logging


class AmortizationEntry(TypedDict):
    month: int
    emi: str
    principal_paid: str
    interest_paid: str
    balance: str


class EmiState(rx.State):
    loan_amount: float = 100000.0
    interest_rate: float = 10.0
    tenure_months: int = 12
    monthly_emi: float = 0.0
    total_interest: float = 0.0
    total_amount: float = 0.0
    schedule: list[AmortizationEntry] = []
    is_calculated: bool = False

    @rx.event
    def set_loan_amount(self, value: str):
        if value == "":
            self.loan_amount = 0.0
        else:
            try:
                self.loan_amount = float(value)
            except ValueError as e:
                logging.exception(f"Error setting loan amount: {e}")

    @rx.event
    def set_interest_rate(self, value: str):
        if value == "":
            self.interest_rate = 0.0
        else:
            try:
                self.interest_rate = float(value)
            except ValueError as e:
                logging.exception(f"Error setting interest rate: {e}")

    @rx.event
    def set_tenure_months(self, value: str):
        if value == "":
            self.tenure_months = 0
        else:
            try:
                self.tenure_months = int(float(value))
            except ValueError as e:
                logging.exception(f"Error setting tenure months: {e}")

    @rx.event
    def calculate(self):
        if self.loan_amount <= 0 or self.interest_rate < 0 or self.tenure_months <= 0:
            self.is_calculated = False
            return
        principal = self.loan_amount
        rate_per_month = self.interest_rate / (12 * 100)
        tenure = self.tenure_months
        if rate_per_month == 0:
            emi = principal / tenure
        else:
            emi = (
                principal
                * rate_per_month
                * math.pow(1 + rate_per_month, tenure)
                / (math.pow(1 + rate_per_month, tenure) - 1)
            )
        self.monthly_emi = emi
        self.total_amount = emi * tenure
        self.total_interest = self.total_amount - principal
        new_schedule = []
        remaining_balance = principal
        for month in range(1, tenure + 1):
            interest_component = remaining_balance * rate_per_month
            principal_component = emi - interest_component
            remaining_balance -= principal_component
            if remaining_balance < 0:
                remaining_balance = 0
            new_schedule.append(
                {
                    "month": month,
                    "emi": f"{emi:,.2f}",
                    "principal_paid": f"{principal_component:,.2f}",
                    "interest_paid": f"{interest_component:,.2f}",
                    "balance": f"{remaining_balance:,.2f}",
                }
            )
        self.schedule = new_schedule
        self.is_calculated = True

    @rx.var
    def formatted_monthly_emi(self) -> str:
        return f"{self.monthly_emi:,.2f}"

    @rx.var
    def formatted_total_interest(self) -> str:
        return f"{self.total_interest:,.2f}"

    @rx.var
    def formatted_total_amount(self) -> str:
        return f"{self.total_amount:,.2f}"

    @rx.var
    def formatted_loan_amount(self) -> str:
        return f"{self.loan_amount:,.2f}"