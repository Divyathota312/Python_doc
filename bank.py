# Python Banking Program

def show_balance(balance):
    print("************************")
    print(f"your balance is ${balance:.2f}")
    print("************************")

def deposit():
    print("************************")
    amount=float(input("enter amount to deposit : "))
    if amount < 0:
        print("not valid amount")
        return 0
    else:
        return amount
    print("************************")

def withdraw(balance):
    print("************************")
    amount=float(input("enter amount to withdraw : "))
    if amount > balance :
        print("insufficient amount")
        return 0
    elif amount < 0:
        print("amount must be greater than 0")
        return 0
    else:
        return amount
    print("************************")
     
def main():
    balance=0
    is_running = True

    while is_running:
        print("************************")
        print("     BANKING PROGRAM    ")
        print("1.Show Balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")
        print("************************")
        
        choice=input("enter your choice (1-4):")
        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance+= deposit()
        elif choice == '3':
            balance-=withdraw(balance)
        elif choice == '4':
            is_running = False
        else:
            print("that is not valid choice")
            
    print("Thank you have a nice day")
    
if __name__ == '__main__':
    main()