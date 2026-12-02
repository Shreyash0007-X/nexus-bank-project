 
from operations import (
    create_account,
    deposit_money,
    withdraw_money,
    check_balance,
    search_customer,
    transaction_history,
    savings_goal,
    low_balance_alert,
    monthly_summary
)

while True:

    print("\n" + "=" * 50)
    print("                  NEXUS BANK")
    print("       SMART BANKING MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Create New Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Balance Enquiry")
    print("5. Search Customer")
    print("6. Transaction History")
    print("7. Savings Goal Tracker")
    print("8. Low Balance Alert")
    print("9. Monthly Transaction Summary")
    print("10. Exit")

    print("=" * 50)

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit_money()

    elif choice == "3":
        withdraw_money()

    elif choice == "4":
        check_balance()

    elif choice == "5":
        search_customer()

    elif choice == "6":
        transaction_history()

    elif choice == "7":
        savings_goal()

    elif choice == "8":
        low_balance_alert()

    elif choice == "9":
        monthly_summary()

    elif choice == "10":
        print("\nThank you for banking with NEXUS BANK!")
        print("Have a nice day!")
        break

    else:
        print("\nInvalid choice! Please select 1 to 10.")
