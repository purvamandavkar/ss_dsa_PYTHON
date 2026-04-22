# sum of digits in a number
num = int(input("Enter a number: "))
sum_of_digits = 0
while num > 0:
    REM = num % 10
    sum_of_digits = sum_of_digits+ REM
    num = num // 10
print("The sum of the digits in the number is:", sum_of_digits)