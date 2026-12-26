# Ask the user for input
value = int(input("Please enter a number with multiple digits: "))

# Calculate the sum of the digits
for char in str(value): # Loop through each character in the string representation of the number
    sum_of_digits = sum(int(digit) for digit in str(value)) # Calculation needed for the sum of each digit in the number
print(f"The sum of the digits in {value} is: {sum_of_digits}") # Print the result
