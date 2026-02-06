n=int(input("Enter the number"))
if n%2==0:
    print(n,"is even")
else:
    print(n,"is odd")
if n<=1:
    print(n,"is not prime number")
else:
    is_p=True
    for i in range(2,int(n ** 0.5) + 1):
        if n%i==0:
            is_p=False
            break
    if is_p:
        print(n,"is prime number")
    else:
        print(n,"is not prime number")
