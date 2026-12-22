print("Database Transactions Program")
import sqlite3

# Connect to database
conn = sqlite3.connect("bank_transactions.db")
cursor = conn.cursor()

# Create accounts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_id INTEGER PRIMARY KEY,
    account_holder TEXT NOT NULL,
    balance REAL NOT NULL CHECK(balance >= 0)
)
""")

conn.commit()

# Insert sample accounts only if table is empty
cursor.execute("SELECT COUNT(*) FROM accounts")

if cursor.fetchone()[0] == 0:
    cursor.executemany("""
    INSERT INTO accounts (account_id, account_holder, balance)
    VALUES (?, ?, ?)
    """, [
        (101, "Rahul", 10000),
        (102, "Priya", 8000),
        (103, "Amit", 5000)
    ])
    conn.commit()

# Function to display accounts
def display_accounts():
    cursor.execute("""
    SELECT account_id, account_holder, balance
    FROM accounts
    """)

    for account in cursor.fetchall():
        print(account[0], account[1], "Balance:", account[2])


print("\nInitial Account Details:")
display_accounts()


# 1. Start a transaction
print("\n1. Starting Transaction")

try:
    cursor.execute("BEGIN")

    print("Transaction started successfully!")

    # 2. Insert record into accounts
    cursor.execute("""
    INSERT INTO accounts (account_id, account_holder, balance)
    VALUES (?, ?, ?)
    """, (104, "Neha", 7000))

    print("New account inserted successfully!")

    # 3. Rollback changes
    conn.rollback()

    print("\n3. Transaction Rolled Back")
    print("Inserted account has been removed.")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)


# 4. Commit valid transactions
print("\n4. Committing Valid Transaction")

try:
    cursor.execute("BEGIN")

    cursor.execute("""
    UPDATE accounts
    SET balance = balance + 2000
    WHERE account_id = 101
    """)

    conn.commit()

    print("Valid transaction committed successfully!")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)


# 5. Demonstrate transfer of money using transaction
print("\n5. Money Transfer Transaction")

sender_id = 101
receiver_id = 102
transfer_amount = 3000

try:
    conn.execute("BEGIN IMMEDIATE")

    # Check sender account balance
    cursor.execute("""
    SELECT balance
    FROM accounts
    WHERE account_id = ?
    """, (sender_id,))

    sender = cursor.fetchone()

    if sender is None:
        raise ValueError("Sender account not found")

    if sender[0] < transfer_amount:
        raise ValueError("Insufficient balance")

    # Check receiver account
    cursor.execute("""
    SELECT account_id
    FROM accounts
    WHERE account_id = ?
    """, (receiver_id,))

    if cursor.fetchone() is None:
        raise ValueError("Receiver account not found")

    # Deduct money from sender
    cursor.execute("""
    UPDATE accounts
    SET balance = balance - ?
    WHERE account_id = ?
    """, (transfer_amount, sender_id))

    # Add money to receiver
    cursor.execute("""
    UPDATE accounts
    SET balance = balance + ?
    WHERE account_id = ?
    """, (transfer_amount, receiver_id))

    # Commit transfer
    conn.commit()

    print("Money transferred successfully!")
    print("Transferred Amount:", transfer_amount)

except (sqlite3.Error, ValueError) as e:
    conn.rollback()
    print("Transfer failed:", e)
    print("Transaction rolled back.")

# Display final account details
print("\nFinal Account Details:")
display_accounts()

# Close connection
conn.close()

print("\nAll transaction operations completed successfully!")
