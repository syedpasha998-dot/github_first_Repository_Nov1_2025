def calculate_compound_interest(principal, rate, time, compounding_frequency):
    amount = principal * (1 + rate / compounding_frequency) ** (compounding_frequency * time)
    compound_interest = amount - principal
    return compound_interest

# Example usage
if __name__ == "__main__":
    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the annual interest rate (in decimal): "))
    time = float(input("Enter the time in years: "))
    compounding_frequency = int(input("Enter the number of times interest is compounded per year: "))

    interest = calculate_compound_interest(principal, rate, time, compounding_frequency)
    print(f"The compound interest is: {interest:.2f}")