num = input("Enter a number: ")

# Step 1: Convert into list (array)
digits = list(num)

# Step 2: Reverse the list
digits.reverse()

# Step 3: Convert back to number
reverse_num = int("".join(digits))

print("Reversed number:", reverse_num)