print("==============================" )
print("Welcome to my Banking Project")
name =""
account_number =""
balance = 0.0
while True:
   print()
   print("=======BANK MENU=======")
   print("1. Create Account")
   print("2. Deposit Money")
   print("3. Withdrawn Money")
   print("4. Check Balance")
   print("5. Exit")
   print("========================")
   choice = input("Enter your choice:")
   if choice == "1":
      name = input("Enter Customer Name:")
      account_number = input("Enter Account Number:")
      balance = float(input("Enter Initial Balance:")) 
      print("\n===== ACCOUNT CREATED SUCCESSFULLY=====")
      print("Customer Name:", name)
      print("Account Number:", account_number)
      print("Balance :",balance)
   elif choice == "2":
      if account_number =="":
         print("Please create an account first.")
      else:
         deposit = float(input("Enter Deposit Amount:"))
         balance += deposit
         print("\n=====DEPOSIT SUCCESSFUL=====")
         print("Deposited Amount:",deposit)
         print("Current Balance:", balance)
   elif choice == "3":
      if account_number =="":
         print("Please create an account first.")
      else:
         withdraw = float(input("Enter withdraw amount:"))
         if withdraw > balance:
             print("Insufficient Balance!")
         else:
             balance -= withdraw
             print("\n====WITHDRAW SUCCESSFUL.====")
             print("Withdrawn Amoun:",withdraw)
             print("Current Balance:",balance)
   elif choice == "4":
      if account_number =="":
         print("Please create an account first.")
      else:
         print("\n====ACCOUNT DETAILS====")
         print("Customer Name:",name)
         print("Account Number:",account_number)
         print("Current Balance:",balance)
   elif choice == "5":
         print("Thank you for using Banking Management System!")
         break
   else:
         print("Invalid Choice! Please enter a number between 1 and 5.")



            
      



      