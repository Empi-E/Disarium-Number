def is_disarium(num):
    # Convert number to string to access digits with positions
    digits = str(num)
    length = len(digits)
    
    # Calculate sum of digits raised to their positions
    total = sum(int(digits[i]) ** (i + 1) for i in range(length))
    
    # Check if equal to original number
    return total == num

# Example usage
number = int(input("Enter a number: "))
if is_disarium(number):
    print(f"{number} is a Disarium number.")
else:
    print(f"{number} is not a Disarium number.")
