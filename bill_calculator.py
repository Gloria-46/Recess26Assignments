bill_amount = int(input("Enter total bill amount:"))
number_of_people = int(input("Enter number of people:"))
tip_percentage = float(input("Enter tip percentage in decimals:"))

tip_amount = tip_percentage * bill_amount
total_bill = bill_amount + tip_amount
amount_per_person = total_bill / number_of_people 

print("\n")
print("      BILL SPLIT RECEIPT      ")
print(f"Total Bill: Sh.{bill_amount}")
print (f"Tip Percentage: {tip_percentage}")
print (f"Gross Amount is Sh.{total_bill} to be split between {number_of_people} people. ")
print (f"Amount to be paid per person: Sh.3{amount_per_person}")
