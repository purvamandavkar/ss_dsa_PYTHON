# peterson numbers are numbers whose sum of factorial of digits is equal to the number itself.
num = int(input("Enter a number: "))
save=num
fact=1
sum = 0
while num > 0:
    rem = num % 10
    fact = 1
    while rem > 0:
        fact = fact * rem
        rem = rem - 1
    sum = sum + fact
    num = num // 10
if sum == save:
    print("The number is a peterson number.")
else:
    print("The number is not a peterson number.")