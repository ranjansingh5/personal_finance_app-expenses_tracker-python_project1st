# Personal Finance App (Expense Tracker Project)

expensesList = [] #list of expenses in form of dictionary
print("WElcome to Expense Tracker: ")

while True:
    print("====MENU====")
    print("1.Add Expense")
    print("2.View All Expenses")
    print("3.View Total Expenses")
    print("4.Exist")

    choice = int(input("Please Enter Your Choice:"))

#Add Expense 
    if(choice == 1):
        date = input("Enter the date of expense? When did you done that expenses?:")
        category = input("In which types of expenses have you done? (Food, Travel, Books, Rent):")
        description = input("Enter your more details:")
        amount = float(input("Enter the amount:"))

        expense ={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print("\n DONE bro. Expense is added successfully")

#2. VIEW ALL EXPENSES
    elif(choice == 2):
        if(len(expensesList) == 0):
            print("No Expenses Added. Please enter your Expenses.")
        else:
            print("====All Expenses====")
            count =1
            for eachExpense in expensesList:
               print(f"Expense Number {count} -> {eachExpense['date']}, {eachExpense['category']}, {eachExpense['description']}, {eachExpense['amount']}")

            count = count + 1

#3. View Total Spending
    elif(choice == 3):
        total = 0
        for eachexpense in expensesList:
            total = total + eachexpense["amount"]

        print("\n TOTAL EXPENSE = ", total)


#4. EXIT
    elif(choice == 4):
       print("Thankyou for using our system")
       break 

    else:
        print("INVALID CHOICE. TRY AGAIN")