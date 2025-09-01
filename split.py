import numpy as np
from prettytable import PrettyTable

# List of people
people = ["Alice", "Bob", "Carol", "David"]
n = len(people)

# Expense matrix
exp_mat = np.zeros((n, n))

# 1. Add expense
def add_expense(payer, users, amt):
    p_idx = people.index(payer)
    share = amt / len(users)
    for u in users:
        u_idx = people.index(u)
        exp_mat[p_idx][u_idx] += share

# 2. Calculate balances
def get_balances():
    paid = exp_mat.sum(axis=1)   # rows = paid
    owed = exp_mat.sum(axis=0)   # cols = owed
    return paid - owed           # net balance

# 3. Show settlement
def show_settlement(balance):
    table = PrettyTable()
    table.field_names = ["Person", "Balance"]
    for p, b in zip(people, balance):
        if b > 0:
            table.add_row([p, f"Gets {b:.2f}"])
        elif b < 0:
            table.add_row([p, f"Owes {-b:.2f}"])
        else:
            table.add_row([p, "Clear"])
    print(table)

# 4. Suggest payments
def suggest(balance):
    owes = [(people[i], -b) for i, b in enumerate(balance) if b < 0]
    gets = [(people[i], b) for i, b in enumerate(balance) if b > 0]

    i, j = 0, 0
    print("\nWho Pays Whom:")
    while i < len(owes) and j < len(gets):
        d_name, d_amt = owes[i]
        c_name, c_amt = gets[j]

        amt = min(d_amt, c_amt)
        print(f"{d_name} → {c_name}: {amt:.2f}")

        d_amt -= amt
        c_amt -= amt

        if d_amt == 0:
            i += 1
        else:
            owes[i] = (d_name, d_amt)

        if c_amt == 0:
            j += 1
        else:
            gets[j] = (c_name, c_amt)

# ---------- Demo ----------
if __name__ == "__main__":
    add_expense("Alice", ["Alice", "Bob", "Carol"], 1200)
    add_expense("Bob", ["Bob", "Carol"], 600)
    # add_expense("Carol", ["Alice", "Bob", "Carol", "David"], 1600)

    balance = get_balances()

    print("=== Final Balances ===")
    show_settlement(balance)

    suggest(balance)
