num=int(input("Enter a number: "))
square=num*num
res=square%10
if res==num%10:
    print("The number is an automorphic number.")
else:
    print("The number is not an automorphic number.")