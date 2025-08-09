import random
def spin_row():
    symbols=['🍒','🍉', '🍋', '🔔', '⭐']
    results=[]
    
    # for symbol in range(3):
    #     results.append(Random.choice(symbols))
    # return results
    # OR
    return[random.choice(symbols) for symbol in range(3)]

def print_row(row):
    print("  |  ".join(row))
    

def get_payment(row,bet):
    if row[0]==row[1]==row[2]:
        if row[0]=='🍒':
            return bet * 3
        elif row[0]=='🍉':
            return bet * 4
        elif row[0]=='🍋':
            return bet * 5
        elif row[0]=='🔔':
            return bet * 10
        elif row[0]=='⭐':
            return bet * 25
    return 0
    

def main():
    balance=100
    print("***********************")
    print("Welcome to python slots")
    print("symbols:🍒 🍉 🍋 🔔 ⭐")  #window + ; for emojis
    print("***********************")
    
    while balance > 0:
        print(f"current balance:${balance}")
        bet=input("place your bet amount :")
        if not bet.isdigit():
            print("please enter valid number")
            continue
        bet = int(bet)
        if bet>balance:
            print("insufficient funds")
            continue
        if bet <= 0:
            print("bet must be greater than 0")
            continue
        balance-=bet
        row=spin_row()
        print("spinning.....\n")
        print_row(row)
        payment=get_payment(row,bet)
        if payment>0:
            print(f"you won ${payment}")
        else:
            print("sorry you lost")
        balance +=payment
        play_again=input("do you want to spin again?(Y/N):").upper()
        if play_again !='Y':
            break
        print(f"GAME OVER your final balance:${balance}")

if __name__=='__main__':
    main()