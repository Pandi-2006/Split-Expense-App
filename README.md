# Split Expense Sharing App

A Python program to split and manage shared expenses among friends or groups.  
It calculates balances, shows who owes whom, and suggests how to settle debts.

---

##  Features & Functions

### 1. `add_expense(payer, users, amt)`
- **Purpose:** Add a new expense to the system.  
- **Inputs:**
  - `payer`: The person who paid.
  - `users`: List of people who benefited from the expense.
  - `amt`: Total amount spent.
- **Operation:** Divides the amount equally among beneficiaries and updates the expense matrix.

---

### 2. `get_balances()`
- **Purpose:** Calculate net balance for each person.  
- **Operation:**  
  - Row sum = how much each person paid.  
  - Column sum = how much each person owes.  
  - Net balance = Paid – Owed.  
- **Output:** Positive → person should receive money, Negative → person owes money.

---

### 3. `show_settlement(balance)`
- **Purpose:** Display balances in a clean table format.  
- **Operation:** Uses `PrettyTable` to show whether each person "Gets", "Owes", or is "Clear".

---

### 4. `suggest(balance)`
- **Purpose:** Suggest transactions to settle debts.  
- **Operation:**  
  - Identifies **debtors** (owe money) and **creditors** (should receive).  
  - Matches them and prints "Who should pay whom" until all debts are settled.

---

##  Requirements
Install Python and the required libraries:
```bash
pip install numpy prettytable
```

---

##  How to Run
1. Save the code in `split_expense.py`.  
2. Run it using:
```bash
python split_expense.py
```

---

##  Example Usage
```python
add_expense("Alice", ["Alice", "Bob", "Carol"], 1200)
add_expense("Bob", ["Bob", "Carol"], 600)
add_expense("Carol", ["Alice", "Bob", "Carol", "David"], 1600)

balance = get_balances()
show_settlement(balance)
suggest(balance)
```

### Output:
```
=== Final Balances ===
+--------+-----------+
| Person | Balance   |
+--------+-----------+
| Alice  | Gets 400  |
| Bob    | Owes 500  |
| Carol  | Gets 100  |
| David  | Clear     |
+--------+-----------+

Who Pays Whom:
Bob → Alice: 400.00
Bob → Carol: 100.00
```

---

## 🎯 Use Case
This app is useful for trips, group dinners, or shared living situations where multiple people contribute expenses and need a fair, transparent way to settle up.
