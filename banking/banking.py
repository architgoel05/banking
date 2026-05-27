def show_balance():
    with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\balance.txt", "r") as file:
        cash= eval(file.read())
        print(f"----------{cash[name]} is your total amount now----------")

def deposit():
    new_cash=input("Enter how much do you want to put : ")
    with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\balance.txt", "r") as file:
        cash = eval(file.read())
        new_cash = int(cash[name])+int(new_cash)
        cash[name]=new_cash
        print(f"----------{new_cash} is your total amount now----------")
        with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\balance.txt", "w") as file:
            file.write(str(cash))

def withdraw():
    cashout=input("Enter how much do you want to get out : ")
    with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\balance.txt", "r") as file:
        cash = eval(file.read())
        new_cash = int(cash[name])-int(cashout)
        if(new_cash<0):
            print("----------You are out of balance!!!----------")
            return;
        cash[name]=new_cash
        print(f"----------{new_cash} is your total amount now----------")
        with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\balance.txt", "w") as file:
            file.write(str(cash))


print("**********WELCOME TO OUR BANK**********")
name=input("Enter your name: ")
with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\pass.txt", "r") as file:
        pass_dict= eval(file.read())
        print(pass_dict)
        if name in pass_dict:
            #for old users
            while True:
                password=input("Enter password ->")
                if (password == pass_dict[name]):
                    break;
        else:
            #for new user
            passward=input("Enter the password you like: ")
            pass_dict[name] = passward
            with open(r"c:\Users\goela\OneDrive\Desktop\collage\Projects\banking\pass.txt", "w") as file:
                file.write(str(pass_dict))
            
while True:
    print("-------Banking Program-------")
    print("1.Show Balance")
    print("2.deposit")
    print("3.Withdraw")
    print("4.Exit")
    choice=int(input("Enter a number (1:4): "))
    if choice==1:
        show_balance()
    if choice==2:
        deposit()
    if choice==3:
        withdraw()
    if choice==4:
        break;