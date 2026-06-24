# BudgetBuddy – Student Expense Tracker

> "Know Where Every Rupee Goes, Build Better Financial Habits."

**Built By:** Srivalli Katyayani Tangirala  
**Hackathon Submission 2026**

---

## Problem Statement

College students frequently make small daily payments for food, travel, mobile recharges, subscriptions, and miscellaneous purchases.

These expenses often go untracked, making it difficult to understand spending patterns or stay within a monthly budget.

Most students do not need complicated financial software. They need a simple, lightweight, offline solution that helps them understand where their money is going.

---

## Our Solution

BudgetBuddy was created to solve this exact problem. The solution focuses on:
* Simplicity
* Offline-first
* No internet required
* No database required
* Fast expense logging
* Budget awareness
* Financial insights

A command-line application was chosen because it removes friction. It provides a zero-setup environment where students can immediately track their expenses without dealing with web interfaces, cloud accounts, or complex setups.

---

## Project Description
A Python CLI application that helps students track daily expenses and manage a
monthly budget. Built with Object-Oriented Programming using Python's Standard
Library only — no third-party packages required.

---

## Features
* **Add Expenses** — Record date, amount, and category for any purchase
* **View Expenses** — See all expenses in a clean, numbered table with a running total
* **Total Spending Calculation** — Instant grand total across all categories
* **Highest Spending Category Detection** — Shows the top category and what % of total spend it represents
* **Category Breakdown** — Every category ranked by spend, with percentage share
* **Budget Tracking & Alerts** — Set a monthly limit and receive real-time status
* **Financial Insights Dashboard** — One combined view: total spend, top category, remaining budget, a 0–100 Budget Health Score, and a data-driven recommendation

---

## Key Features Explained

| Feature | Purpose | Student Benefit |
|---------|---------|-----------------|
| **Add Expense** | Captures the date, amount, and category of an expense. | Makes it effortless to log daily spending as it happens. |
| **View Expenses** | Displays all recorded expenses in a tabular format. | Provides full transparency into past transactions. |
| **Total Spending** | Aggregates the total money spent. | Gives an instant snapshot of overall expenditure. |
| **Highest Category** | Identifies the category consuming the most money. | Highlights problem areas to curb unnecessary spending. |
| **Category Breakdown** | Ranks spending across all categories with percentages. | Helps students visualize where their money is distributed. |
| **Monthly Budget** | Allows users to define a spending limit. | Establishes financial boundaries for the month. |
| **Budget Alerts** | Compares spending against the budget and warns if exceeded. | Prevents students from overspending without realizing. |
| **Financial Insights** | Consolidates key metrics and offers a data-driven recommendation. | Acts as a personal financial advisor summarizing the student's status. |
| **Budget Health Score** | Calculates a 0-100 metric based on budget utilization. | Gamifies financial tracking and provides an easy-to-understand health indicator. |

---

## Workflow Diagram

```mermaid
flowchart TD
    classDef startEnd fill:#FF9800,stroke:#E65100,stroke-width:2px,color:#fff,font-weight:bold,rx:10,ry:10;
    classDef action fill:#4CAF50,stroke:#1B5E20,stroke-width:2px,color:#fff;
    classDef processing fill:#2196F3,stroke:#0D47A1,stroke-width:2px,color:#fff;
    classDef output fill:#9C27B0,stroke:#4A148C,stroke-width:2px,color:#fff,rx:10,ry:10;

    Start([Start]):::startEnd --> AddExpense[Add Expense]:::action
    AddExpense --> StoreExpense[(Store Expense)]:::processing
    StoreExpense --> CalculateTotals[Calculate Totals]:::processing
    CalculateTotals --> AnalyzeCategories[Analyze Categories]:::processing
    AnalyzeCategories --> CheckBudget{Check Budget}:::action
    CheckBudget --> GenerateInsights[Generate Insights]:::processing
    GenerateInsights --> DisplayRecommendations([Display Recommendations]):::output
```

---

## Application Flow

Here is how BudgetBuddy processes data internally step-by-step:

1. User enters expense details.
2. System validates input.
3. Expense stored in memory.
4. Budget calculations update.
5. Category statistics recalculate.
6. Insights generated.
7. Dashboard updated.

---

## System Design

The architecture is built on a simple, efficient, and modular flow:

```mermaid
flowchart LR
    classDef user fill:#FF5722,stroke:#BF360C,stroke-width:2px,color:#fff,font-weight:bold;
    classDef interface fill:#00BCD4,stroke:#006064,stroke-width:2px,color:#fff,rx:5,ry:5;
    classDef core fill:#3F51B5,stroke:#1A237E,stroke-width:2px,color:#fff;
    classDef storage fill:#607D8B,stroke:#263238,stroke-width:2px,color:#fff;
    classDef analytics fill:#E91E63,stroke:#880E4F,stroke-width:2px,color:#fff;

    User([User]):::user <-->|Input / Output| CLI[CLI Interface]:::interface
    
    subgraph SystemArchitecture [System Architecture Block Diagram]
        direction TB
        CLI <-->|Parses commands| ExpenseTrackerClass[ExpenseTracker Class]:::core
        ExpenseTrackerClass -->|Saves data| ExpenseStorage[(Expense Storage)]:::storage
        ExpenseTrackerClass -->|Triggers| AnalyticsEngine[Analytics Engine]:::analytics
        AnalyticsEngine -->|Calculates| InsightGenerator[Insight Generator]:::analytics
    end
    
    style SystemArchitecture fill:#F5F5F5,stroke:#9E9E9E,stroke-dasharray: 5 5,stroke-width:2px;
```

