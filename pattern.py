#number changing pattern
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, "", end="")
    print()
#square fill  pattern
for i in range(1, 6):
    for j in range(1, 6):
        print("*", end="")
    print()
#zreo  one triangle pattern
for i in range(1, 6):
    for j in range(1, i + 1):
        if (i + j) % 2 == 0:
            print("1", end="")
        else:
            print("0", end="")
    print()
#number increasing  reverse  pyarmid pattern
n=int(input("enter the number of rows"))
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print(j, "", end="")
    print() 
# k pattern
n=int(input("enter the number of rows"))
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if j == 1 or (i + j) == (n + 2) or (i - j) == (n - 2):
            print("*", end="")
        else:
            print(" ", end="")
    print()