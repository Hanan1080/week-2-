# Python Mission 4: Bus Ticket Counter
# Route: Dhaka -> Chattogram

route = "Dhaka -> Chattogram"
total_seats = 40
remaining_seats = 40
ticket_price = 800

sold_tickets = 0
total_income = 0

print("========================================")
print("      BUS TICKET COUNTER SOFTWARE")
print(f"   Route: {route} | Total Seats: {total_seats}")
print(f"   Fare: Tk {ticket_price} per ticket")
print("========================================")

while True:
    print("\n--- Menu ---")
    print("1. Buy Ticket")
    print("2. Check Remaining Seats")
    print("3. Today's Summary")
    print("4. Close Counter")

    choice = input("Select an option (1-4): ").strip()

    if choice == "1":
        if remaining_seats == 0:
            print("Housefull!")
            continue

        ticket_input = input("How many tickets do you need: ").strip()

        # Bonus: Prevent crash if user enters "abc" or "-2"
        if not ticket_input.isdigit():
            print("Invalid input! Please enter a valid positive number.")
            continue

        tickets = int(ticket_input)

        if tickets <= 0:
            print("Number of tickets must be at least 1.")
            continue

        if tickets > remaining_seats:
            print(f"Sorry, only {remaining_seats} seats remaining")
            continue

        passenger_input = input("Passenger type (normal/student/child or 1/2/3): ").strip().lower()

        if passenger_input == "normal" or passenger_input == "regular" or passenger_input == "1":
            passenger_type = "Normal"
            discount_percent = 0
        elif passenger_input == "student" or passenger_input == "2":
            passenger_type = "Student"
            discount_percent = 20
        elif passenger_input == "child" or passenger_input == "3":
            passenger_type = "Child"
            discount_percent = 50
        else:
            print("Please enter a valid passenger type (normal/student/child)")
            continue

        # Fare calculation
        base_fare = tickets * ticket_price
        discount_amount = (base_fare * discount_percent) // 100
        final_fare = base_fare - discount_amount

        # Extra Tk 100 discount for buying 5 or more tickets together
        extra_discount = 0
        if tickets >= 5:
            extra_discount = 100
            final_fare = final_fare - extra_discount

        # Update seat count and today's summary
        remaining_seats = remaining_seats - tickets
        sold_tickets = sold_tickets + tickets
        total_income = total_income + final_fare

        # Display receipt
        print("\n---------- TICKET RECEIPT ----------")
        print(f"Route: {route}")
        print(f"Passenger Type: {passenger_type}")
        print(f"Tickets: {tickets}")
        print(f"Base Fare: Tk {base_fare}")
        if discount_amount > 0:
            print(f"Discount ({discount_percent}%): -Tk {discount_amount}")
        if extra_discount > 0:
            print(f"Group Discount (5+ tickets): -Tk {extra_discount}")
        print(f"Total Fare: Tk {final_fare}")
        print("------------------------------------")

        if remaining_seats == 0:
            print("Housefull!")

    elif choice == "2":
        print(f"Remaining seats: {remaining_seats}")

    elif choice == "3":
        print("\n--- Today's Summary ---")
        print(f"Total tickets sold: {sold_tickets}")
        print(f"Total revenue: Tk {total_income}")

    elif choice == "4":
        print("\n=== Final End-of-Day Summary ===")
        print(f"Total tickets sold: {sold_tickets}")
        print(f"Remaining seats: {remaining_seats}")
        print(f"Total revenue: Tk {total_income}")
        print("Counter closed. Thank you!")
        break

    else:
        print("Please enter a valid option")
