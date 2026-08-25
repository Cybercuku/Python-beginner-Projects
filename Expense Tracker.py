import json 
expenses = []
try:
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
except FileNotFoundError:
    expenses = []

def main():
    while True:
        try:
            choice = int(input("Choice: "))
            if choice == 1:
               add_expense()  
            elif choice == 2:
               view_expense()
            elif choice == 3:
               search()
            elif choice == 4:
               calculate_totalspend()
            elif choice == 5:
                save_expenses()
            elif choice == 6:
               print("goodbye")
               break
            else:
               print("enter valid choice")
        except ValueError:
            print("ERROR")
def add_expense():
    try:
        name = input("Name: ")
        amount = int(input("Amount: "))
        category = input("Category: ")
        expense = {"name":name,
                   "amount":amount,
                   "category":category}
        expenses.append(expense)
        save_expenses()
    except ValueError:
        print("ERROR!")
def view_expense():
    for expense in expenses:
        print(expense["name"],expense["amount"],expense["category"])
def calculate_totalspend():
    total = 0 
    for expense in expenses:
        total += expense["amount"]
    print(total)
def search():
    try:
        category_search = input("category: ")
    except ValueError:
        print("ERROR")
    for expense in expenses:
        if expense["category"] == category_search:
            print(f"${expense['amount']}")
        if not expenses:
            print("No expenses found")
            return

def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)
main()

    