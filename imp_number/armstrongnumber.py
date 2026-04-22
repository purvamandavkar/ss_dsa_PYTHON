for x in range(100,1000):
    num = x
    save=num
    sum=0
    count=0
    while num>0:
        num=num//10
        count+=1    
    no=save
    while num>0:
        rem=num%10
        sum=sum+(rem**count)
        num=num//10
    if save==sum:
            print("The number is an armstrong number.")
    else:
            print("The number is not an armstrong number.")