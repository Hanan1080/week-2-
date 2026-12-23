balance=25000
correct_pin = "1234"
attempts = 0
while attempts<3:
    pin=input("ENTER PIN")

    if pin==correct_pin:
        print("WELCOME")
        break
    else:
         attempts+=1
         remaining=3-attempts
         print(f"Wrong PIN! {remaining} attempts remaining.")

else:
    print("too many attempts card locked")


if  attempts<3:

    while True:
        print(f"\navailable balance:{balance}")
        amount=int(input("enter amount"))

        if amount==0:
            print("Transaction cancel")
            break
        elif amount%500!=0:
            print("enter a multiple of 500")
        elif amount > 20000:
            print("not more than 20k at once")
        elif amount > balance:
            print("insufficient balance ")
        else:
            note_1000 = amount // 1000
            remaining = amount % 1000
            note_500 = remaining // 500

            balance = balance - amount
        
            print("\nATM RECEIPT")
            print(f"Withdrawn Amount: {amount}")
            print(f"1000 Notes: {note_1000} ")
            print(f"500 Notes: {note_500} ")
            print(f"Remaining Balance: {balance}")
        again = input("\nAnother transaction? (y/n): ").lower()

        if again != "y":
            print("Thank you for using our ATM!")
            break



