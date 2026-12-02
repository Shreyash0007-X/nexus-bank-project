
from database import connect_database
import random


def create_account():
    print("\n" + "=" * 45)
    print("          NEXUS BANK - NEW ACCOUNT")
    print("=" * 45)

    name = input("Enter customer name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        age = int(input("Enter age: "))

        if age < 18 or age > 100:
            print("Customer age must be between 18 and 100.")
            return

        phone = input("Enter mobile number: ").strip()
        address = input("Enter address: ").strip()

        if not phone.isdigit() or len(phone) != 10:
            print("Please enter a valid 10-digit mobile number.")
            return

        initial_deposit = float(input("Enter initial deposit (minimum Rs. 500): "))

        if initial_deposit < 500:
            print("Minimum initial deposit is Rs. 500.")
            return

    except ValueError:
        print("Invalid input! Please enter correct details.")
        return

    con = connect_database()

    if con is None:
        return

    cursor = con.cursor()

    try:
        account_no = random.randint(10000000, 99999999)

        cursor.execute(
            "SELECT account_no FROM customers WHERE account_no = %s",
            (account_no,)
        )

        while cursor.fetchone():
            account_no = random.randint(10000000, 99999999)
            cursor.execute(
                "SELECT account_no FROM customers WHERE account_no = %s",
                (account_no,)
            )

        query = """
        INSERT INTO customers
        (account_no, name, age, phone, address, balance)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (account_no, name, age, phone, address, initial_deposit)

        cursor.execute(query, values)

        con.commit()

        print("\n" + "=" * 45)
        print("       ACCOUNT CREATED SUCCESSFULLY!")
        print("=" * 45)
        print("Customer Name :", name)
        print("Account Number:", account_no)
        print("Initial Balance: Rs.", initial_deposit)
        print("=" * 45)

    except Exception as e:
        con.rollback()
        print("Account creation failed:", e)

    finally:
        cursor.close()
        con.close()


def deposit_money():
    print("\n========== MONEY DEPOSIT ==========")

    try:
        account_no = int(input("Enter account number: "))
        amount = float(input("Enter deposit amount: "))

        if amount <= 0:
            print("Enter a valid amount.")
            return

        con = connect_database()
        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            "SELECT balance FROM customers WHERE account_no = %s",
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Account not found!")
            return

        new_balance = float(result[0]) + amount

        cursor.execute(
            "UPDATE customers SET balance = %s WHERE account_no = %s",
            (new_balance, account_no)
        )

        cursor.execute(
            """INSERT INTO transactions
            (account_no, transaction_type, amount)
            VALUES (%s, %s, %s)""",
            (account_no, "Deposit", amount)
        )

        con.commit()

        print("\nDEPOSIT SUCCESSFUL!")
        print("Deposited Amount: Rs.", amount)
        print("New Balance: Rs.", new_balance)

    except ValueError:
        print("Invalid input!")

    finally:
        if 'con' in locals() and con and con.is_connected():
            cursor.close()
            con.close()



def withdraw_money():
    print("\n========== MONEY WITHDRAWAL ==========")

    try:
        account_no = int(input("Enter account number: "))
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Enter a valid amount.")
            return

        con = connect_database()
        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            "SELECT balance FROM customers WHERE account_no = %s",
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Account not found!")
            return

        balance = float(result[0])

        if amount > balance:
            print("Insufficient balance!")
            return

        new_balance = balance - amount

        cursor.execute(
            "UPDATE customers SET balance = %s WHERE account_no = %s",
            (new_balance, account_no)
        )

        cursor.execute(
            """INSERT INTO transactions
            (account_no, transaction_type, amount)
            VALUES (%s, %s, %s)""",
            (account_no, "Withdrawal", amount)
        )

        con.commit()

        print("\nWITHDRAWAL SUCCESSFUL!")
        print("Withdrawn Amount: Rs.", amount)
        print("Remaining Balance: Rs.", new_balance)

    except ValueError:
        print("Invalid input!")

    finally:
        if 'con' in locals() and con and con.is_connected():
            cursor.close()
            con.close()


def check_balance():
    print("\n========== BALANCE ENQUIRY ==========")

    con = None
    cursor = None

    try:
        account_no = int(input("Enter account number: "))

        con = connect_database()

        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            "SELECT name, balance FROM customers WHERE account_no = %s",
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Account not found!")
        else:
            print("\n========== ACCOUNT DETAILS ==========")
            print("Customer Name :", result[0])
            print("Account Number:", account_no)
            print("Available Balance: Rs.", result[1])
            print("=====================================")

    except ValueError:
        print("Please enter a valid account number.")

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        if con and con.is_connected():
            con.close()


def search_customer():
    print("\n========== CUSTOMER SEARCH ==========")

    con = None
    cursor = None

    try:
        account_no = int(input("Enter account number: "))

        con = connect_database()

        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            """SELECT account_no, name, age, phone, address, balance
               FROM customers
               WHERE account_no = %s""",
            (account_no,)
        )

        result = cursor.fetchone()

        if result:
            print("\n========== CUSTOMER DETAILS ==========")
            print("Account Number :", result[0])
            print("Name           :", result[1])
            print("Age            :", result[2])
            print("Phone          :", result[3])
            print("Address        :", result[4])
            print("Balance        : Rs.", result[5])
            print("======================================")
        else:
            print("Customer not found!")

    except ValueError:
        print("Please enter a valid account number.")

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        if con and con.is_connected():
            con.close()


def transaction_history():
    print("\n========== TRANSACTION HISTORY ==========")

    con = None
    cursor = None

    try:
        account_no = int(input("Enter account number: "))

        con = connect_database()

        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            """SELECT transaction_id, transaction_type,
                      amount, transaction_date
               FROM transactions
               WHERE account_no = %s
               ORDER BY transaction_date DESC""",
            (account_no,)
        )

        records = cursor.fetchall()

        if not records:
            print("No transactions found for this account.")
        else:
            print("\nID | TYPE | AMOUNT | DATE")
            print("-" * 55)

            for record in records:
                print(
                    record[0], "|",
                    record[1], "| Rs.",
                    record[2], "|",
                    record[3]
                )

    except ValueError:
        print("Please enter a valid account number.")

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        if con and con.is_connected():
            con.close()


def savings_goal():
    print("\n========== SAVINGS GOAL TRACKER ==========")

    con = None
    cursor = None

    try:
        account_no = int(input("Enter account number: "))
        goal = float(input("Enter your savings target (Rs.): "))

        if goal <= 0:
            print("Please enter a valid target amount.")
            return

        con = connect_database()

        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            "SELECT name, balance FROM customers WHERE account_no = %s",
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Account not found!")
            return

        cursor.execute(
            "UPDATE customers SET savings_goal = %s WHERE account_no = %s",
            (goal, account_no)
        )

        con.commit()

        name, balance = result
        balance = float(balance)

        progress = min((balance / goal) * 100, 100)

        print("\n========== SAVINGS PROGRESS ==========")
        print("Customer Name :", name)
        print("Savings Target: Rs.", goal)
        print("Current Balance: Rs.", balance)
        print("Progress      :", round(progress, 2), "%")

        if balance >= goal:
            print("Congratulations! Savings goal achieved!")
        else:
            print("Amount remaining: Rs.", round(goal - balance, 2))

        print("======================================")

    except ValueError:
        print("Please enter valid numerical values.")

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        if con and con.is_connected():
            con.close()


def low_balance_alert():
    print("\n========== LOW BALANCE ALERT ==========")

    con = None
    cursor = None

    try:
        account_no = int(input("Enter account number: "))

        con = connect_database()

        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            """SELECT name, balance, low_balance_limit
               FROM customers
               WHERE account_no = %s""",
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            print("Account not found!")
        else:
            name, balance, limit = result

            print("\nCustomer Name :", name)
            print("Current Balance: Rs.", balance)
            print("Alert Limit   : Rs.", limit)

            if balance < limit:
                print("\nWARNING! Your account balance is low.")
            else:
                print("\nYour account balance is healthy.")

    except ValueError:
        print("Please enter a valid account number.")

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        if con and con.is_connected():
            con.close()


def monthly_summary():
    print("\n========== MONTHLY SUMMARY ==========")

    con = None
    cursor = None

    try:
        account_no = int(input("Enter account number: "))

        con = connect_database()

        if con is None:
            return

        cursor = con.cursor()

        cursor.execute(
            """SELECT transaction_type, SUM(amount), COUNT(*)
               FROM transactions
               WHERE account_no = %s
               AND MONTH(transaction_date) = MONTH(CURRENT_DATE())
               AND YEAR(transaction_date) = YEAR(CURRENT_DATE())
               GROUP BY transaction_type""",
            (account_no,)
        )

        records = cursor.fetchall()

        if not records:
            print("No transactions this month.")
        else:
            print("\nTransaction Type | Total Amount | Number")
            print("-" * 45)

            for record in records:
                print(
                    record[0], "| Rs.",
                    record[1], "|",
                    record[2]
                )

    except ValueError:
        print("Please enter a valid account number.")

    except Exception as e:
        print("Error:", e)

    finally:
        if cursor:
            cursor.close()
        if con and con.is_connected():
            con.close()
