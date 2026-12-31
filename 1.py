pin="1234"

amt=float(input("enter amount in the account:"))

if amt<=0 or amt>=100000:
    print("please enter valid amount")
    exit()
else:
    card=input("Enter the 12-digit card number:")

    if len(card)!=12 or not card.isdigit():
        print("enter valid 12-digit card number")
        exit()

for i in range(1,4):
    pin=input("enter pin number:")

    if pin=="":
        continue

    if pin=="1234":
        print("login successful")
        break
    else:
        print("WRONG PIN")

    if i==3:
        print("card blocked...:)")
        exit()

amount=float(input("Enter the amount to withdraw:"))

if amount>0 and amount<=amt:
    amt-=amount
    print("withdrawn amount:",amount)
    print("balance amount:",amt)
else:
    print("enter valid amount")
