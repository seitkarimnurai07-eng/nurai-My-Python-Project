
# =========================================
# MONEY TRACKER
# Personal Finance Management System
# =========================================

transactions = []

def add_income():
    try:
        amount = float(input("Кіріс сомасы (тг): "))
        if amount <= 0:
            print("Сома нөлден үлкен болуы керек!")
            return

        description = input("Кіріс атауы: ")

        transactions.append({
            "type": "Кіріс",
            "amount": amount,
            "description": description
        })

        print("Кіріс сәтті қосылды!")

    except ValueError:
        print("Соманы санмен енгізіңіз!")

def add_expense():
    try:
        amount = float(input("Шығын сомасы (тг): "))
        if amount <= 0:
            print("Сома нөлден үлкен болуы керек!")
            return

        description = input("Шығын атауы: ")

        transactions.append({
            "type": "Шығын",
            "amount": amount,
            "description": description
        })

        print("Шығын сәтті тіркелді!")

    except ValueError:
        print("Соманы санмен енгізіңіз!")

def show_transactions():
    print("\n===== ОПЕРАЦИЯЛАР ТАРИХЫ =====")

    if not transactions:
        print("Әзірге операциялар жоқ.")
        return

    for i, item in enumerate(transactions, 1):
        print(
            f"{i}. {item['type']} | "
            f"{item['description']} | "
            f"{item['amount']:.2f} тг"
        )

def calculate_balance():
    income = sum(
        x["amount"] for x in transactions
        if x["type"] == "Кіріс"
    )

    expense = sum(
        x["amount"] for x in transactions
        if x["type"] == "Шығын"
    )

    balance = income - expense

    print("\n===== ҚАРЖЫЛЫҚ ЕСЕП =====")
    print(f"Жалпы кіріс: {income:.2f} тг")
    print(f"Жалпы шығын: {expense:.2f} тг")
    print(f"Қалған баланс: {balance:.2f} тг")

def show_expenses():
    print("\n===== ШЫҒЫНДАР =====")

    expenses = [
        x for x in transactions
        if x["type"] == "Шығын"
    ]

    if not expenses:
        print("Шығындар тіркелмеген.")
        return

    for item in expenses:
        print(
            f"{item['description']} - "
            f"{item['amount']:.2f} тг"
        )

def main():
    while True:
        print("\n" + "=" * 40)
        print("          MONEY TRACKER")
        print("=" * 40)

        print("1. Кіріс қосу")
        print("2. Шығын қосу")
        print("3. Балансты көру")
        print("4. Барлық операциялар")
        print("5. Шығындар тарихы")
        print("6. Бағдарламадан шығу")

        choice = input("\nТаңдауыңыз: ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            calculate_balance()

        elif choice == "4":
            show_transactions()

        elif choice == "5":
            show_expenses()

        elif choice == "6":
            print("Money Tracker бағдарламасы аяқталды!")
            break

        else:
            print("Қате таңдау! Қайта енгізіңіз.")

if __name__ == "__main__":
    main()
