name = input("Enter customer name: ")
units = int(input("Enter electricity units: "))
if units < 0:
    print("cannot be in minus")
else:    
    if units <= 75:
       electricity_cost = units * 5

    elif units <= 200:
         electricity_cost = (75 * 5) + (units - 75) * 7
    elif units <=300:
         electricity_cost=(75*5)+(125*7)+(units - 200)*8
    else:
        electricity_cost=(75*5)+(125*7)+(100*8)+ (units-300)*10

    demand_charge = 50
    subtotal = electricity_cost + demand_charge
    vat = subtotal * 5 / 100
    total_bill = subtotal + vat

    print(f"1-75 Units: {min(units, 75)} * 5 = {min(units, 75) * 5:.2f}")
    print(f"76-200 Units: {max(0, min(units - 75, 125))} * 7 = {max(0, min(units - 75, 125)) * 7:.2f}")
    print(f"201-300 Units: {max(0, min(units - 200, 100))} * 8 = {max(0, min(units - 200, 100)) * 8:.2f}")
    print(f"Above 300 Units: {max(0, units - 300)} * 10 = {max(0, units - 300) * 10:.2f}")
    print(f"Total Bill: {total_bill:.2f}")