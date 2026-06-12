def login():
    print ("Welcome to the E-Commerce Platform!")

    users = {
        "Admin": "password", 
        "Customer": "potato", 
        "Cashier": "money"
    }

    max_attempts = 3
    attempts = 0 
    
    while attempts < max_attempts:
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if username in users: 
            if users[username] == password:
                print("Login successful!")
                return username
            else: 
                print("Incorrect password!")
        else: 
            print("Username not found!")

        attempts += 1
        print(f"{max-attempts - attempts} attempts left.")
    print("No more attempts possible.")
    return None

role = login() 

if role:
    print(f"Role: {role}")
    if role == "Admin":
        print("Access: All features")
    elif role == "Customer": 
        print("Access: Shopping and Orders")
    else:
        print("Access: Sales and Payment")
else:
    print("Access Denied.")

total = int(input("Enter total: "))
coupon = input("Enter coupon code: ")
location = input("Enter location(Country): ")

discount = 0 

if coupon == "SAVE10":
    if total >= 100:
        discount = total * 0.10 
    else: 
        discount = total * 0.05
else: 
    print("Invalid coupon code.")

if location == "Uganda":
    tax_rate = 0.18
elif location == "Kenya":
    tax_rate = 0.16  
else: 
    tax_rate = 0.10

discounted_total = total - discount 
tax = discounted_total * tax_rate
final_price = discounted_total + tax

print("\n----- RECEIPT -----")
print(f"Total: {total}")
print(f"Discount: {discount}")
print(f"Tax: {tax}")
print(f"Final price: {final_price}")