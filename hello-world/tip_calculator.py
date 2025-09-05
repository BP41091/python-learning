# Tip Calculator

# Ask the user for the bill amount (TYPE NUMBERS ONLY, no $ sign)
bill = float(input("Enter the total bill amount: $"))

# Ask for the tip percentage (TYPE NUMBERS ONLY, e.g., 15, 18, 20)
tip_percentage = int(input("Enter the tip percentage you want to leave (e.g., 15, 18, 20): "))

# Calculate the tip amount
tip_amount = bill * (tip_percentage / 100)

# Calculate the total amount
total = bill + tip_amount

# Show the result, formatted to 2 decimal places
print(f"\nTip Amount: ${tip_amount:.2f}")
print(f"Total Amount (with tip): ${total:.2f}")

# OPTIONAL: Split the bill among multiple people (TYPE A NUMBER)
people = int(input("\nHow many people are splitting the bill? "))
amount_per_person = total / people
print(f"Each person should pay: ${amount_per_person:.2f}")

