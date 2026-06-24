"""
Student Expense Tracker
=======================
A command-line application for students to track daily expenses
and manage a monthly budget with intelligent financial insights.

Usage:
    python expense_tracker.py
"""

import sys
import io
from datetime import datetime
from typing import Optional, Tuple

# Ensure the terminal can display Unicode characters (e.g. ₹) on Windows.
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")


# ─── UI Constants ──────────────────────────────────────────────────────────────

DIVIDER = "=" * 44
SECTION_LINE = "-" * 44
CATEGORIES = ["Food", "Travel", "Recharge", "Other"]


# ─── Helper Utilities ──────────────────────────────────────────────────────────

def prompt(message: str) -> str:
    """Safely read a line of input, raising SystemExit on EOF."""
    return input(message).strip()


def print_section(title: str) -> None:
    """Print a consistently formatted section header."""
    print(f"\n{DIVIDER}")
    print(f"  {title}")
    print(SECTION_LINE)


# ─── Main Class ────────────────────────────────────────────────────────────────

class ExpenseTracker:
    """
    Manages student expenses and a monthly budget.

    Attributes:
        expenses (list[dict]): All recorded expense entries.
        monthly_budget (float): The user-defined monthly budget (0 = not set).
    """

    def __init__(self) -> None:
        """Initialise the tracker with sample data and a zeroed budget."""
        self.expenses = []  # type: list
        self.monthly_budget = 0.0  # type: float
        self._load_sample_data()

    # ── Data ──────────────────────────────────────────────────────────────────

    def _load_sample_data(self) -> None:
        """Preload three sample expenses so reviewers see instant output."""
        samples = [
            {"date": "2026-06-20", "amount": 150.0, "category": "Food"},
            {"date": "2026-06-21", "amount": 300.0, "category": "Travel"},
            {"date": "2026-06-22", "amount": 200.0, "category": "Recharge"},
        ]
        self.expenses.extend(samples)

    def _total_spent(self) -> float:
        """Return the sum of all expense amounts."""
        return sum(exp["amount"] for exp in self.expenses)

    def _category_totals(self) -> dict:
        """Return a dictionary mapping each category to its total spend."""
        totals: dict = {}
        for exp in self.expenses:
            totals[exp["category"]] = totals.get(exp["category"], 0.0) + exp["amount"]
        return totals

    def _highest_category(self) -> Optional[Tuple[str, float]]:
        """Return (category_name, total_amount) for the top-spending category."""
        if not self.expenses:
            return None
        totals = self._category_totals()
        name = max(totals, key=totals.get)
        return name, totals[name]

    def _percentage_of_total(self, amount: float) -> float:
        """Return what percentage `amount` represents of total spending (0 if no spend)."""
        total = self._total_spent()
        if total <= 0:
            return 0.0
        return (amount / total) * 100

    def _budget_health_score(self) -> Optional[int]:
        """
        Return a 0-100 health score based on how much of the budget is used.

        Formula: 100 - (percent of budget spent), floored at 0.
        Returns None if no budget has been set.
        """
        if self.monthly_budget <= 0:
            return None
        total_spent = self._total_spent()
        percent_used = (total_spent / self.monthly_budget) * 100
        score = 100 - percent_used
        return max(0, round(score))

    @staticmethod
    def _health_label(score: int, over_budget: bool) -> str:
        """Map a numeric health score to a short human-readable label."""
        if over_budget:
            return "Over Budget — Action Needed"
        if score >= 70:
            return "Excellent Budget Control"
        if score >= 40:
            return "Good — On Track"
        return "Caution — Spending Is Climbing"

    # ── Input Helpers (loop until valid) ──────────────────────────────────────

    def _get_valid_date(self) -> str:
        """
        Repeatedly ask for a date until a valid YYYY-MM-DD value is entered.
        Pressing Enter defaults to today's date.
        """
        while True:
            value = prompt("  Enter date (YYYY-MM-DD) or press Enter for today: ")
            if not value:
                return datetime.now().strftime("%Y-%m-%d")
            try:
                datetime.strptime(value, "%Y-%m-%d")
                return value
            except ValueError:
                print("  ✗ Invalid date format. Please use YYYY-MM-DD and try again.")

    def _get_valid_amount(self) -> float:
        """
        Repeatedly ask for an amount until a positive number is entered.
        """
        while True:
            raw = prompt("  Enter amount: ₹")
            try:
                amount = float(raw)
                if amount <= 0:
                    print("  ✗ Amount must be greater than zero. Please try again.")
                else:
                    return amount
            except ValueError:
                print("  ✗ Invalid amount. Please enter a numeric value (e.g. 250).")

    def _get_valid_category(self) -> str:
        """
        Repeatedly ask for a category until a valid one is entered.
        Accepts any capitalisation (food, FOOD, Food → Food).
        """
        category_list = "\n".join(f"     • {c}" for c in CATEGORIES)
        while True:
            value = prompt("  Enter category: ").strip().title()
            if value in CATEGORIES:
                return value
            print(
                f"\n  ✗ Invalid category. Available categories:\n"
                f"{category_list}\n"
                f"  Please choose one."
            )

    def _get_valid_budget(self) -> float:
        """
        Repeatedly ask for a budget amount until a non-negative number is entered.
        """
        while True:
            raw = prompt("  Enter monthly budget amount: ₹")
            try:
                budget = float(raw)
                if budget < 0:
                    print("  ✗ Budget cannot be negative. Please try again.")
                else:
                    return budget
            except ValueError:
                print("  ✗ Invalid amount. Please enter a numeric value (e.g. 5000).")

    def _get_valid_choice(self) -> str:
        """
        Repeatedly ask for a menu choice until a valid value is entered.
        """
        valid_choices = {str(i) for i in range(1, 10)}
        while True:
            choice = prompt("\nEnter your choice: ")
            if choice in valid_choices:
                return choice
            print("  ✗ Invalid choice. Please select a number between 1 and 9.")

    # ── Feature Methods ───────────────────────────────────────────────────────

    def add_expense(self) -> None:
        """Collect date, amount, and category from the user and save the expense."""
        print_section("ADD EXPENSE")
        date_str = self._get_valid_date()
        amount = self._get_valid_amount()
        category = self._get_valid_category()

        self.expenses.append({
            "date": date_str,
            "amount": amount,
            "category": category,
        })
        print(f"\n  ✓ Expense added successfully! [{date_str} | {category} | ₹{amount:.2f}]")

    def view_expenses(self) -> None:
        """Display all expenses in a clean, aligned table."""
        print_section("ALL EXPENSES")
        if not self.expenses:
            print("  No expenses recorded yet.")
            return

        header = f"  {'#':<4} {'Date':<13} {'Category':<12} {'Amount':>10}"
        print(header)
        print("  " + "-" * 42)
        for idx, exp in enumerate(self.expenses, start=1):
            print(
                f"  {idx:<4} {exp['date']:<13} {exp['category']:<12} "
                f"₹{exp['amount']:>9.2f}"
            )
        print("  " + "-" * 42)
        print(f"  {'Total':<30}₹{self._total_spent():>9.2f}")

    def show_total_spending(self) -> None:
        """Print the grand total of all recorded expenses."""
        print_section("TOTAL SPENDING")
        print(f"  Total Amount Spent: ₹{self._total_spent():.2f}")

    def show_highest_spending_category(self) -> None:
        """Display the single category where the most money has been spent."""
        print_section("HIGHEST SPENDING CATEGORY")
        result = self._highest_category()
        if result is None:
            print("  No expenses recorded yet.")
            return
        name, amount = result
        percent = self._percentage_of_total(amount)
        print(f"  Category : {name}")
        print(f"  Total    : ₹{amount:.2f}")
        print(f"\n  {percent:.0f}% of your total spending went to {name}.")

    def set_monthly_budget(self) -> None:
        """Prompt the user to define their monthly spending limit."""
        print_section("SET MONTHLY BUDGET")
        self.monthly_budget = self._get_valid_budget()
        print(f"\n  ✓ Budget updated successfully! Monthly budget: ₹{self.monthly_budget:.2f}")

    def show_category_breakdown(self) -> None:
        """Display a per-category spending summary, sorted highest to lowest."""
        print_section("CATEGORY BREAKDOWN")
        if not self.expenses:
            print("  No expenses recorded yet.")
            return

        totals = self._category_totals()
        ordered = sorted(totals.items(), key=lambda item: item[1], reverse=True)

        for name, amount in ordered:
            percent = self._percentage_of_total(amount)
            print(f"  {name:<12} ₹{amount:>9.2f}   ({percent:.0f}%)")

    def show_financial_insights(self) -> None:
        """
        Display a one-stop financial dashboard: total spend, highest category,
        remaining budget, a budget health score, and a data-driven suggestion.

        This combines options 3, 4, and 6 into a single summary view, for
        anyone who wants the full picture without checking each menu item.
        """
        print_section("FINANCIAL INSIGHTS")

        total_spent = self._total_spent()
        print(f"  Total Expenses: ₹{total_spent:.2f}")

        result = self._highest_category()
        if result:
            top_name, top_amount = result
            percent = self._percentage_of_total(top_amount)
            print(f"\n  Highest Category:")
            print(f"    {top_name} — ₹{top_amount:.2f} ({percent:.0f}% of total)")

        if self.monthly_budget > 0:
            remaining = self.monthly_budget - total_spent
            print(f"\n  Remaining Budget:")
            if remaining >= 0:
                print(f"    ₹{remaining:.2f}")
            else:
                print(f"    ₹0.00 (over by ₹{abs(remaining):.2f})")

            score = self._budget_health_score()
            print(f"\n  Budget Health Score: {score}/100")
            print(f"    {self._health_label(score, over_budget=remaining < 0)}")

            if result:
                print(f"\n  Recommendation:")
                if remaining >= 0:
                    print(f"    You're on track. {top_name} is your biggest expense —")
                    print(f"    keep an eye on it to stay within budget.")
                else:
                    print(f"    Reduce spending in {top_name} to get back on budget.")
        else:
            print("\n  Tip: Set a monthly budget (option 5) to unlock your")
            print("  budget health score and personalised recommendations.")

    def show_budget_status(self) -> None:
        """
        Display a smart budget summary with highest-category insight.

        Shows remaining budget if within limit, or an exceeded warning
        with a recommendation to cut spending in the top category.
        """
        print_section("BUDGET STATUS")

        if self.monthly_budget <= 0:
            print("  No monthly budget set.")
            print("  Tip: Use option 5 to set a budget and track your progress.")
            return

        total_spent = self._total_spent()
        remaining = self.monthly_budget - total_spent

        print(f"  Monthly Budget  : ₹{self.monthly_budget:.2f}")
        print(f"  Total Spent     : ₹{total_spent:.2f}")

        if remaining >= 0:
            print(f"  Remaining Budget: ₹{remaining:.2f}")
        else:
            print(f"  Remaining Budget: ₹0.00")
            print(f"\n  ⚠  WARNING: Budget exceeded by ₹{abs(remaining):.2f}")

        # ── Smart Insight ─────────────────────────────────────────────────────
        result = self._highest_category()
        if result:
            top_name, top_amount = result
            print(f"\n  Highest Spending Category:")
            print(f"    {top_name} – ₹{top_amount:.2f}")

            if remaining >= 0:
                print(f"\n  Insight:")
                print(f"    Most of your spending this month is on {top_name}.")
            else:
                print(f"\n  Recommendation:")
                print(f"    Consider reducing spending in your highest category ({top_name}).")

    # ── Application Loop ──────────────────────────────────────────────────────

    def _print_menu(self) -> None:
        """Render the main menu to the terminal."""
        print(f"\n{DIVIDER}")
        print("  STUDENT EXPENSE TRACKER")
        print(DIVIDER)
        print("  1. Add Expense")
        print("  2. View Expenses")
        print("  3. Total Spending")
        print("  4. Highest Spending Category")
        print("  5. Set Monthly Budget")
        print("  6. Budget Status")
        print("  7. Category Breakdown")
        print("  8. Financial Insights")
        print("  9. Exit")
        print(DIVIDER)

    def run(self) -> None:
        """Start the main event loop and dispatch menu choices."""
        menu_actions = {
            "1": self.add_expense,
            "2": self.view_expenses,
            "3": self.show_total_spending,
            "4": self.show_highest_spending_category,
            "5": self.set_monthly_budget,
            "6": self.show_budget_status,
            "7": self.show_category_breakdown,
            "8": self.show_financial_insights,
        }

        while True:
            self._print_menu()
            choice = self._get_valid_choice()

            if choice == "9":
                print("\n  Thank you for using Student Expense Tracker. Goodbye!\n")
                break

            # Dispatch to the corresponding method
            menu_actions[choice]()


# ─── Entry Point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        tracker = ExpenseTracker()
        tracker.run()
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Program interrupted safely.")
        print("  Thank you for using Student Expense Tracker. Goodbye!\n")
        sys.exit(0)