---

## Application Screenshots

### Main Menu

![Main Menu](images/main-menu.png)

### Expense List

![Expense List](images/expense-list.png)

### Budget Status

![Budget Status](images/budget-status.png)

### Financial Insights

![Financial Insights](images/financial-insights.png)

---

## Design Decisions

* **Why Python Standard Library only?** To ensure maximum portability. The script runs anywhere Python is installed without requiring `pip install` or internet access.
* **Why OOP?** Object-Oriented Programming encapsulates state (expenses) and behavior (analytics), resulting in clean, modular, and maintainable code.
* **Why in-memory storage?** It is exceptionally fast and meets the lightweight requirements of the project.
* **Why no database?** SQL or NoSQL databases would introduce unnecessary overhead and dependencies for what is meant to be a simple, standalone script.
* **Why CLI?** A Command Line Interface guarantees a distraction-free, lightning-fast user experience. 
* **Why a simple Budget Health Score formula?** Transparency. Students can easily understand the math behind the score and know exactly how to improve it.

---

## Real-World Impact

BudgetBuddy actively helps students:
* Improve spending awareness
* Build financial discipline
* Track recurring spending habits
* Avoid budget overruns
* Make informed financial decisions

---

## Technical Highlights

* **Language:** Python
* **Architecture:** Object-Oriented Programming
* **Storage:** In-Memory Lists and Dictionaries
* **Libraries:** Python Standard Library
* **Platform:** Cross Platform
* **Interface:** Command Line Interface

---

## How To Run
Ensure Python 3 is installed, then navigate to the project folder and run:

```bash
python expense_tracker.py
```

No additional packages need to be installed.

---

## Sample Output

```text
============================================
  STUDENT EXPENSE TRACKER
============================================
  1. Add Expense
  2. View Expenses
  3. Total Spending
  4. Highest Spending Category
  5. Set Monthly Budget
  6. Budget Status
  7. Category Breakdown
  8. Financial Insights
  9. Exit
============================================

Enter your choice: 2

============================================
  ALL EXPENSES
--------------------------------------------
  #    Date          Category         Amount
  ------------------------------------------
  1    2026-06-20    Food         ₹   150.00
  2    2026-06-21    Travel       ₹   300.00
  3    2026-06-22    Recharge     ₹   200.00
  ------------------------------------------
  Total                         ₹   650.00

Enter your choice: 5

============================================
  SET MONTHLY BUDGET
--------------------------------------------
  Enter monthly budget amount: ₹5000

  ✓ Budget updated successfully! Monthly budget: ₹5000.00

Enter your choice: 8

============================================
  FINANCIAL INSIGHTS
--------------------------------------------
  Total Expenses: ₹650.00

  Highest Category:
    Travel — ₹300.00 (46% of total)

  Remaining Budget:
    ₹4350.00

  Budget Health Score: 87/100
    Excellent Budget Control

  Recommendation:
    You're on track. Travel is your biggest expense —
    keep an eye on it to stay within budget.
```

---

## Budget Health Score

The Financial Insights dashboard (option 8) includes a 0–100 health score, calculated as:

```
score = 100 - (total spent / monthly budget × 100)
```

Capped at 0 if spending exceeds the budget. Kept deliberately simple over a
multi-rule system so it's transparent and easy to reason about — a higher
score always means a smaller share of the budget has been used.

---

## Future Roadmap

Looking forward, BudgetBuddy could be evolved with the following enhancements:
* CSV persistence
* Expense editing
* Expense deletion
* Monthly reports
* Charts and visualization
* Mobile application

---

## One Improvement I Would Add Next

If I had more time, I would store expenses in a CSV file so that data remains
available even after the application is closed.

---

## Screenshots
To capture a terminal screenshot for your submission:

1. Open your terminal or command prompt.
2. Navigate to the folder containing `expense_tracker.py`.
3. Run: `python expense_tracker.py`
4. Interact with the menu — view expenses, set a budget, and check the Financial Insights dashboard (option 8) for the best single screenshot.
5. Capture the terminal window:
   - **Windows:** `Win + Shift + S` → Snipping Tool
   - **macOS:** `Cmd + Shift + 4`, then `Space` to capture the window
   - **Linux:** Use Flameshot, GNOME Screenshot, or `PrintScreen`
6. Save the image and attach it to your hackathon submission.
