balance=10000
pin=6364

print("Welcome to ATM")
print("1.Check Balance")
print("2.Deposit")
print("3.Withdraw")
print("4.Exit")
print("\n")

choice=int(input("Enter your choice:"))

if choice==1:
    print("balance:",balance)
elif choice==2:
    deposit=float(input("Enter the amount to be deposit:"))
    balance=deposit+balance
    print("Your amount successfully deposited")
    print("And the current balance is:",balance)
elif choice==3:
    pin=int(input("Enter your pin:"))
    if pin==pin:
        print("Pin is correct")
    else:
        print("Pin is incorrect")
    withdraw=float(input("Enter the amount to be withdraw:"))
    if balance<withdraw:
        print("Insuffient balance")
    else:
        print("you amount is successfully withdraw")
        withdraw=balance-withdraw
    print("Available balance is:",withdraw)
    print("\n")
    print("Thank you visiting...........")
else:
    print("invalid choice")