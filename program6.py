# ⚡ Electricity Bill Calculator

def get_units():
    """Prompt user for number of units consumed."""
    while True:
        try:
            units = float(input("Enter the number of units consumed: "))
            if units < 0:
                print("Units cannot be negative. Please enter a valid number.")
            else:
                return units
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def calculate_bill(units, rate_per_unit=5):
    """Calculate total bill based on units and rate."""
    return units * rate_per_unit

def main():
    print("🔌 Welcome to the Electricity Bill Calculator\n")
    
    units = get_units()
    total_bill = calculate_bill(units)

    print(f"\n💡 Total Electricity Bill: ₹{total_bill:.2f}")

if __name__ == "__main__":
    main()
    # ⚡ Electricity Bill Calculator

def get_units():
    """Prompt user for number of units consumed."""
    while True:
        try:
            units = float(input("Enter the number of units consumed: "))
            if units < 0:
                print("Units cannot be negative. Please enter a valid number.")
            else:
                return units
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def calculate_bill(units, rate_per_unit=5):
    """Calculate total bill based on units and rate."""
    return units * rate_per_unit

def apply_discount(bill, threshold=1000, discount_rate=0.10):
    """Apply discount if bill exceeds threshold."""
    if bill > threshold:
        discount = bill * discount_rate
        bill -= discount
        print(f"🎉 Discount Applied: ₹{discount:.2f}")
    return bill

def main():
    print("🔌 Welcome to the Electricity Bill Calculator\n")
    
    units = get_units()
    total_bill = calculate_bill(units)
    final_bill = apply_discount(total_bill)

    print(f"\n💡 Final Electricity Bill: ₹{final_bill:.2f}")

if __name__ == "__main__":
    main()
